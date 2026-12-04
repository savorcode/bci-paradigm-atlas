# Copyright 2026 思维刻度 SavorCode
# SPDX-License-Identifier: Apache-2.0
"""Summarise the bibliographic verification of first sources (D-072): sources_check.csv against the atlas.

    python scripts/verification_report.py                      # print to stdout
    python scripts/verification_report.py --out curation/reports/verification_sprint3_counts.md

Reads curation/verification/sources_check.csv (one row per checked source: concrete paradigm first_source, variant
source or class first_source) and the atlas (scripts/atlas.py). Prints, per work package and per entity type, the
counts by check_status; the sources still TBD in the atlas (citation starting with "TBD"); the entries whose
`verified` flag is true (content verification per methodology §3 - expected 0 after a bibliographic-only sprint);
and a consistency check between check_status and the notes phrase `bibliography confirmed|corrected` (D-072) and
the D-073 phrase for records fetched from a recalled DOI candidate.

Section 7 checks content verification (D-084) against curation/verification/content_check.csv (append-only, one row
per check; the latest row per source counts): `verified: true` <-> notes phrase `content verified (<access>, <date>)`
<-> latest row outcome `pass`; `fail_disputed` <-> phrase `content disputed (<date>)`; `fail_replace` -> entity
deprecated; row DOI = YAML source DOI; `reviewed` entries are approved by the project lead (approver `lead`, D-085).
"""

from __future__ import annotations

import argparse
import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

from atlas import ROOT, load

CHECK_FILE = ROOT / "curation" / "verification" / "sources_check.csv"
STATUSES = ["confirmed", "corrected", "tbd_resolved", "tbd_open", "not_found", "mismatch"]
OK = {"confirmed", "corrected", "tbd_resolved"}
PHRASE = re.compile(r"bibliography (confirmed|corrected)")
CONTENT_FILE = ROOT / "curation" / "verification" / "content_check.csv"
CONTENT_OK = re.compile(r"content verified \((PMC|publisher|library|author|preprint|archive), (\d{4}-\d{2}-\d{2})\)")
CONTENT_DISPUTED = re.compile(r"content disputed \((\d{4}-\d{2}-\d{2})\)")
OUTCOMES = ["pass", "fail_replace", "fail_disputed", "blocked"]
D073 = "origin candidate recalled, record confirmed via"


def is_tbd(source: dict) -> bool:
    return str(source.get("citation", "")).strip().upper().startswith("TBD")


def table(header: list[str], rows: list[list]) -> list[str]:
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return out


def notes_of(row: dict, atlas) -> str | None:
    """Notes text that should carry the D-072 phrase for this row (None if the entity is missing)."""
    if row["entity_type"] == "class":
        t = atlas.classes.get(row["entity_id"])
        return None if t is None else str(t.get("notes", ""))
    if row["entity_id"] not in atlas.paradigms:
        return None
    d = atlas.paradigms[row["entity_id"]][1]
    if row["entity_type"] == "variant":
        for v in d.get("variants", []):
            if v.get("name") == row.get("variant_name"):
                return str(v.get("note", ""))
        return None
    return str(d.get("notes", ""))


def source_of(entity_type: str, entity_id: str, variant_name: str, atlas) -> tuple[dict | None, dict | None]:
    """(source dict, owning entity dict) for a content_check row; (None, None) if the entity is missing."""
    if entity_type == "class":
        t = atlas.classes.get(entity_id)
        return (None, None) if t is None else (t.get("first_source") or {}, t)
    if entity_id not in atlas.paradigms:
        return None, None
    d = atlas.paradigms[entity_id][1]
    if entity_type == "variant":
        for v in d.get("variants", []):
            if v.get("name") == variant_name:
                return v.get("source") or {}, d
        return None, None
    return d.get("first_source") or {}, d


def content_section(path: str, atlas) -> tuple[list[str], int]:
    """Section 7: content verification consistency (D-084). Returns lines and the number of problems."""
    rows: list[dict] = []
    file = Path(path) if Path(path).is_absolute() else ROOT / path
    if file.exists():
        with open(file, encoding="utf-8-sig", newline="") as fh:
            rows = list(csv.DictReader(fh))
    latest: dict[tuple, dict] = {}
    for r in sorted(rows, key=lambda r: r.get("date", "")):
        latest[(r["entity_type"], r["entity_id"], r.get("variant_name", ""))] = r
    problems: list[list[str]] = []

    def bad(kind: str, key: tuple, what: str) -> None:
        problems.append([kind, key[0], key[1] + (f" / {key[2]}" if key[2] else ""), what])

    for key, r in latest.items():
        src, owner = source_of(*key, atlas)
        if src is None:
            bad("row", key, "entity not found")
            continue
        if r["outcome"] not in OUTCOMES:
            bad("row", key, f"unknown outcome '{r['outcome']}'")
        doi = str(src.get("doi", "")).lower().strip()
        if r.get("source_doi") and doi and r["source_doi"].lower().strip() != doi:
            bad("row", key, f"source changed after check (row {r['source_doi']}, YAML {doi})")
        if key[0] == "variant":
            note = next((str(v.get("note", "")) for v in owner.get("variants", []) if v.get("name") == key[2]), "")
        else:
            note = str(owner.get("notes", "") or "")
        if r["outcome"] == "pass" and src.get("verified") is not True:
            bad("yaml", key, "latest row is pass but verified is not true")
        if r["outcome"] == "pass":
            m = CONTENT_OK.search(note)
            if not m or m.group(1) != r.get("fulltext_access") or m.group(2) != r.get("date"):
                bad("yaml", key, "notes phrase `content verified (<access>, <date>)` missing or not matching the row")
        if r["outcome"] == "fail_disputed" and not CONTENT_DISPUTED.search(note):
            bad("yaml", key, "notes phrase `content disputed (<date>)` missing")
        if r["outcome"] == "fail_replace" and owner.get("status") != "deprecated" and key[0] != "variant":
            bad("yaml", key, "outcome fail_replace but entity not deprecated")

    entities = [("concrete", pid, "", d.get("first_source") or {}, d, str(d.get("notes", "")))
                for pid, (_, d) in atlas.paradigms.items()]
    entities += [("variant", pid, v.get("name", ""), v.get("source") or {}, d, str(v.get("note", "")))
                 for pid, (_, d) in atlas.paradigms.items() for v in d.get("variants", []) if v.get("source")]
    entities += [("class", cid, "", t.get("first_source") or {}, t, str(t.get("notes", ""))) for cid, t in atlas.classes.items()]
    n_true = 0
    for etype, eid, vname, src, owner, note in entities:
        key = (etype, eid, vname)
        if src.get("verified") is True:
            n_true += 1
            if key not in latest or latest[key]["outcome"] != "pass":
                bad("yaml", key, "verified: true without a content_check row with outcome pass")
        elif CONTENT_OK.search(note) and (etype != "concrete" or not any(
                k[0] == "variant" and k[1] == eid and r["outcome"] == "pass" for k, r in latest.items())):
            # a concrete file's notes may carry the phrase for one of its variants only
            bad("yaml", key, "phrase `content verified` but verified is not true")
    for pid, (_, d) in atlas.paradigms.items():
        if d.get("status") == "reviewed":
            r = latest.get(("concrete", pid, ""))
            if not r or r["outcome"] != "pass":
                bad("status", ("concrete", pid, ""), "reviewed without a passed content check")
            elif r.get("approver") != "lead":
                bad("status", ("concrete", pid, ""), "reviewed without approval by the project lead (approver 'lead', D-085)")

    by_outcome = Counter(r["outcome"] for r in latest.values())
    lines = ["## 7. 内容核实一致性（D-084）", "",
             f"来源：`{CONTENT_FILE.relative_to(ROOT)}`（{len(rows)} 行，{len(latest)} 个出处的最新结论）。"
             f"按结论：" + "、".join(f"{o} {by_outcome.get(o, 0)}" for o in OUTCOMES) + f"；YAML 中 `verified: true` {n_true} 条。", "",
             f"- 不一致：{len(problems)}", ""]
    if problems:
        lines += table(["类别", "实体类型", "ID", "问题"], problems) + [""]
    return lines, len(problems)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default="", help="output path (default: stdout)")
    ap.add_argument("--check", default=str(CHECK_FILE), help="sources_check.csv path")
    ap.add_argument("--content", default=str(CONTENT_FILE), help="content_check.csv path (D-084)")
    args = ap.parse_args()

    atlas = load()
    with open(args.check, encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))
    pkgs = sorted({r["pkg"] for r in rows})
    types = ["concrete", "variant", "class"]

    lines = ["# 出处书目核实汇总 / Bibliographic verification summary", "",
             f"来源：`{CHECK_FILE.relative_to(ROOT)}`（{len(rows)} 行）；图谱：{len(atlas.paradigms)} 个具体范式、{len(atlas.classes)} 个范式类。", ""]

    # 1. counts per package x status
    lines += ["## 1. 各包按 check_status 计数", ""]
    by_pkg = Counter((r["pkg"], r["check_status"]) for r in rows)
    body = [[p] + [by_pkg.get((p, s), 0) for s in STATUSES] + [sum(by_pkg.get((p, s), 0) for s in STATUSES)] for p in pkgs]
    body.append(["合计"] + [sum(by_pkg.get((p, s), 0) for p in pkgs) for s in STATUSES] + [len(rows)])
    lines += table(["包"] + STATUSES + ["合计"], body) + [""]

    # 2. counts per entity type x status, per package
    lines += ["## 2. 各包按实体类型与 check_status 计数", ""]
    by_pt = Counter((r["pkg"], r["entity_type"], r["check_status"]) for r in rows)
    body = []
    for p in pkgs:
        for t in types:
            n = [by_pt.get((p, t, s), 0) for s in STATUSES]
            if sum(n):
                body.append([p, t] + n + [sum(n)])
    for t in types:
        n = [sum(by_pt.get((p, t, s), 0) for p in pkgs) for s in STATUSES]
        body.append(["合计", t] + n + [sum(n)])
    lines += table(["包", "实体类型"] + STATUSES + ["合计"], body) + [""]

    # 3. remaining TBD in the atlas
    tbd_concrete = sorted(pid for pid, (_, d) in atlas.paradigms.items()
                          if d.get("status") != "deprecated" and is_tbd(d.get("first_source", {})))
    tbd_class = sorted(cid for cid, t in atlas.classes.items() if is_tbd(t.get("first_source", {})))
    status_of = {(r["entity_type"], r["entity_id"]): r["check_status"] for r in rows}
    lines += ["## 3. 图谱中仍为 TBD 的 first_source", "",
              f"具体范式 {len(tbd_concrete)} 个，范式类 {len(tbd_class)} 个。", ""]
    lines += table(["实体类型", "ID", "sources_check 状态"],
                   [["concrete", i, status_of.get(("concrete", i), "-")] for i in tbd_concrete]
                   + [["class", i, status_of.get(("class", i), "-")] for i in tbd_class]) + [""]

    # 4. not_found / tbd_open backlog from the check file
    latest_rows: dict[tuple, dict] = {}
    for r in rows:
        latest_rows[(r["entity_type"], r["entity_id"], r.get("variant_name", ""))] = r
    backlog = [r for r in latest_rows.values() if r["check_status"] in ("not_found", "tbd_open", "mismatch")]
    lines += ["## 4. 未核实清单（not_found / tbd_open / mismatch；按每个出处的最新一行）", "", f"{len(backlog)} 行。", ""]
    lines += table(["包", "实体类型", "ID", "状态", "备注（截断）"],
                   [[r["pkg"], r["entity_type"], r["entity_id"] + (f" / {r['variant_name']}" if r.get("variant_name") else ""),
                     r["check_status"], r["note"][:120].replace("|", "/")] for r in backlog]) + [""]

    # 5. verified: true
    ver = [("concrete", pid) for pid, (_, d) in atlas.paradigms.items() if d.get("first_source", {}).get("verified") is True]
    ver += [("concrete-variant", f"{pid} / {v.get('name')}") for pid, (_, d) in atlas.paradigms.items()
            for v in d.get("variants", []) if (v.get("source") or {}).get("verified") is True]
    ver += [("class", cid) for cid, t in atlas.classes.items() if t.get("first_source", {}).get("verified") is True]
    lines += ["## 5. `verified: true` 的条目（内容核实，方法说明 §3）", "", f"{len(ver)} 条（书目核实冲刺后应为 0）。", ""]
    if ver:
        lines += table(["实体类型", "ID"], [list(v) for v in ver]) + [""]

    # 6. phrase consistency (latest row per source: later sprints append rows instead of rewriting, D-074)
    latest_src: dict[tuple, dict] = {}
    for r in rows:
        latest_src[(r["entity_type"], r["entity_id"], r.get("variant_name", ""))] = r
    rows_latest = list(latest_src.values())
    missing, forbidden, d073, unresolved = [], [], 0, []
    for r in rows_latest:
        txt = notes_of(r, atlas)
        if txt is None:
            unresolved.append(r)
            continue
        has = bool(PHRASE.search(txt))
        if r["check_status"] in OK and not has:
            missing.append(r)
        if r["check_status"] not in OK and has and r["entity_type"] != "concrete":
            forbidden.append(r)
        if D073 in txt:
            d073 += 1
    # concrete files whose first_source failed but whose notes carry the phrase (for a variant check) are listed separately
    concrete_forbidden = [r for r in rows_latest if r["check_status"] not in OK and r["entity_type"] == "concrete"
                          and notes_of(r, atlas) and PHRASE.search(notes_of(r, atlas))]
    lines += ["## 6. notes 短语一致性（D-072 / D-073；按每个出处的最新一行）", "",
              f"- confirmed/corrected/tbd_resolved 但 notes 缺 `bibliography confirmed|corrected`：{len(missing)}",
              f"- not_found/tbd_open/mismatch 但 notes 含该短语：{len(forbidden) + len(concrete_forbidden)}",
              f"- 含 D-073 短语 `{D073} <API>` 的条目：{d073}",
              f"- sources_check 行在图谱中找不到对应实体：{len(unresolved)}", ""]
    for title, lst in (("缺短语", missing), ("不应有短语", forbidden + concrete_forbidden), ("找不到实体", unresolved)):
        if lst:
            lines += [f"### {title}", ""] + table(["包", "实体类型", "ID", "状态"],
                                                  [[r["pkg"], r["entity_type"], r["entity_id"], r["check_status"]] for r in lst]) + [""]

    content_lines, n_content = content_section(args.content, atlas)
    lines += content_lines

    text = "\n".join(lines) + "\n"
    if args.out:
        (ROOT / args.out).write_text(text, encoding="utf-8")
        print(f"wrote {args.out}")
    else:
        print(text, end="")
    print(f"# {len(rows)} rows; TBD concrete {len(tbd_concrete)}, class {len(tbd_class)}; verified:true {len(ver)}; "
          f"phrase missing {len(missing)}, forbidden {len(forbidden) + len(concrete_forbidden)}; content-check problems {n_content}")


if __name__ == "__main__":
    main()

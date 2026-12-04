#!/usr/bin/env python3
"""Per-item review checklist for concrete paradigms (brief 2026-12, section 4).

Checks every active concrete paradigm against the mechanical items of the checklist and writes a Markdown report plus a
CSV of findings. Items that need a human (class correctness, content verification) are reported as pending counts only.

  1  name.en / name.zh both present; no CJK in name.en, some CJK in name.zh
  2  class exists; sibling distinctness is check_siblings.py's job (counted from its output when --siblings is given)
  3  recording_modality, stimulus_modality, bci_category present and non-empty
  4  protocol has the six fields (n_classes or classes, cue, paradigm_timing, feedback, distinguishing, stimulus_coding
     optional for non-coded paradigms); distinguishing is English
  5  first_source has a DOI/PMID/arXiv/URL and the bibliography phrase in notes; content verification status
  6  at least one dataset with subjects and url
  7  markers non-empty; every marker exists and has at least one generator or construct link
  8  notes is English (lint_language covers this; here only "notes present" is reported)

Usage: python3 scripts/review_checklist.py [--out curation/reports/review_checklist.md] [--csv path]
"""
import argparse, csv, glob, re
from collections import Counter, defaultdict
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
CJK = re.compile(r"[一-鿿]")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--csv")
    args = ap.parse_args()

    classes = {t["id"] for t in yaml.safe_load(open(ROOT / "paradigms" / "_classes.yaml", encoding="utf-8"))["terms"]}
    markers = {}
    for f in glob.glob(str(ROOT / "knowledge" / "markers" / "*.yaml")):
        d = yaml.safe_load(open(f, encoding="utf-8"))
        markers[d["id"]] = bool(d.get("generators") or d.get("indexes"))
    content = defaultdict(list)
    cc = ROOT / "curation" / "verification" / "content_check.csv"
    if cc.exists():
        for r in csv.DictReader(open(cc, encoding="utf-8-sig")):
            content[r["entity_id"]].append(r["outcome"])

    findings = []  # (id, item, detail)
    n = 0
    bci = 0
    per_item = Counter()
    for f in sorted(glob.glob(str(ROOT / "paradigms" / "*" / "*.yaml"))):
        d = yaml.safe_load(open(f, encoding="utf-8"))
        if not isinstance(d, dict) or "class" not in d or d.get("status") == "deprecated":
            continue
        n += 1
        pid = d["id"]

        def add(item, detail):
            findings.append((pid, item, detail))
            per_item[item] += 1

        name = d.get("name") or {}
        if not name.get("en") or not name.get("zh"):
            add(1, "name.en or name.zh missing")
        else:
            if CJK.search(name["en"]):
                add(1, "CJK in name.en")
            if not CJK.search(name["zh"]):
                add(1, "no CJK in name.zh")
        if d["class"] not in classes:
            add(2, f"class {d['class']} not in _classes.yaml")
        for k in ("recording_modality", "stimulus_modality", "bci_category"):
            if not d.get(k):
                add(3, f"{k} empty")
        p = d.get("protocol") or {}
        if not (p.get("classes") or p.get("n_classes")):
            add(4, "protocol.classes/n_classes missing")
        for k in ("cue", "paradigm_timing", "feedback", "distinguishing"):
            if p.get(k) in (None, ""):
                add(4, f"protocol.{k} missing")
        if p.get("distinguishing") and CJK.search(str(p["distinguishing"])):
            add(4, "protocol.distinguishing not English")
        fs = d.get("first_source") or {}
        if not any(fs.get(k) for k in ("doi", "pmid", "arxiv", "url")):
            add(5, "first_source has no doi/pmid/arxiv/url")
        if "TBD" in str(fs.get("citation", "")):
            add(5, "first_source TBD")
        notes = str(d.get("notes") or "")
        if not re.search(r"bibliography (confirmed|corrected) \(", notes):
            add(5, "no bibliography-check phrase in notes")
        is_bci = any(b != "none" for b in d.get("bci_category") or [])
        if is_bci:
            bci += 1
            outcomes = content.get(pid, [])
            if "pass" in outcomes:
                if not fs.get("verified"):
                    add(5, "content check passed but first_source.verified is false")
            elif not outcomes:
                add(5, "BCI paradigm: content verification pending")
            else:
                add(5, f"BCI paradigm: content check {','.join(outcomes)}")
        ds = [x for x in (d.get("datasets") or []) if isinstance(x, dict)]
        if not ds:
            add(6, "no dataset")
        else:
            if not any(x.get("subjects") for x in ds):
                add(6, "no dataset with subjects")
            if not any(x.get("url") for x in ds):
                add(6, "no dataset with url")
        ms = d.get("markers") or []
        if not ms:
            add(7, "markers empty")
        for m in ms:
            if m not in markers:
                add(7, f"marker {m} not in registry")
            elif not markers[m]:
                add(7, f"marker {m} has no generator or construct link")
        if not notes.strip():
            add(8, "notes empty")

    titles = {1: "名称中英对应", 2: "范式类存在（兄弟可区分见 check_siblings）", 3: "模态与 BCI 类别完整", 4: "protocol 六字段与英文 distinguishing",
              5: "出处：书目核实短语、DOI、内容核实（BCI 条目）", 6: "数据集（含被试数与 URL）", 7: "标记物非空且有知识层关联", 8: "notes 非空"}
    L = ["# 逐条核对清单报告 / Review checklist report", "",
         f"具体范式 {n} 个（其中 BCI 用过 {bci} 个）；发现 {len(findings)} 条，涉及 {len({f[0] for f in findings})} 个条目。", "",
         "| 项 | 内容 | 发现数 | 涉及条目 |", "|---|---|---|---|"]
    for i in range(1, 9):
        ids = {f[0] for f in findings if f[1] == i}
        L.append(f"| {i} | {titles[i]} | {per_item[i]} | {len(ids)} |")
    L += ["", "## 按发现类型", "", "| 项 | 发现 | 条目数 |", "|---|---|---|"]
    by = Counter((f[1], re.sub(r"(marker|class) \S+", r"\1 <id>", f[2])) for f in findings)
    for (i, det), c in sorted(by.items()):
        L.append(f"| {i} | {det} | {c} |")
    L += ["", "## 明细（不含“内容核实待做”）", "", "| 条目 | 项 | 发现 |", "|---|---|---|"]
    for pid, i, det in findings:
        if "pending" in det:
            continue
        L.append(f"| {pid} | {i} | {det} |")
    text = "\n".join(L) + "\n"
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
        print(f"wrote {args.out}: {len(findings)} findings over {n} paradigms")
    else:
        print(text)
    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["paradigm_id", "item", "finding"])
            w.writerows(findings)


if __name__ == "__main__":
    main()

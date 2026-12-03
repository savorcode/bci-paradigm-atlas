"""Write the Chinese glosses of zh_glosses.csv into knowledge/constructs.yaml (D-083).

The gloss goes into `notes` as `中文释义（图谱）：<一句话>`, the form the paradigm factory reads. Where a construct already
has an English note (Cognitive Atlas mapping remark), that remark moves to the new field `cognitive_atlas_note` so that
`notes` keeps a single language (D-081 rule 4). Only the affected term blocks are rewritten.

Usage (from the repository root): python3 curation/work/2026-12_w1/constructs/apply_glosses.py
"""

from __future__ import annotations

import csv
import re
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PATH = ROOT / "knowledge" / "constructs.yaml"


def main() -> None:
    gloss = {r["construct_id"]: (r["source"], r["gloss_zh"])
             for r in csv.DictReader((HERE / "zh_glosses.csv").open(encoding="utf-8"))}
    text = PATH.read_text(encoding="utf-8")
    starts = [m.start() for m in re.finditer(r"^- id: ", text, re.M)] + [len(text)]
    head, blocks = text[:starts[0]], [text[a:b] for a, b in zip(starts, starts[1:])]
    moved, added = [], 0
    for i, block in enumerate(blocks):
        term = yaml.safe_load(block)[0]
        if term["id"] not in gloss:
            continue
        if "中文释义" in (term.get("notes") or ""):
            raise SystemExit(f"{term['id']} already has a gloss")
        source, zh = gloss.pop(term["id"])
        note = term.pop("notes", None)
        if note:
            term["cognitive_atlas_note"] = note
            moved.append(term["id"])
        term["notes"] = f"中文释义（{source}）：{zh}"
        blocks[i] = yaml.safe_dump([term], allow_unicode=True, sort_keys=False, width=120)
        added += 1
    if gloss:
        raise SystemExit(f"not found: {sorted(gloss)}")
    PATH.write_text(head + "".join(blocks), encoding="utf-8")
    print(f"{added} glosses added; English remarks moved to cognitive_atlas_note: {moved}")


if __name__ == "__main__":
    main()

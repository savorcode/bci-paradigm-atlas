"""Remove mixed-language values from the concrete paradigm files (D-081).

Rules applied (every change is logged to changes.csv with old and new value):
  R1  protocol.distinguishing: drop the Chinese half of the bilingual label
      "Standard configuration (earliest published) / 标准配置（最早发表）:" -> "Standard configuration (earliest published):"
  R2  protocol.distinguishing / stimulus_coding: drop the English aside "（no sibling protocol yet）" from Chinese text;
      the value stays Chinese and is listed as LANG (translation backlog) by lint_language.py
  R3  notes, variants[].note: Chinese status words inside English notes -> English
  M   hand-written English values from manual.csv (stimulus_coding remarks; three entries that carried the same text
      in both languages)

Usage (from the repository root): python3 curation/work/2026-12_w1/language/apply_language_fixes.py [--dry-run]
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(HERE.parent))
from yamledit import replace_scalar  # noqa: E402

PREFIX = re.compile(r"^((?:Standard|Canonical) configuration(?: \([^)]*\))?) / 标准配置（[^）]*）\s*:\s*")
ASIDE = re.compile(r"（no sibling protocol yet）")
WORDS = {"候议": "pending meeting", "待例会": "pending meeting", "提议": "proposed", "源头候选": "origin candidate"}


def main() -> int:
    dry = "--dry-run" in sys.argv
    manual = {(r["paradigm_id"], r["field"]): r["new_value"]
              for r in csv.DictReader((HERE / "manual.csv").open(encoding="utf-8"))}
    log = []
    for path in sorted((ROOT / "paradigms").rglob("*.yaml")):
        if path.name.startswith("_"):
            continue
        text = path.read_text(encoding="utf-8")
        data = yaml.safe_load(text)
        pid = data["id"]
        edits: list[tuple[list, str, str, str]] = []
        proto = data.get("protocol") or {}
        for field in ("distinguishing", "stimulus_coding"):
            old = proto.get(field)
            if not isinstance(old, str):
                continue
            key = (pid, f"protocol.{field}")
            if key in manual:
                edits.append((["protocol", field], old, manual.pop(key), "M"))
                continue
            new = PREFIX.sub(r"\1: ", old) if field == "distinguishing" else old
            rule = "R1" if new != old else ""
            stripped = ASIDE.sub("", new)
            if stripped != new:
                new, rule = stripped, (rule + "+R2").lstrip("+")
            if new != old:
                edits.append((["protocol", field], old, new, rule))
        notes = data.get("notes")
        if isinstance(notes, str) and any(w in notes for w in WORDS):
            new = notes
            for zh, en in WORDS.items():
                new = new.replace(zh, en)
            edits.append((["notes"], notes, new, "R3"))
        for i, v in enumerate(data.get("variants") or []):
            note = v.get("note") if isinstance(v, dict) else None
            if isinstance(note, str) and any(w in note for w in WORDS):
                new = note
                for zh, en in WORDS.items():
                    new = new.replace(zh, en)
                edits.append((["variants", i, "note"], note, new, "R3"))
        for p, old, new, rule in edits:
            text = replace_scalar(text, p, new)
            log.append([pid, ".".join(map(str, p)), rule, old, new])
        if edits and not dry:
            path.write_text(text, encoding="utf-8")
    if manual:
        print("manual rows not applied:", sorted(manual))
        return 1
    with (HERE / "changes.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["paradigm_id", "field", "rule", "old_value", "new_value"])
        w.writerows(log)
    counts: dict[str, int] = {}
    for row in log:
        counts[row[2]] = counts.get(row[2], 0) + 1
    print(f"{len(log)} values changed{' (dry run)' if dry else ''}:", dict(sorted(counts.items())))
    return 0


if __name__ == "__main__":
    sys.exit(main())

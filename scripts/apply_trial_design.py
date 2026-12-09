"""把 curation/work/trial_design/annotations.csv 中 status = 已确认 的标注写入各具体范式文件的 trial_structure.design。

只做文本级插入（不重排其余内容）：已有 trial_structure 时在其下加一行 design；没有时在 protocol 之前新建。
重复运行结果不变；已有 design 且取值不同则改为表中的值。
    python scripts/apply_trial_design.py
"""
from __future__ import annotations

import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHEET = ROOT / "curation" / "work" / "trial_design" / "annotations.csv"


def apply(path: Path, design: str) -> bool:
    raw = path.read_bytes().decode("utf-8")
    nl = "\r\n" if "\r\n" in raw else "\n"
    lines = raw.split(nl)
    try:
        i = next(k for k, l in enumerate(lines) if l.startswith("trial_structure:"))
    except StopIteration:
        j = next(k for k, l in enumerate(lines) if l.startswith("protocol:"))
        lines[j:j] = ["trial_structure:", f"  design: {design}"]
    else:
        if lines[i].strip() != "trial_structure:":  # 形如 trial_structure: {}
            lines[i] = "trial_structure:"
        end = i + 1
        while end < len(lines) and (lines[end].startswith(" ") or lines[end].startswith("- ") or not lines[end].strip()):
            if not lines[end].strip():
                break
            end += 1
        cur = [k for k in range(i + 1, end) if re.match(r"  design:", lines[k])]
        if cur:
            lines[cur[0]] = f"  design: {design}"
        else:
            lines[i + 1:i + 1] = [f"  design: {design}"]
    new = nl.join(lines)
    if new == raw:
        return False
    path.write_bytes(new.encode("utf-8"))
    return True


def main() -> int:
    files = {p.stem: p for p in (ROOT / "paradigms").glob("*/*.yaml") if not p.name.startswith("_")}
    n = 0
    for r in csv.DictReader(SHEET.open(encoding="utf-8")):
        if r["status"] != "已确认":
            continue
        n += apply(files[r["id"]], r["design"])
    print(f"{n} file(s) updated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

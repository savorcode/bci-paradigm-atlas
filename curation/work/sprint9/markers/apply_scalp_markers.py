"""Add the scalp markers of scalp_marker_additions.csv to the paradigm files (D-088). Idempotent.

Usage (repository root): python3 curation/work/sprint9/markers/apply_scalp_markers.py
The class-level counterpart (class_marker_updates.csv) is applied with curation/work/sprint7/apply_class_markers.py.
"""
import csv, glob, re
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
n = 0
for r in csv.DictReader((HERE / "scalp_marker_additions.csv").open(encoding="utf-8")):
    path = Path(glob.glob(str(ROOT / "paradigms" / "*" / f"{r['paradigm_id']}.yaml"))[0])
    text = path.read_text(encoding="utf-8")
    have = yaml.safe_load(text).get("markers") or []
    add = [m for m in r["add_markers"].split(";") if m and m not in have]
    if not add:
        continue
    m = re.search(r"^markers:\n((?:- [^\n]+\n)+)", text, re.M)
    if not m:
        raise SystemExit(f"{r['paradigm_id']}: no markers block")
    text = text[:m.end(1)] + "".join(f"- {x}\n" for x in add) + text[m.end(1):]
    path.write_text(text, encoding="utf-8")
    n += len(add)
print(f"{n} marker(s) added")

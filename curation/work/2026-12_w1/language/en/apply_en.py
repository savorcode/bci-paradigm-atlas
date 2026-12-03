"""Replace the Chinese `protocol.distinguishing` values with the English versions in batch*.csv (D-081).

Usage (from the repository root): python3 curation/work/2026-12_w1/language/en/apply_en.py
"""
import csv, sys
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(HERE.parents[1]))
from yamledit import replace_scalar  # noqa: E402

new = {}
for f in sorted(HERE.glob("batch*.csv")):
    for r in csv.DictReader(f.open(encoding="utf-8")):
        assert r["paradigm_id"] not in new, r["paradigm_id"]
        new[r["paradigm_id"]] = r["new_value"]
backlog = {r["file"].split("/")[-1][:-5]: r["value"] for r in csv.DictReader((HERE.parent / "lang_backlog.csv").open(encoding="utf-8"))}
missing = sorted(set(backlog) - set(new)); extra = sorted(set(new) - set(backlog))
if missing or extra:
    sys.exit(f"missing {missing}\nextra {extra}")
log = []
for path in sorted((ROOT / "paradigms").rglob("*.yaml")):
    if path.name.startswith("_"):
        continue
    pid = path.stem
    if pid not in new:
        continue
    text = path.read_text(encoding="utf-8")
    old = yaml.safe_load(text)["protocol"]["distinguishing"]
    assert " ".join(old.split()) == " ".join(backlog[pid].split()), pid
    path.write_text(replace_scalar(text, ["protocol", "distinguishing"], new[pid]), encoding="utf-8")
    log.append([pid, old, new[pid]])
with (HERE / "changes_en.csv").open("w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["paradigm_id", "old_value", "new_value"]); w.writerows(log)
print(len(log), "values translated")

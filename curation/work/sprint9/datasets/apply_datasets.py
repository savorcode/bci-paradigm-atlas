"""Write the dataset links of dataset_links.csv into the paradigm files and the dataset registry (D-087).

dataset_links.csv columns: paradigm_id, dataset_id, name, url, identifier, subjects, sessions, recording_modality
(semicolon-separated), channels, source, retrieved, note, match (written to the entry). Rows with match = duplicate are skipped (the dataset is
already attached under another name). Each (paradigm, dataset_id) pair is written once; re-running is idempotent.

Usage (repository root): python3 curation/work/sprint9/datasets/apply_datasets.py
"""
import csv, glob, sys
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(HERE))
from yamlds import add_datasets  # noqa: E402

rows = [r for r in csv.DictReader((HERE / "dataset_links.csv").open(encoding="utf-8")) if r["match"] != "duplicate"]
by_pid = {}
for r in rows:
    by_pid.setdefault(r["paradigm_id"], []).append(r)
written = 0
for pid, rs in by_pid.items():
    files = glob.glob(str(ROOT / "paradigms" / "*" / f"{pid}.yaml"))
    if not files:
        sys.exit(f"{pid}: no file")
    path = Path(files[0]); text = path.read_text(encoding="utf-8")
    d = yaml.safe_load(text)
    have = {(x.get("identifier") or x.get("name")) for x in d.get("datasets") or []}
    entries = []
    for r in rs:
        if r["dataset_id"] in have:
            continue
        e = {"name": r["name"]}
        if r["url"]: e["url"] = r["url"]
        e["identifier"] = r["dataset_id"]
        if r["subjects"]: e["subjects"] = int(r["subjects"])
        if r["sessions"]: e["sessions"] = int(r["sessions"])
        if r["recording_modality"]: e["recording_modality"] = [m.strip() for m in r["recording_modality"].split(";") if m.strip()]
        if r["channels"]: e["channels"] = int(r["channels"])
        e["source"] = r["source"]; e["retrieved"] = r["retrieved"]
        if r["match"]: e["match"] = r["match"]
        if r["note"]: e["note"] = r["note"]
        entries.append(e)
    if entries:
        path.write_text(add_datasets(text, entries), encoding="utf-8")
        written += len(entries)
print(f"{written} dataset entries written to {len(by_pid)} paradigms")

"""Refresh the registries after sprint 9 (datasets and scalp markers).

1. curation/registry/datasets.csv — one row per dataset entry found in the paradigm files (D-087), keyed by its
   identifier (or name when there is none), with the paradigms that cite it.
2. curation/registry/concrete_paradigms.csv — the `datasets` column is rewritten from the paradigm files.
3. curation/registry/paradigm_markers.csv and markers.csv — marker lists and usage counts are refreshed for every
   paradigm and marker (the sprint added scalp markers to 18 paradigms and 17 classes).

Usage (repository root): python3 curation/work/sprint9/update_registry.py
"""
import csv, glob
from collections import defaultdict
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[3]
REG = ROOT / "curation" / "registry"


def rows(path):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def write(path, fields, data):
    with open(path, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, lineterminator="\r\n")
        w.writeheader()
        w.writerows(data)


concrete = {}
for p in glob.glob(str(ROOT / "paradigms" / "*" / "*.yaml")):
    d = yaml.safe_load(open(p, encoding="utf-8"))
    if isinstance(d, dict) and "class" in d and d.get("status") != "deprecated":
        concrete[d["id"]] = d

# 1. dataset registry
ds = {}
for pid, d in sorted(concrete.items()):
    for x in d.get("datasets") or []:
        if not isinstance(x, dict):
            x = {"name": str(x)}
        key = x.get("identifier") or x.get("name")
        r = ds.setdefault(key, {"dataset_id": key, "name": x.get("name", ""), "url": x.get("url", ""),
                                "doi": "", "source": x.get("source", ""), "subjects": x.get("subjects", ""),
                                "sessions": x.get("sessions", ""), "recording_modality": ";".join(x.get("recording_modality") or []),
                                "channels": x.get("channels", ""), "retrieved": x.get("retrieved", ""), "paradigm_ids": set()})
        r["paradigm_ids"].add(pid)
        if not r["url"] and x.get("url"):
            r["url"] = x["url"]
        if str(x.get("url", "")).startswith("https://doi.org/"):
            r["doi"] = x["url"].replace("https://doi.org/", "")
        for k in ("subjects", "sessions", "channels", "source", "retrieved"):
            if not r[k] and x.get(k):
                r[k] = x[k]
        if not r["recording_modality"] and x.get("recording_modality"):
            r["recording_modality"] = ";".join(x["recording_modality"])
for r in ds.values():
    r["n_paradigms"] = len(r["paradigm_ids"])
    r["paradigm_ids"] = ";".join(sorted(r["paradigm_ids"]))
fields = ["dataset_id", "name", "url", "doi", "source", "subjects", "sessions", "recording_modality", "channels",
          "retrieved", "n_paradigms", "paradigm_ids"]
write(REG / "datasets.csv", fields, sorted(ds.values(), key=lambda r: r["dataset_id"]))

# 2. datasets column of the concrete-paradigm registry
cp_path = REG / "concrete_paradigms.csv"
cp = rows(cp_path)
for r in cp:
    d = concrete.get(r["id"])
    if d is not None:
        r["datasets"] = "; ".join((x.get("name") if isinstance(x, dict) else str(x)) for x in d.get("datasets") or [])
        r["status"] = d.get("status", r.get("status", ""))
        if "first_source_status" in r:
            r["first_source_status"] = "verified" if (d.get("first_source") or {}).get("verified") else ("TBD" if "TBD" in str((d.get("first_source") or {}).get("citation", "")) else "unverified")
write(cp_path, list(cp[0].keys()), cp)

# 3. marker registries
cmark = {t["id"]: t.get("markers") or [] for t in yaml.safe_load(open(ROOT / "paradigms" / "_classes.yaml", encoding="utf-8"))["terms"]}
pm_path = REG / "paradigm_markers.csv"
pm = rows(pm_path)
for r in pm:
    d = concrete.get(r["proposed_id"])
    if d is not None:
        r["marker_ids"] = ";".join(d.get("markers") or [])
        r["class_marker_ids"] = ";".join(cmark.get(d["class"], []))
write(pm_path, list(pm[0].keys()), pm)

mk_path = REG / "markers.csv"
mk = rows(mk_path)
use_c, use_p = defaultdict(set), defaultdict(set)
for d in concrete.values():
    for m in d.get("markers") or []:
        use_p[m].add(d["id"])
        use_c[m].add(d["class"])
for r in mk:
    m = r["marker_id"]
    r.update(used_by_class=";".join(sorted(use_c[m])), used_by=";".join(sorted(use_p[m])),
             n_classes=str(len(use_c[m])), n_concrete=str(len(use_p[m])))
write(mk_path, list(mk[0].keys()), mk)
print(f"datasets.csv: {len(ds)} datasets; concrete_paradigms.csv, paradigm_markers.csv, markers.csv refreshed")

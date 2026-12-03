"""Build the sprint 8 paradigm files from the batch specifications (batch_*.py) in this folder.

Each batch module exports CLASSES (new paradigm classes) and PARADIGMS (concrete paradigms). The script writes
paradigms/<family>/<ID>.yaml for every concrete paradigm, appends the new classes to paradigms/_classes.yaml, and writes
classes_new.yaml and sources.csv next to this file for the record. Run from the repository root:

    python3 curation/work/sprint8/paradigms/build.py [--check]

--check only validates the specifications (ids, references, fields) and prints counts.
"""

from __future__ import annotations

import csv
import importlib.util
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
DATE = "2026-12-03"
FAM = {"PER": "perception", "MOT": "motor", "SSR": "steady_state", "ERR": "error", "LAN": "language", "MEM": "memory",
       "EMO": "emotion", "CTL": "control", "IMG": "imagery", "SOC": "social", "STA": "state", "STM": "stimulation"}


class Folded(str):
    pass


def folded_representer(dumper, data):
    return dumper.represent_scalar("tag:yaml.org,2002:str", str(data), style=">")


yaml.add_representer(Folded, folded_representer)


def load_batches():
    classes, paradigms = [], []
    for path in sorted(HERE.glob("batch_*.py")):
        spec = importlib.util.spec_from_file_location(path.stem, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        classes += getattr(mod, "CLASSES", [])
        paradigms += getattr(mod, "PARADIGMS", [])
    return classes, paradigms


def fold(s: str) -> Folded:
    return Folded(" ".join(s.split()))


def concrete_yaml(p: dict) -> dict:
    cls = p["id"].rsplit("-", 1)[0]
    fam = FAM[p["id"].split("-")[0]]
    pr = p["protocol"]
    proto = {"n_classes": pr.get("n_classes"), "classes": pr.get("classes")}
    proto = {k: v for k, v in proto.items() if v is not None}
    proto["cue"] = pr["cue"]
    if pr.get("stimulus_coding"):
        proto["stimulus_coding"] = pr["stimulus_coding"]
    proto["paradigm_timing"] = pr["timing"]
    proto["feedback"] = pr["feedback"]
    proto["distinguishing"] = fold(pr["distinguishing"])
    fs = {"citation": fold(p["source"]["citation"])}
    if p["source"].get("doi"):
        fs["doi"] = p["source"]["doi"]
    if p["source"].get("pmid"):
        fs["pmid"] = p["source"]["pmid"]
    fs["year"] = p["source"]["year"]
    fs["verified"] = False
    d = {
        "schema_version": "0.2", "id": p["id"], "class": cls,
        "name": {"en": p["name_en"], "zh": p["name_zh"]},
        "aliases": p.get("aliases", []), "family": fam,
        "bci_category": p["bci"], "recording_modality": p["rec"], "stimulus_modality": p["stim"],
        "markers": p["markers"],
        "description": {"en": fold(p["desc_en"]), "zh": fold(p["desc_zh"])},
        "protocol": proto, "first_source": fs,
    }
    if p.get("variants"):
        d["variants"] = p["variants"]
    if p.get("datasets"):
        d["datasets"] = p["datasets"]
    if p.get("bids_task"):
        d["interop"] = {"bids_task": p["bids_task"]}
    note = p.get("notes", "")
    d["notes"] = fold(f"[maintainer sprint 8, {DATE}] {note}".strip())
    d["status"] = "draft"
    d["contributors"] = ["maintainer"]
    return d


def class_yaml(c: dict, first: dict, markers: list[str]) -> dict:
    fam = FAM[c["id"].split("-")[0]]
    fs = {"citation": fold(first["source"]["citation"])}
    if first["source"].get("doi"):
        fs["doi"] = first["source"]["doi"]
    fs["year"] = first["source"]["year"]
    fs["verified"] = False
    return {
        "id": c["id"], "name": {"en": c["name_en"], "zh": c["name_zh"]}, "family": fam,
        "description": {"en": fold(c["desc_en"]), "zh": fold(c["desc_zh"])},
        "markers": markers, "first_source": fs, "aliases": c.get("aliases", []),
        "notes": fold(f"[maintainer sprint 8, {DATE}] New class from the sprint 8 gap analysis (D-086); class origin taken "
                      f"from {first['id']} (D-062). {c.get('notes', '')}".strip()),
        "status": "draft", "contributors": ["maintainer"],
    }


def check(classes, paradigms):
    existing = {t["id"]: t for t in yaml.safe_load((ROOT / "paradigms" / "_classes.yaml").read_text(encoding="utf-8"))["terms"]}
    markers = {p.stem for p in (ROOT / "knowledge" / "markers").glob("MK.*.yaml")}
    stim = {t["id"] for t in yaml.safe_load((ROOT / "taxonomy" / "stimulus_modality.yaml").read_text())["terms"]}
    rec = {t["id"] for t in yaml.safe_load((ROOT / "taxonomy" / "recording_modality.yaml").read_text())["terms"]}
    files = {p.stem for p in (ROOT / "paradigms").rglob("*.yaml") if not p.name.startswith("_")}
    problems = []
    new_cls = {c["id"] for c in classes}
    for c in classes:
        if c["id"] in existing:
            problems.append(f"class {c['id']} already exists")
    ids = set()
    for p in paradigms:
        pid = p["id"]
        if pid in ids or pid in files:
            problems.append(f"duplicate or existing id {pid}")
        ids.add(pid)
        cls = pid.rsplit("-", 1)[0]
        if cls not in existing and cls not in new_cls:
            problems.append(f"{pid}: class {cls} unknown")
        if not re.fullmatch(r"[A-Z]{3}-[A-Z0-9]+-\d{3}", pid):
            problems.append(f"bad id {pid}")
        for m in p["markers"]:
            if m not in markers:
                problems.append(f"{pid}: marker {m} unknown")
        for s in p["stim"]:
            if s not in stim:
                problems.append(f"{pid}: stimulus modality {s}")
        for r in p["rec"]:
            if r not in rec:
                problems.append(f"{pid}: recording modality {r}")
        for k in ("name_en", "name_zh", "desc_en", "desc_zh", "bci", "protocol", "source"):
            if not p.get(k):
                problems.append(f"{pid}: missing {k}")
        for k in ("cue", "timing", "feedback", "distinguishing"):
            if k not in p["protocol"]:
                problems.append(f"{pid}: protocol missing {k}")
        if p["protocol"]["timing"] not in ("synchronous", "asynchronous", "block", "continuous"):
            problems.append(f"{pid}: timing {p['protocol']['timing']}")
        if p["protocol"]["feedback"] not in ("none", "discrete", "continuous"):
            problems.append(f"{pid}: feedback {p['protocol']['feedback']}")
        if re.search(r"[一-鿿]", p["desc_en"] + p["protocol"]["distinguishing"] + p.get("notes", "")):
            problems.append(f"{pid}: Chinese text in an English field")
    for c in classes:
        if not any(p["id"] == c["id"] + "-001" for p in paradigms):
            problems.append(f"class {c['id']} has no -001")
    return problems


def main() -> int:
    classes, paradigms = load_batches()
    problems = check(classes, paradigms)
    if problems:
        print("\n".join(problems))
        return 1
    print(f"{len(classes)} new classes, {len(paradigms)} concrete paradigms: specifications OK")
    if "--check" in sys.argv:
        return 0
    by_id = {p["id"]: p for p in paradigms}
    # concrete files
    for p in paradigms:
        fam = FAM[p["id"].split("-")[0]]
        out = ROOT / "paradigms" / fam / f"{p['id']}.yaml"
        out.write_text(yaml.dump(concrete_yaml(p), allow_unicode=True, sort_keys=False, width=120), encoding="utf-8")
    # classes
    new_terms = []
    for c in classes:
        first = by_id[c["id"] + "-001"]
        mk = []
        for p in paradigms:
            if p["id"].rsplit("-", 1)[0] == c["id"]:
                mk += [m for m in p["markers"] if m not in mk]
        new_terms.append(class_yaml(c, first, mk))
    (HERE / "classes_new.yaml").write_text(
        "# Sprint 8: new paradigm classes merged into paradigms/_classes.yaml (D-086).\n"
        + yaml.dump(new_terms, allow_unicode=True, sort_keys=False, width=120), encoding="utf-8")
    cls_path = ROOT / "paradigms" / "_classes.yaml"
    text = cls_path.read_text(encoding="utf-8")
    if not text.endswith("\n"):
        text += "\n"
    text += yaml.dump(new_terms, allow_unicode=True, sort_keys=False, width=120)
    cls_path.write_text(text, encoding="utf-8")
    # sources.csv for the registry and the bibliographic check
    with (HERE / "sources.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["ref_role", "paradigm_id", "citation", "doi", "year", "api_url"])
        for p in paradigms:
            cls = p["id"].rsplit("-", 1)[0]
            ids = p["id"] if not (p["id"].endswith("-001") and cls in {c["id"] for c in classes}) else f"{cls};{p['id']}"
            doi = p["source"].get("doi", "")
            w.writerow(["first_source", ids, " ".join(p["source"]["citation"].split()), doi, p["source"]["year"],
                        f"https://api.crossref.org/works/{doi}" if doi else ""])
            for k in p.get("key_refs", []):
                w.writerow(["key_reference", p["id"], " ".join(k["citation"].split()), k.get("doi", ""), k.get("year", ""),
                            f"https://api.crossref.org/works/{k['doi']}" if k.get("doi") else ""])
    print(f"wrote {len(paradigms)} files, {len(new_terms)} classes appended, sources.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())

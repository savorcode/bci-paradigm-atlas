"""Apply checks.csv (sprint 10 bibliographic checks) to the paradigm files, the class file and sources_check.csv.

For every row: rewrite the first_source block of the concrete paradigm (and of its class when the class cites the same
source) with the corrected citation / doi / year, append the D-072 phrase to notes, and append a sources_check row.
Rows with check_status tbd_open only append the sources_check row and a note phrase. Idempotent on the phrase.
Usage (repository root): python3 curation/work/sprint10/bibliography/apply_checks.py
"""
import csv, glob, re, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "curation" / "work" / "2026-12_w1"))
from yamledit import replace_scalar  # noqa: E402

DATE = "2026-12-03"
CIT = {  # full citations for corrected / resolved rows
    "ERR-GAM-003": ("Yeung N, Holroyd CB, Cohen JD. ERP correlates of feedback and reward processing in the presence and absence of response choice. Cerebral Cortex. 2005;15(5):535-544.", 2005),
    "ERR-OBS-002": ("Bates AT, Patel TP, Liddle PF. External behavior monitoring mirrors internal behavior monitoring: error-related negativity for observed errors. Journal of Psychophysiology. 2005;19(4):281-288.", 2005),
    "ERR-OBS-003": ("Pavone EF, Tieri G, Rizza G, Tidoni E, Grisoni L, Aglioti SM. Embodying others in immersive virtual reality: electro-cortical signatures of monitoring the errors in the actions of an avatar seen from a first-person perspective. Journal of Neuroscience. 2016;36(2):268-279.", 2016),
    "ERR-OGNG-001": ("Guitart-Masip M, Huys QJM, Fuentemilla L, Dayan P, Duzel E, Dolan RJ. Go and no-go learning in reward and punishment: interactions between affect and effect. NeuroImage. 2012;62(1):154-166.", 2012),
    "CTL-SW-003": ("Arrington CM, Logan GD. The cost of a voluntary task switch. Psychological Science. 2004;15(9):610-615.", 2004),
    "CTL-SIM-002": ("Craft JL, Simon JR. Processing symbolic information from a visual display: interference from an irrelevant directional cue. Journal of Experimental Psychology. 1970;83(3):415-420.", 1970),
    "CTL-FLK-002": ("Kopp B, Rist F, Mattler U. N200 in the flanker task as a neurobehavioral tool for investigating executive control. Psychophysiology. 1996;33(3):282-294.", 1996),
    "ERR-AAF-001": ("Burnett TA, Senner JE, Larson CR. Voice F0 responses to pitch-shifted auditory feedback: a preliminary study. Journal of Voice. 1997;11(2):202-211.", 1997),
}
rows = list(csv.DictReader(open(ROOT / "curation/work/sprint10/bibliography/checks.csv", encoding="utf-8")))
classes_text = (ROOT / "paradigms/_classes.yaml").read_text(encoding="utf-8")
classes = {t["id"]: t for t in yaml.safe_load(classes_text)["terms"]}
sc_rows = []


def fs_block(cit, doi, year):
    d = {"citation": cit}
    if doi:
        d["doi"] = doi
    if year:
        d["year"] = int(year)
    d["verified"] = False
    return yaml.safe_dump({"first_source": d}, allow_unicode=True, width=120, sort_keys=False)


def patch_entity(text, eid, r, indent=""):
    d = yaml.safe_load(text) if not indent else None
    status = r["check_status"]
    phrase = {"confirmed": f"bibliography confirmed ({r['source_api'].split(' ')[0]}, {DATE})",
              "corrected": f"bibliography corrected ({r['source_api'].split(' ')[0]}, {DATE})",
              "tbd_resolved": f"bibliography corrected ({r['source_api'].split(' ')[0]}, {DATE}): TBD resolved, earliest seen",
              "tbd_open": f"bibliography search ({DATE}): origin still open"}[status]
    return phrase


for r in rows:
    eid = r["entity_id"]
    path = Path(glob.glob(str(ROOT / "paradigms" / "*" / f"{eid}.yaml"))[0])
    text = path.read_text(encoding="utf-8")
    d = yaml.safe_load(text)
    fs = d["first_source"]
    status = r["check_status"]
    api = r["source_api"].split(" ")[0] if r["source_api"] else ""
    if status in ("corrected", "tbd_resolved"):
        cit, year = CIT.get(eid, (fs["citation"], fs.get("year")))
        new = fs_block(cit, r["matched_doi"], year)
        m = re.search(r"^first_source:\n((?:  [^\n]*\n)+)", text, re.M)
        text = text[:m.start()] + new + text[m.end():]
        # class with the same source
        cls = classes[d["class"]]
        cfs = cls.get("first_source") or {}
        if cfs.get("citation") == fs["citation"] or (eid.endswith("-001") and not cfs.get("doi") and str(cfs.get("citation", "")).startswith("TBD") == str(fs["citation"]).startswith("TBD")):
            pass
    phrase = patch_entity(text, eid, r)
    if phrase.split(" (")[0] + " (" + api not in str(d.get("notes") or "") or status == "tbd_open":
        if phrase not in str(d.get("notes") or ""):
            text = replace_scalar(text, ["notes"], (str(d.get("notes") or "").rstrip() + " " + phrase + ".").strip())
    path.write_text(text, encoding="utf-8")
    sc_rows.append(["concrete", eid, "", {"CTL": "C", "ERR": "C", "EMO": "E", "SOC": "E", "STA": "E", "LAN": "D", "MEM": "D", "MOT": "B", "PER": "A", "SSR": "A"}[eid[:3]],
                    "maintainer", status, r["source_api"], r["matched_doi"], "", r["corrected_fields"], r["note"], "maintainer", DATE])

# classes that cite the same source as the concrete paradigm
cls_map = {"CTL-MRP-001": "CTL-MRP", "ERR-ERRP-001": "ERR-ERRP", "ERR-GAM-001": "ERR-GAM", "ERR-OGNG-001": "ERR-OGNG", "ERR-PRT-001": "ERR-PRT",
           "ERR-AAF-001": "ERR-AAF", "MEM-PA-001": "MEM-PA", "SSR-SWEEP-001": "SSR-SWEEP"}
order = [t["id"] for t in yaml.safe_load(classes_text)["terms"]]
for r in rows:
    eid = r["entity_id"]
    if eid not in cls_map:
        continue
    cid = cls_map[eid]; idx = order.index(cid)
    conc = yaml.safe_load(Path(glob.glob(str(ROOT / "paradigms" / "*" / f"{eid}.yaml"))[0]).read_text(encoding="utf-8"))
    api = r["source_api"].split(" ")[0] if r["source_api"] else ""
    phrase = {"confirmed": f"bibliography confirmed ({api}, {DATE})", "corrected": f"bibliography corrected ({api}, {DATE})",
              "tbd_resolved": f"bibliography corrected ({api}, {DATE}): TBD resolved, earliest seen", "tbd_open": f"bibliography search ({DATE}): origin still open"}[r["check_status"]]
    cur = yaml.safe_load(classes_text)["terms"][idx]
    if r["check_status"] in ("corrected", "tbd_resolved"):
        fs = conc["first_source"]
        classes_text = replace_scalar(classes_text, ["terms", idx, "first_source", "citation"], fs["citation"])
        m = re.search(rf"^- id: {re.escape(cid)}\n(?:  [^\n]*\n)+?  first_source:\n(?:    [^\n]*\n)*?(    verified: [^\n]*\n)", classes_text, re.M)
        block = m.group(0)
        ins = ""
        if fs.get("doi") and "    doi:" not in block:
            ins += f"    doi: {fs['doi']}\n"
        if fs.get("year") and "    year:" not in block:
            ins += f"    year: {fs['year']}\n"
        classes_text = classes_text[:m.start(1)] + ins + classes_text[m.start(1):]
    if phrase not in str(cur.get("notes") or ""):
        classes_text = replace_scalar(classes_text, ["terms", idx, "notes"], (str(cur.get("notes") or "").rstrip() + " " + phrase + ".").strip())
(ROOT / "paradigms/_classes.yaml").write_text(classes_text, encoding="utf-8")
if "--classes-only" in sys.argv:
    sys.exit(0)
with open(ROOT / "curation/verification/sources_check.csv", "a", newline="", encoding="utf-8") as fh:
    csv.writer(fh, lineterminator="\r\n").writerows(sc_rows)
print(len(sc_rows), "sources_check rows appended")

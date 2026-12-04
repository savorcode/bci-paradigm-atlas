# Sprint 10 — review and verification (2026-12-03/04)

Work files for decisions D-089 and D-090. Scripts run from the repository root.

- `checklist_findings.csv` — output of `scripts/review_checklist.py` (one row per finding); report in `curation/reports/review_checklist_sprint10.md`.
- `protocol_fills.csv` — protocol fields filled during the checklist pass, each with its basis.
- `bibliography/checks.csv`, `bibliography/apply_checks.py` — bibliographic checks of the D-074 leftovers and the sprint 7 entries without a check phrase; applied to the paradigm files, `_classes.yaml` and `sources_check.csv`.
- `bci_sources.csv`, `content_queue.json` — the 149 BCI paradigms and their first sources, with the URL tried for each.
- `content_checks.csv` — the content-verification rows of this sprint (also appended to `curation/verification/content_check.csv`).
- `markers/build_markers.py`, `markers/sources.csv`, `markers/marker_assignments.csv` — the seven markers created under D-089 and where they were attached.
- `siblings_review.csv` — verdicts for the 56 sibling pairs (copied to `curation/registry/siblings_reviewed.csv`).

## Order
1. `python3 scripts/review_checklist.py --out curation/reports/review_checklist_sprint10.md --csv curation/work/sprint10/checklist_findings.csv`
2. `python3 curation/work/sprint10/bibliography/apply_checks.py` (already applied; re-running appends sources_check rows again)
3. `python3 curation/work/sprint10/markers/build_markers.py`
4. `python3 curation/work/sprint9/update_registry.py`
5. `python3 scripts/validate.py && python3 scripts/lint_language.py --strict && python3 scripts/check_siblings.py && python3 scripts/verification_report.py`

## approval/ (2026-12-04, after the lead's confirmation)
- `reviewed.csv` — the 18 paradigms whose content check passed and which the lead approved; their status is `reviewed` (approval rows appended to `curation/verification/content_check.csv`).
- `source_upgrades.csv` — the six first_source replacements made under the D-090 in-place rule (old DOI → earlier DOI).

# Sprint 11 (D-091)

Working files for the December session that moved the January items forward.

- `fulltext/` — content checks with institutional access: `checks.csv` (one row per check, D-084 columns), `fixes.csv` (protocol corrections from the first source's Methods), `apply_content.py` (appends to `curation/verification/content_check.csv` and updates the YAML), `pdf_only.txt` (articles available only as PDF).
- `markers/` — knowledge-layer links for the 24 markers that had none: `links.csv`, `sources.csv`, `crossref_hits.csv`, `build_links.py`.
- `openneuro/` — events check of the 222 `config` dataset matches: `fetch_events.py`, `build_checks.py`, `events_check.csv`, `apply_checks.py`, `bids_task_fill.csv`, `fill_bids_task.py`.
- `entries/` — MOT-SATT-002, PER-TONIC-003 and the classes LAN-NWR, CTL-DSST, CTL-CGT: `build_entries.py`, `proposals_decision.csv`.

Order used:
1. `python3 openneuro/fetch_events.py ../sprint9/datasets/openneuro_matches.csv <clone dir> fetched.json`, then `build_checks.py`, `apply_checks.py`, `fill_bids_task.py`
2. `python3 markers/build_links.py`
3. `python3 entries/build_entries.py`
4. `python3 fulltext/apply_content.py`
5. `python3 curation/work/sprint9/update_registry.py`; `python3 scripts/build_website_catalog.py`; `python3 scripts/build_website_story.py`
6. `python3 scripts/validate.py && python3 scripts/lint_language.py --strict && python3 scripts/check_siblings.py && python3 scripts/verification_report.py`

Scripts were run once; re-running `apply_content.py` skips rows already logged, the other apply scripts assert the starting state.

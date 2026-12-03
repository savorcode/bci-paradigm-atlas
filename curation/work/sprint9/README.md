# Sprint 9 — public datasets and scalp marker read-out (2026-12-03)

Work files for decisions D-087 and D-088. Scripts run from the repository root.

## datasets/
- `moabb_matches.csv` — MOABB 1.7.2 dataset classes matched to concrete paradigms (match: config / related / subset / check / duplicate).
- `openneuro_matches.csv` — OpenNeuro datasets (ds000001–ds006400, selected from `dataset_description.json` / README) matched to concrete paradigms, with the recording modality read from the dataset.
- `dataset_links.csv` — all dataset rows to attach (MOABB, OpenNeuro, PhysioNet); one row per (paradigm, dataset).
- `modality_extensions.csv` — paradigms whose `recording_modality` was extended from a `config` dataset.
- `yamlds.py` — `add_datasets(text, entries)` inserts entries into the `datasets` list of a paradigm file without reformatting the rest.
- `apply_datasets.py` — writes `dataset_links.csv` into the paradigm files (idempotent; skips `duplicate`).

## markers/
- `eeg_readout.csv` — typical scalp read-out window (`window_ms`) and electrodes for 100 EEG/MEG markers (97 applied, 3 left blank).
- `marker_requests.csv` — one new marker request (imagery-period alpha/beta suppression) for the imagery paradigms without a scalp marker.
- `apply_scalp_markers.py` — adds the markers of `scalp_marker_additions.csv` to the paradigm files (idempotent).
- `scalp_marker_additions.csv`, `class_marker_updates.csv` — scalp markers added to 18 paradigms and 17 classes (applied with `curation/work/sprint7/apply_class_markers.py`).

## update_registry.py
Rebuilds `curation/registry/datasets.csv` and refreshes the dataset column of `concrete_paradigms.csv` and the marker usage of `paradigm_markers.csv` / `markers.csv`.

## Order
1. `python3 curation/work/sprint9/datasets/apply_datasets.py`
2. `python3 curation/work/sprint9/update_registry.py`
3. `python3 scripts/validate.py && python3 scripts/lint_language.py --strict`
4. `python3 scripts/coverage_report.py --out curation/reports/coverage_sprint9.md`
5. `python3 scripts/build_graph.py && python3 scripts/build_website_catalog.py && python3 scripts/build_website_story.py`

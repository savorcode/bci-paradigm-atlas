# Sprint 12 full-text content checks (D-084, second batch)

Queue: the 117 first sources that were still `blocked` after sprint 11 (`queue.csv`, one row per entity with its access route).

- `checks.csv` — one row per check in the D-084 columns used in sprint 11 (`fulltext_access: PMC` for this part).
- `fixes.csv` — protocol corrections taken from the first source's Methods.
- `queue.csv` — access route per entity: PMC, open publisher copy, repository copy, library (institutional access), library without DOI; `status` is the outcome or `to read`.

Part 1 (2026-12-08): 22 sources read through PubMed Central (NCBI E-utilities XML, or the article page opened one at a time): pass 13, fail_disputed 9, 11 protocol corrections. Three PMC records hold scanned page images only (PER-TACT-001, MOT-REACH-001, EMO-CREAC-001) and are read from the PDF with the rest.

Part 2 (2026-12-08): 16 sources read from PDFs (14 open copies already in the lead's Zotero library, plus two downloaded from an institutional repository and PMC): pass 10, fail_disputed 6, 3 protocol corrections. MOT-GRASP-003 is a configuration mismatch (cue-paced trials, three grasp types) and is left for the lead.

The remaining sources are read from PDFs saved by the lead (open copies and institutional access); no automated access to publisher sites. Rows are appended to `curation/verification/content_check.csv` and the YAML updated with `sprint11/fulltext/apply_content.py` adapted to this folder once the batch is complete.

Part 3 (2026-12-08): the 16 IEEE first sources, read from PDFs downloaded one at a time through the lead's institutional IEEE Xplore login (`fulltext_access: library`): pass 7, fail_disputed 9, 4 protocol corrections. MOT-TRACK-001 is a configuration mismatch (self-paced centre-out reaching, no moving target); MOT-MI-006 and MOT-MI-010 cite sources that do not run the entry's two-class or three-class set.

Applied (2026-12-09): `apply_content.py` appended the 54 rows to `curation/verification/content_check.csv`, set `verified: true` for the 31 passes and wrote the protocol corrections (`fixes.csv`, including three `n_classes` that follow corrected class lists). MOT-MI-008's first source was replaced in place by its sprint 10 candidate (Scherer et al. 2004, D-090) before the check row was written. Decision D-093 (draft).

Still to read (part 2): 63 sources, plus the earlier-source candidates of EMO-IAPS-001, MOT-MI-002 and MOT-PASS-001 (D-091 ruling 4) and the original source of MOT-GRASP-003 (Frontiers 2020).

Rulings (2026-12-12, D-093 confirmed): `apply_rulings.py` — MOT-GRASP-003 source upgrade of 2026-12-04 reverted; first sources replaced after full-text reading for MOT-TRACK-001, STM-ADBS-001 and MOT-CURSOR-003; candidates excluded for SSR-SSVEP-008 and PER-AAD-001; notes on MOT-MI-006 and MOT-MI-010. 28 entries with all sources verified became `reviewed` (`../approval/reviewed.csv`).

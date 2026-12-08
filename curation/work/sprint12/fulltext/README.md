# Sprint 12 full-text content checks (D-084, second batch)

Queue: the 117 first sources that were still `blocked` after sprint 11 (`queue.csv`, one row per entity with its access route).

- `checks.csv` — one row per check in the D-084 columns used in sprint 11 (`fulltext_access: PMC` for this part).
- `fixes.csv` — protocol corrections taken from the first source's Methods.
- `queue.csv` — access route per entity: PMC, open publisher copy, repository copy, library (institutional access), library without DOI; `status` is the outcome or `to read`.

Part 1 (2026-12-08): 22 sources read through PubMed Central (NCBI E-utilities XML, or the article page opened one at a time): pass 13, fail_disputed 9, 11 protocol corrections. Three PMC records hold scanned page images only (PER-TACT-001, MOT-REACH-001, EMO-CREAC-001) and are read from the PDF with the rest.

Part 2 (2026-12-08): 16 sources read from PDFs (14 open copies already in the lead's Zotero library, plus two downloaded from an institutional repository and PMC): pass 10, fail_disputed 6, 3 protocol corrections. MOT-GRASP-003 is a configuration mismatch (cue-paced trials, three grasp types) and is left for the lead.

The remaining sources are read from PDFs saved by the lead (open copies and institutional access); no automated access to publisher sites. Rows are appended to `curation/verification/content_check.csv` and the YAML updated with `sprint11/fulltext/apply_content.py` adapted to this folder once the batch is complete.

Part 3 (2026-12-08): the 16 IEEE first sources, read from PDFs downloaded one at a time through the lead's institutional IEEE Xplore login (`fulltext_access: library`): pass 7, fail_disputed 9, 4 protocol corrections. MOT-TRACK-001 is a configuration mismatch (self-paced centre-out reaching, no moving target); MOT-MI-006 and MOT-MI-010 cite sources that do not run the entry's two-class or three-class set.

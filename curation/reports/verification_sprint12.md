# 出处书目核实汇总 / Bibliographic verification summary

来源：`curation/verification/sources_check.csv`（876 行）；图谱：608 个具体范式、390 个范式类。

## 1. 各包按 check_status 计数

| 包 | confirmed | corrected | tbd_resolved | tbd_open | not_found | mismatch | 合计 |
|---|---|---|---|---|---|---|---|
| A | 117 | 32 | 57 | 4 | 5 | 0 | 215 |
| B | 51 | 89 | 5 | 0 | 6 | 0 | 151 |
| C | 35 | 107 | 6 | 9 | 15 | 0 | 172 |
| D | 45 | 96 | 21 | 4 | 3 | 0 | 169 |
| E | 74 | 84 | 5 | 0 | 6 | 0 | 169 |
| 合计 | 322 | 408 | 94 | 17 | 35 | 0 | 876 |

## 2. 各包按实体类型与 check_status 计数

| 包 | 实体类型 | confirmed | corrected | tbd_resolved | tbd_open | not_found | mismatch | 合计 |
|---|---|---|---|---|---|---|---|---|
| A | concrete | 97 | 19 | 31 | 2 | 3 | 0 | 152 |
| A | variant | 1 | 2 | 0 | 0 | 0 | 0 | 3 |
| A | class | 19 | 11 | 26 | 2 | 2 | 0 | 60 |
| B | concrete | 36 | 58 | 5 | 0 | 3 | 0 | 102 |
| B | class | 15 | 31 | 0 | 0 | 3 | 0 | 49 |
| C | concrete | 31 | 59 | 5 | 8 | 9 | 0 | 112 |
| C | variant | 0 | 2 | 0 | 0 | 0 | 0 | 2 |
| C | class | 4 | 46 | 1 | 1 | 6 | 0 | 58 |
| D | concrete | 38 | 57 | 15 | 2 | 2 | 0 | 114 |
| D | variant | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| D | class | 7 | 38 | 6 | 2 | 1 | 0 | 54 |
| E | concrete | 53 | 49 | 4 | 0 | 4 | 0 | 110 |
| E | variant | 0 | 5 | 0 | 0 | 0 | 0 | 5 |
| E | class | 21 | 30 | 1 | 0 | 2 | 0 | 54 |
| 合计 | concrete | 255 | 242 | 60 | 12 | 21 | 0 | 590 |
| 合计 | variant | 1 | 10 | 0 | 0 | 0 | 0 | 11 |
| 合计 | class | 66 | 156 | 34 | 5 | 14 | 0 | 275 |

## 3. 图谱中仍为 TBD 的 first_source

具体范式 4 个，范式类 2 个。

| 实体类型 | ID | sources_check 状态 |
|---|---|---|
| concrete | CTL-STR-002 | tbd_open |
| concrete | ERR-GAM-002 | tbd_open |
| concrete | MEM-PA-001 | tbd_open |
| concrete | SSR-SWEEP-001 | tbd_open |
| class | MEM-PA | tbd_open |
| class | SSR-SWEEP | tbd_open |

## 4. 未核实清单（not_found / tbd_open / mismatch；按每个出处的最新一行）

28 行。

| 包 | 实体类型 | ID | 状态 | 备注（截断） |
|---|---|---|---|---|
| A | concrete | PER-CAT-001 | not_found | book chapter (Ungerleider & Mishkin 1982, in Analysis of Visual Behavior, MIT Press); no DOI; Crossref/OpenAlex bibliogr |
| A | concrete | SSR-FPAS-001 | not_found | conference abstract (B-Audio 2019, Louvain-la-Neuve); not indexed by Crossref; search endpoints 429. A later journal ver |
| A | concrete | SSR-SSVEP-003 | not_found | title-only guideline record ("guidelines for visual sensitive eeg testing", Can J Neurol Sci); no DOI, no authors/year;  |
| A | concrete | SSR-SWEEP-001 | tbd_open | origin still open: Tyler et al. 1979 (IOVS 18:703, sweep VEP) and Regan 1973 (Invest Ophthalmol 12:669) have no Crossref |
| A | class | PER-CAT | not_found | class first_source identical to PER-CAT-001 (record reused, no extra fetch); book chapter (Ungerleider & Mishkin 1982, i |
| A | class | SSR-FPAS | not_found | class first_source identical to SSR-FPAS-001 (record reused, no extra fetch); conference abstract (B-Audio 2019, Louvain |
| A | class | SSR-SWEEP | tbd_open | same source as SSR-SWEEP-001: origin still open: Tyler et al. 1979 (IOVS 18:703, sweep VEP) and Regan 1973 (Invest Ophth |
| B | concrete | IMG-MA-001 | not_found | title-only citation "A new mode of EEG based communication" (R0842, Monash URL) could not be resolved: Crossref search 4 |
| B | concrete | MOT-SACC-001 | not_found | Crossref bibliographic search returned no record for Javal 1878 (hits: 2010 CUP reprint of Javal's book, unrelated 1878/ |
| B | concrete | MOT-SMS-001 | not_found | Crossref bibliographic search returned no record for the FAU dissertation (Mayville 2000); dissertations are not indexed |
| B | class | MOT-SACC | not_found | Crossref bibliographic search returned no record for Javal 1878 (hits: 2010 CUP reprint of Javal's book, unrelated 1878/ |
| B | class | MOT-SMS | not_found | Crossref bibliographic search returned no record for the FAU dissertation (Mayville 2000); dissertations are not indexed |
| B | class | IMG-MA | not_found | title-only citation "A new mode of EEG based communication" (R0842, Monash URL) could not be resolved: Crossref search 4 |
| C | concrete | CTL-STR-002 | tbd_open | origin of the single-trial computerised Stroop not searched this sprint (no single accepted origin; HED catalogue gives  |
| C | concrete | CTL-WASON-001 | not_found | not checked: Crossref bibliographic search not performed - HTTP request proxy rate limit (HTTP 429) exhausted after ~85  |
| C | concrete | ERR-GAM-002 | tbd_open | tbd_open: no bibliographic search performed - HTTP request quota exhausted (429) before the TBD rows were reached; plann |
| C | class | CTL-WASON | not_found | same source as CTL-WASON-001: not checked: Crossref bibliographic search not performed - HTTP request proxy rate limit ( |
| D | concrete | LAN-VF-001 | not_found | test manual (Benton, Hamsher & Sivan, Multilingual Aphasia Examination, AJA Associates) has no Crossref record; search r |
| D | concrete | MEM-FR-002 | not_found | handbook (Lezak et al. 2012, Neuropsychological Assessment, OUP); two Crossref bibliographic searches were refused (HTTP |
| D | concrete | MEM-PA-001 | tbd_open | origin still open: Calkins 1894 'Association' (Psychol Rev 1:476-483) not located in Crossref; Calkins 1896 'Association |
| D | class | LAN-VF | not_found | test manual (Benton, Hamsher & Sivan, Multilingual Aphasia Examination, AJA Associates) has no Crossref record; search r |
| D | class | MEM-PA | tbd_open | same source as MEM-PA-001: origin still open: Calkins 1894 'Association' (Psychol Rev 1:476-483) not located in Crossref |
| E | concrete | STA-MATB-001 | not_found | Crossref bibliographic search (query: multi-attribute task battery ... Comstock) returns only later studies using the MA |
| E | concrete | STA-MW-002 | not_found | Crossref search top hit is a 2001 PsycEXTRA conference record "Zoning out during reading: evidence for dissociations bet |
| E | concrete | STA-SLP-001 | not_found | Crossref search (Rechtschaffen Kales 1968 manual) returns only papers citing the manual; the manual itself has no Crossr |
| E | concrete | STA-SLP-002 | not_found | Crossref search (AASM Manual Scoring Sleep 2007 Iber) returns only commentaries (Schulz 2007, Collop 2012); the manual h |
| E | class | STA-MATB | not_found | Crossref bibliographic search (query: multi-attribute task battery ... Comstock) returns only later studies using the MA |
| E | class | STA-SLP | not_found | Crossref search (Rechtschaffen Kales 1968 manual) returns only papers citing the manual; the manual itself has no Crossr |

## 5. `verified: true` 的条目（内容核实，方法说明 §3）

61 条（书目核实冲刺后应为 0）。

| 实体类型 | ID |
|---|---|
| concrete | EMO-CREAC-002 |
| concrete | EMO-FILM-004 |
| concrete | ERR-ERRP-002 |
| concrete | ERR-ERRP-003 |
| concrete | ERR-OBS-001 |
| concrete | ERR-OBS-003 |
| concrete | ERR-VRPE-001 |
| concrete | IMG-AUD-001 |
| concrete | IMG-CMD-001 |
| concrete | IMG-CMD-002 |
| concrete | IMG-MA-002 |
| concrete | IMG-SAO-001 |
| concrete | IMG-SAO-002 |
| concrete | IMG-SPI-001 |
| concrete | IMG-SPI-003 |
| concrete | LAN-OVS-001 |
| concrete | LAN-OVS-002 |
| concrete | LAN-OVS-003 |
| concrete | MOT-ATT-001 |
| concrete | MOT-ATT-002 |
| concrete | MOT-ATT-003 |
| concrete | MOT-ATT-004 |
| concrete | MOT-GRASP-001 |
| concrete | MOT-GRASP-003 |
| concrete | MOT-HW-001 |
| concrete | MOT-HW-002 |
| concrete | MOT-KMI-002 |
| concrete | MOT-ME-003 |
| concrete | MOT-ME-005 |
| concrete | MOT-MI-001 |
| concrete | MOT-MI-003 |
| concrete | MOT-MI-004 |
| concrete | MOT-MI-008 |
| concrete | MOT-MI-011 |
| concrete | MOT-MI-012 |
| concrete | MOT-MI-014 |
| concrete | MOT-MRCP-002 |
| concrete | MOT-MRCP-003 |
| concrete | MOT-REACH-002 |
| concrete | PER-IDEAF-002 |
| concrete | PER-LG-001 |
| concrete | PER-MUSAT-001 |
| concrete | PER-MUSAT-002 |
| concrete | PER-ODD-006 |
| concrete | PER-ODD-008 |
| concrete | PER-ODD-009 |
| concrete | PER-TACT-001 |
| concrete | PER-TONIC-002 |
| concrete | STA-DRV-001 |
| concrete | STA-DRV-002 |
| concrete | STA-ENG-001 |
| concrete | STA-PROBE-002 |
| concrete | STA-PVT-001 |
| concrete | STA-SD-001 |
| concrete | SSR-CVEP-002 |
| concrete | SSR-CVEP-003 |
| concrete | SSR-SSMVEP-001 |
| concrete | SSR-SSVEP-002 |
| concrete | SSR-SSVEP-008 |
| concrete | SSR-SSVEP-009 |
| concrete | STM-ADBS-001 |

## 6. notes 短语一致性（D-072 / D-073；按每个出处的最新一行）

- confirmed/corrected/tbd_resolved 但 notes 缺 `bibliography confirmed|corrected`：0
- not_found/tbd_open/mismatch 但 notes 含该短语：0
- 含 D-073 短语 `origin candidate recalled, record confirmed via <API>` 的条目：108
- sources_check 行在图谱中找不到对应实体：0

## 7. 内容核实一致性（D-084）

来源：`curation/verification/content_check.csv`（285 行，149 个出处的最新结论）。按结论：pass 61、fail_replace 0、fail_disputed 30、blocked 58；YAML 中 `verified: true` 61 条。

- 不一致：0


# Changelog

All notable changes to this project are documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project adheres to [Semantic Versioning](https://semver.org).

本文件记录项目的重要变更，格式参考 Keep a Changelog，版本号遵循语义化版本。

## [Unreleased]

### Added / 新增

- 2026-12-03 · Bilingual README refresh with the SavorCode logo, a one-pass animated map of 469 active protocols, a P300 matrix speller example and a diagram tracing a dataset through to the evidence. The introduction describes the atlas’s contribution and the current closed-source status of Paradigm Factory.
  中英文首页更新：加入思维刻度标识、469 个有效具体范式的单次播放封面动图、P300 行列拼写器示例及数据关系图，说明图谱的首创范围及范式工厂目前闭源。
- Sprint 10 (D-089, D-090): per-item review checklist script (`scripts/review_checklist.py`) run over all 602 concrete paradigms; 23 empty protocol fields filled with a documented basis; bibliographic leftovers of D-074 processed (26 confirmed, 9 corrected, 5 TBD resolved, 4 still open); content verification attempted for the 149 BCI paradigms (18 pass with `verified: true`, 12 disputed with an earlier-source candidate, 119 blocked by paywalls); seven markers created from the sprint 7 requests (140 markers) and attached to six paradigms; the 56 sibling pairs flagged by `check_siblings.py` reviewed and recorded in `curation/registry/siblings_reviewed.csv`; `verification_report.py` counts the latest row per source; README counts and figures updated. After the lead's approval the 18 passed entries became the first `reviewed` paradigms, and six first sources were replaced in place by the earlier description of the same configuration (D-090).
  第十冲刺（D-089、D-090）：新增逐条核对脚本 `scripts/review_checklist.py` 并对 602 个具体范式运行；补齐 23 个空的 protocol 字段并写明依据；处理 D-074 的书目遗留（26 确认、9 更正、5 个 TBD 解决、4 个仍开放）；对 149 个 BCI 用过的范式尝试内容核实（18 个通过并置 `verified: true`，12 个存在更早来源候选记为 disputed，119 个因取不到全文 blocked）；按第七冲刺申请新建 7 个标记物（共 140 个）并挂到 6 个范式；`check_siblings.py` 标出的 56 对兄弟逐对复核并记入 `curation/registry/siblings_reviewed.csv`；`verification_report.py` 改为按每个出处的最新一行统计；README 规模数字与图片更新。负责人批准后，18 个通过内容核实的条目成为第一批 `reviewed` 范式，6 个出处按 D-090 就地换为更早的同配置文献。
- Sprint 9 (D-087, D-088): 474 public-dataset entries attached to 198 concrete paradigms from MOABB 1.7.2 (71), OpenNeuro ds000001–ds006400 (400) and PhysioNet (3), each with a match grade (`match: config` = same task configuration, `related` = same class or neighbouring task); paradigms with at least one dataset rise from 60 to 231 of 602, with 536 distinct datasets listed in the new `curation/registry/datasets.csv`. Dataset entries gained optional `sessions`, `recording_modality`, `channels`, `source`, `retrieved`, `match` and `note` fields; 28 paradigms gained the recording modality of a `config` dataset. 97 EEG/MEG markers carry a typical scalp read-out window and electrode set (`signature.window_ms`, `signature.electrodes`); 18 EEG-recorded paradigms and 17 classes gained an existing scalp marker. Coverage report section 9 (datasets by family, modality × family, sample-size distribution).
  第九冲刺（D-087、D-088）：从 MOABB 1.7.2（71 条）、OpenNeuro ds000001–ds006400（400 条）和 PhysioNet（3 条）给 198 个具体范式挂接 474 条公开数据集条目，每条带匹配等级（`match: config` = 同一任务配置，`related` = 同类或相近任务）；有数据集的具体范式由 60 个增至 231 个（共 602 个），新建 `curation/registry/datasets.csv` 列出 536 个不同数据集。数据集条目新增可选字段 `sessions`、`recording_modality`、`channels`、`source`、`retrieved`、`match`、`note`；28 个范式按 `config` 数据集补入记录模态。97 个 EEG/MEG 标记物填写典型头皮读出窗口与电极（`signature.window_ms`、`signature.electrodes`）；18 个含 EEG 的具体范式与 17 个类补充既有头皮标记物。覆盖报告新增第 9 节（按族数据集覆盖、模态 × 族、样本规模分布）。
- Sprint 8 (D-086): 79 new paradigm classes and 133 new concrete paradigms (79 class standard configurations, 9 second configurations, 45 siblings in existing classes), from the sprint 7 gap list and a per-family comparison with standard task inventories; totals 387 classes and 602 concrete paradigms. Every first source has a DOI checked against OpenAlex/Crossref (129 confirmed, 4 corrected). 16 existing classes gained the markers of their new siblings (D-061).
  第八冲刺（D-086）：新增 79 个范式类与 133 个具体范式（79 个类标准配置、9 个新类内第二配置、45 个既有类兄弟配置），来自第七冲刺缺口清单与逐族对照常用任务清单；总计 387 个类、602 个具体范式。全部 first_source 有 DOI 并经 OpenAlex/Crossref 核对（129 条确认、4 条更正）。16 个既有类按 D-061 补充兄弟所用标记物。
- Language rules (D-081) and `scripts/lint_language.py`: fields with `en`/`zh` keys are written separately per language; every other free-text field is English only. The script reports mixed values (MIX, error; also run in CI) and values in the wrong language (LANG, warning; error with `--strict`). 126 values fixed (bilingual labels removed from `protocol.distinguishing`, Chinese remarks in `stimulus_coding` and status words in `notes` rewritten in English): MIX 0; the 301 Chinese `distinguishing` values were then translated into English, so `--strict` reports 0 and CI runs it in strict mode.
  语言规范（D-081）与 `scripts/lint_language.py`：含 `en`/`zh` 键的字段分语言填写，其余自由文本一律英文。脚本报告混写（MIX，错误，已加入 CI）与语言不符（LANG，警告；`--strict` 时为错误）。修正 126 个值（去掉 `distinguishing` 的双语前缀，`stimulus_coding` 中的中文说明与 `notes` 中的中文状态词改为英文）：MIX 为 0；随后 301 条中文 `distinguishing` 全部译为英文，`--strict` 为 0，CI 以严格模式运行。
- Chinese glosses for the remaining 60 constructs (D-083; all 95 constructs now have one); English Cognitive Atlas remarks of 4 constructs moved to the new optional vocabulary field `cognitive_atlas_note`.
  为其余 60 个构念补中文释义（D-083；95 个构念全部有释义）；4 个构念的英文 Cognitive Atlas 说明移入新的可选字段 `cognitive_atlas_note`。
- Content-verification record (D-084): `curation/verification/content_check.csv` (header only) and section 7 of `scripts/verification_report.py`, which checks that `verified: true`, the latest check outcome and the notes phrase `content verified (<access>, <date>)` agree.
  内容核实记录格式（D-084）：新增 `curation/verification/content_check.csv`（仅表头）；`scripts/verification_report.py` 第 7 节检查 `verified: true`、最新核实结论与 notes 短语 `content verified (<来源>, <日期>)` 三者一致。

- Knowledge layer (sprint 4): construct vocabulary 6 → 81 (IDs aligned with the paradigm factory; 53 mapped to Cognitive Atlas); region vocabulary 5 → 43 (MNI152, with Brodmann / AAL3 / HCP-MMP1.0 correspondences); generators and indexes for 50 widely used markers (92 generator links, 142 index links, grades A 74 / B 103 / C 57), every link with at least one Crossref/OpenAlex-checked source; 215 new literature leads (R1344–R1558). Decisions D-075, D-076; report `curation/reports/knowledge_layer_sprint4.md`.
  知识层（第四冲刺）：构念词表 6 → 81（ID 与范式工厂一致，53 个对齐 Cognitive Atlas）；脑区词表 5 → 43（MNI152，附 Brodmann / AAL3 / HCP-MMP1.0 对应）；为 50 个常用标记物补生成源 92 条、反映构念 142 条（A 74 / B 103 / C 57），每条至少一条经 Crossref/OpenAlex 检索确认的出处；新增文献线索 215 条（R1344–R1558）。决策 D-075、D-076；报告见 `curation/reports/knowledge_layer_sprint4.md`。
- Sprint 7: gap analysis against Cognitive Atlas (852 tasks; 87 % of experimental tasks already covered), MOABB, BNCI Horizon and recent reviews; 24 new paradigm classes and 36 concrete paradigms from it (D-080), plus D-079: 7 vocabulary terms, 4 new markers (with the marker type `peripheral_physiology`), 6 concrete paradigms (brain–spine interface walking, BCI-FES for stroke and tetraplegia, automated operation span, vernier crowding, single-number comparison) and hybrid-BCI variants. Totals: 308 classes, 469 active concrete paradigms, 133 markers (109 with links, 453 links), 1,867 literature leads.
  第七冲刺：对照 Cognitive Atlas（852 项任务，实验类任务已覆盖 87%）、MOABB、BNCI Horizon 与近年综述做缺口分析，据此新增 24 个范式类、36 个具体范式（D-080）；执行 D-079：新增 7 个词表条目、4 个标记物（新标记物类型 `peripheral_physiology`）、6 个具体范式（脑–脊髓接口行走、卒中与四肢瘫 BCI-FES、自动化运算广度、游标拥挤、单数比较）及混合 BCI 变体。合计：范式类 308、有效具体范式 469、标记物 133（有关联 109 个、关联 453 条）、文献线索 1,867 条。
- Sprint 6: 17 new paradigm classes and 23 concrete paradigms (D-078; 284 classes, 427 active concrete paradigms), including temporal-order and simultaneity judgement, visual crowding, sound localisation, partial report, associative inference, complex span, trail making, number comparison / SNARC, affect-modulated startle, approach–avoidance, conversational turn-taking, public goods game, reading aloud, mental fatigue, sleep deprivation, repetitive TMS / theta-burst and transcranial random noise stimulation; generators and indexes for 24 more markers (105 markers with links, 436 links: A 107 / B 203 / C 126); 130 new literature leads (R1677–R1806). Requests and proposals are listed in D-079.
  第六冲刺：新增 17 个范式类、23 个具体范式（D-078；范式类 284、有效具体范式 427），并为 24 个标记物补生成源与反映构念（有关联的标记物 105 个，关联 436 条：A 107 / B 203 / C 126）；新增文献线索 130 条（R1677–R1806）。申请与提议见 D-079。
- Knowledge layer, second round (sprint 5): 9 constructs and 2 regions added per D-076 (90 constructs, 45 regions; `BR.temporoparietal_junction` deprecated in favour of `BR.TPJ`); 13 sprint-4 links moved to the new terms; generators and indexes for 30 more markers (81 markers with links in total: 137 generator links, 207 index links, grades A 88 / B 154 / C 102); 117 new literature leads (R1559–R1675). Vocabulary schema: optional `status` and `replaced_by`; `validate.py` warns when a deprecated term is used. Decisions D-075, D-076 confirmed, D-077 drafted; report `curation/reports/knowledge_layer_sprint5.md`.
  知识层第二轮（第五冲刺）：按 D-076 新增构念 9 个、脑区 2 个（构念 90、脑区 45；`BR.temporoparietal_junction` 弃用，改用 `BR.TPJ`）；冲刺 4 的 13 条关联改挂新词；再为 30 个标记物补生成源与反映构念（有关联的标记物共 81 个：生成源 137 条、反映构念 207 条，A 88 / B 154 / C 102）；新增文献线索 117 条（R1559–R1675）。词表 schema 新增可选字段 `status`、`replaced_by`，校验脚本对已弃用 ID 给出警告。D-075、D-076 确认，D-077 草案；报告见 `curation/reports/knowledge_layer_sprint5.md`。
- Vocabulary per D-077: `BR.inferior_colliculus`, `BR.insula` (parent of the insula subregions), `CN.statistical_learning`, `CN.music_syntax` (92 constructs, 47 regions); four marker links moved to the new terms.
  按 D-077 更新词表：新增下丘、岛叶（前、后岛叶的上位）、统计学习、音乐句法（构念 92、脑区 47）；4 个标记物的关联改挂新词。
- `scripts/export_zotero.py`: exports `curation/literature.csv` as Zotero RDF with collections by paradigm family and by marker, for the team Zotero group library.
  `scripts/export_zotero.py`：把文献表导出为 Zotero RDF，按范式族和标记物分好文件夹，供导入团队 Zotero 群组库。
- Website: new one-page, bilingual project site (`website/index.html`) with mini games, an interactive knowledge network, a dot field of all paradigms and a Paradigm Factory test run; data from `scripts/build_website_story.py` (`website/story-data.json`, checked in CI). The previous page moves to `website/classic/`. The site is served from the company server at atlas.mentiscale.com (`deploy/`); Latin fonts are self-hosted and the Vercel configuration is removed. The page opens in the dark theme (a header button switches to light) and has a guide mascot, Neuri, that reacts to the mini games, plus doodles, stickers and confetti.
  网站：新的单页双语项目网站，包含小游戏、可交互的知识网络、全部范式点阵和范式工厂试运行；数据由 `scripts/build_website_story.py` 生成（`website/story-data.json`，CI 检查）。原页面移至 `website/classic/`。网站改由公司服务器提供（atlas.mentiscale.com，配置见 `deploy/`），西文字体自托管，移除 Vercel 配置。页面默认深色（页眉按钮可切换浅色），新增会随小游戏做出反应的向导吉祥物 Neuri，以及涂鸦、贴纸和彩带等动效。
- Schema: optional `atlas_refs`, `coordinate_space`, `sources`, `notes` for vocabulary terms.
  schema：词表条目新增可选字段 `atlas_refs`、`coordinate_space`、`sources`、`notes`。

### Changed / 变更
- Review approval: an entry becomes `reviewed` when its sources pass content verification and the project lead approves (D-085); the earlier requirement of a second maintainer who is not a contributor is withdrawn (methodology §6, CONTRIBUTING, verification README and report).
  审核批准：条目在出处通过内容核实、负责人批准后改为 `reviewed`（D-085）；取消“非贡献者本人的第二位维护者批准”的要求（方法说明 §6、CONTRIBUTING、核实 README 与报告脚本同步修改）。
- Family `imagery` (IMG) renamed from "Non-motor imagery / 非运动想象" to "Mental imagery and mental tasks / 心理意象与心理任务", with a definition (D-082); prefix and identifiers unchanged. Separating the cognitive-domain and elicitation axes of the 12 families is recorded as a schema 0.3 proposal.
  范式族 `imagery`（IMG）由"非运动想象"改名为"心理意象与心理任务"，并新增族定义（D-082）；前缀与 ID 不变。12 个族的认知领域轴与诱发方式轴分离作为 schema 0.3 提议记录。

## [0.1.0] - 2026-10-08

First feature release after v0.0.1. The three seed paradigms grow into an atlas covering all 12 paradigm families, with two-level paradigm identifiers (schema 0.2) and a reproducible `protocol` for every concrete paradigm. Counts: 267 paradigm classes, 405 concrete paradigm files (404 active, 1 deprecated; all active ones with `protocol`), 129 markers, 294 candidates, 1,322 literature leads, 1,626 paradigm–literature links. All 682 first sources (404 concrete paradigms, 267 classes, 11 variants) were checked against Crossref/OpenAlex: 168 confirmed, 379 corrected, 88 TBD resolved, 12 TBD open, 35 not found, 0 mismatches; first sources TBD: 9 concrete paradigms, 3 classes. Content verification against the full text has not been done yet, so `verified: true` is 0 and every entry is `draft`. Identifier meanings are frozen from this release (D-063). The work was organised internally in three milestones: M1 first-pass skeletons (2026-10-03), M2 two-level identifiers and protocols (2026-10-05), M3 bibliographic verification (2026-10-07). Release notes: `curation/reports/release_v0.1.0.md`.
v0.0.1 之后的第一个功能版本。3 个种子范式扩展为覆盖全部 12 个范式族的图谱，采用两级范式标识符（schema 0.2），每个具体范式都有可复现的 `protocol`。数量：范式类 267、具体范式文件 405（有效 404、作废 1；有效者全部有 `protocol`）、标记物 129、候选 294、文献线索 1,322、范式–文献关联 1,626。全部 682 条源头（404 个具体范式、267 个范式类、11 个变体）已与 Crossref / OpenAlex 比对：一致 168、更正 379、TBD 找到候选 88、TBD 仍开放 12、查不到 35、指向另一篇 0；first_source 为 TBD：具体范式 9、范式类 3。尚未对照原文做内容核实，`verified: true` 为 0，所有条目为 `draft`。自本版起标识符含义冻结（D-063）。工作在内部按三个里程碑组织：M1 第一遍骨架（2026-10-03）、M2 两级标识符与协议（2026-10-05）、M3 出处书目核实（2026-10-07）。发布说明见 `curation/reports/release_v0.1.0.md`。

### Added / 新增
- Paradigms: 264 first-pass entries from five curation packages plus STM-PBM-001 (267 classes across 12 families), then split into 405 concrete paradigms (138 new, e.g. MOT-MI-001…-011, PER-ODD-001…-009, SSR-SSVEP-001…-008), each with a `protocol` block (`n_classes`, `classes`, `cue`, `stimulus_coding`, `paradigm_timing`, `feedback`, `distinguishing`).
  范式：5 个工作包第一遍建成 264 个条目，另有维护者代建的 STM-PBM-001（12 个族共 267 个范式类）；随后拆分为 405 个具体范式（新增 138 个，如 MOT-MI-001…-011、PER-ODD-001…-009、SSR-SSVEP-001…-008），每个都有 `protocol` 块。
- Schema 0.2: `schema/paradigm_class.schema.json` and the class registry `paradigms/_classes.yaml` (267 classes); required `class` and optional `protocol` in `paradigm.schema.json`.
  schema 0.2：新增范式类 schema 与登记表 `paradigms/_classes.yaml`（267 个范式类）；范式 schema 新增必填 `class` 与可选 `protocol`。
- Markers: descriptions for 107 marker skeletons and 18 newly requested markers (e.g. MK.vMMN, MK.MLR, MK.Pd, MK.intermodulation, MK.subthalamic_beta, MK.BOLD_left_IFG); 129 markers in total.
  标记物：为 107 个骨架编写描述，新增 18 个申请的标记物（如 MK.vMMN、MK.MLR、MK.Pd、MK.intermodulation、MK.subthalamic_beta、MK.BOLD_left_IFG）；共 129 个。
- Curation records: 85 curator-proposed candidates (C210–C294); 249 curator-search literature leads (R1095–R1343) with a `qa_flag` column (D-055); `curation/registry/concrete_paradigms.csv`; class-level columns in `candidates.csv`, `markers.csv` and `paradigm_markers.csv`.
  策展记录：策展人提出的候选 85 个（C210–C294）；策展人检索线索 249 条（R1095–R1343），新增 `qa_flag` 列（D-055）；具体范式登记表 `concrete_paradigms.csv`；`candidates.csv`、`markers.csv`、`paradigm_markers.csv` 增加范式类层级的列。
- Source verification: `curation/verification/sources_check.csv` (682 rows) and per-package process files (`curation/work/pkg_<X>/sprint3/`); notes phrases `bibliography confirmed|corrected (<API>, <date>)` (635 entries) and `origin candidate recalled, record confirmed via <API>` (108 entries).
  出处核实：结果表 `sources_check.csv`（682 行）与各包过程文件；notes 固定短语 `bibliography confirmed|corrected (<API>, <date>)`（635 条）与 `origin candidate recalled, record confirmed via <API>`（108 条）。
- Draft stimulus-modality terms `pharmacological` and `optical_stimulation` (D-045, D-046), pending confirmation.
  刺激模态草案词条 `pharmacological`（药物给予）与 `optical_stimulation`（组织光刺激），待例会确认。
- Scripts: `coverage_report.py` (Markdown coverage report), `check_siblings.py` (compares the concrete paradigms of each class on numbering criteria 1–4; 0 duplicates, 35 pairs to review), `verification_report.py` (bibliographic verification summary), `build_overview.py` (Excel overview; needs the optional `openpyxl`).
  脚本：覆盖度报告、兄弟差异检查（0 对完全相同，35 对待复核）、出处核实汇总、Excel 总览（需可选依赖 openpyxl）。
- Reports in `curation/reports/`: release notes `release_v0.1.0.md`, coverage `coverage_v0.1.0.md` (with milestone snapshots `coverage_M1.md`, `coverage_M2-start.md`, `coverage_M2.md`, `coverage_M3.md`), QA and sprint reports, `verification_sprint3.md`, and the Excel overview `BCI范式图谱_v0.1.0_总览.xlsx`; search records S-002 – S-004 and the S-005 plan in `curation/search_protocol.md`.
  `curation/reports/` 下的报告：发布说明、本版覆盖度（另附里程碑快照）、QA 与冲刺总结、核实报告、Excel 总览；`search_protocol.md` 新增检索记录 S-002 – S-004 与 S-005 计划。

### Changed / 变更
- Two-level identifiers (D-057): a paradigm class `<FAMILY>-<SHORT>` holds the shared mechanism (markers, constructs, origin); a concrete paradigm `<FAMILY>-<SHORT>-<NNN>` is one reproducible protocol. A new serial number is given when the class/condition set, stimulus or cue type (incl. coding), trial structure or feedback mode changes; `variants` are parameter-level only. All paradigm files migrated (added `class`); `schema_version` "0.2" for paradigms, markers and vocabularies. Methodology §1 and §6 rewritten (en/zh) with an MI numbering example table; template, CONTRIBUTING, PR template and issue form updated.
  两级标识符（D-057）：范式类记录共同机制，具体范式是一个可复现协议；类别/条件集、刺激或提示类型（含编码）、试次结构、反馈方式任一改变即取新序号，`variants` 只记参数级变化。全部范式文件迁移（加 `class`）；`schema_version` 改为 "0.2"。方法说明 §1、§6 中英文重写并加 MI 给号示例表；模板、贡献指南、PR 模板与 Issue 表单同步更新。
- First sources: 379 bibliographic corrections (DOI added 184, pages 178, issue 116, year 106, authors 93, volume 92; e.g. CTL-WCST-001 volume 34→38, STA-HYPN-001 first author Spiegel→Jiang, STA-MED-001 1973 reprint→1966 original) and 88 TBD origins resolved (e.g. PER-ABR-001 Jewett & Williston 1971, STA-SCP-001 Elbert et al. 1980); class origins of MEM-TMR, STA-NF, SOC-CYB and EMO-THREAT changed; 328 class updates from the packages applied to `paradigms/_classes.yaml` (descriptions generalised, marker unions, aliases, four classes renamed). Methodology §3 defines the two verification levels.
  源头：书目更正 379 条（补 DOI 184、页码 178、期号 116、年份 106、作者 93、卷 92；如 CTL-WCST-001 卷 34→38、STA-HYPN-001 第一作者、STA-MED-001 1973 重印本→1966 原文），TBD 找到候选 88 条；MEM-TMR、STA-NF、SOC-CYB、EMO-THREAT 的类源头变更；`_classes.yaml` 合入各包 328 条修改（描述泛化、标记物并集、别名、4 个类改名）。方法说明 §3 加两级核实定义。
- Cross-package duplicates merged (STM-CLAS-001 → STA-CLAS-001, SOC-CIT-001 → MEM-CIT-001, IMG-WORD-001 → LAN-VF-001 variant; D-034 – D-036); SSR-SSVEP-006 deprecated into SSR-SSVEP-005 (D-058); retired IDs are not reused. Seed entries enriched with merged-candidate variants and aliases and rewritten in block YAML (D-054).
  合并跨包重复条目（D-034 – D-036）；SSR-SSVEP-006 作废并入 SSR-SSVEP-005（D-058）；作废 ID 不复用。种子条目补充并入候选的变体与别名，改为块状 YAML（D-054）。
- `candidates.csv` status vocabulary unified (D-033); 8 misassigned leads moved (D-055); PET added to six hemodynamic markers (D-050); registries (`markers.csv` `used_by`, `paradigm_markers.csv`) regenerated from the files.
  `candidates.csv` 状态取值统一（D-033）；8 条错配线索改配（D-055）；6 个血流动力学标记物加入 PET（D-050）；登记表改为从文件重新生成。
- `validate.py` checks the class registry and fails when a class's markers are not a superset of its concrete paradigms' markers; `build_graph.py` adds `paradigm_class` nodes and `instance_of` edges (811 nodes, 1,435 edges); `check_siblings.py`, `build_graph.py` and `coverage_report.py` skip `status: deprecated` entries.
  校验脚本检查范式类登记表，并以错误级检查"类标记物 ⊇ 具体范式标记物"；图谱导出增加范式类节点与 `instance_of` 边（811 节点、1,435 边）；兄弟检查、图谱导出与覆盖度报告跳过作废条目。

### Fixed / 修正
- Chinese bold text that CommonMark renderers showed as raw `**…**` (17 places): full-width punctuation moved outside the bold span.
  中文加粗在 CommonMark 渲染器中显示为原始 `**…**`（17 处）：全角标点移到加粗外。
- All CSV files start with a UTF-8 BOM so that Excel on Windows shows Chinese correctly; scripts read CSV as `utf-8-sig`.
  全部 CSV 文件加 UTF-8 BOM，Windows 版 Excel 中文不再乱码；脚本以 `utf-8-sig` 读取。
- D-057 numbering example corrected to the actual files (MOT-MI-003 = Ofner et al. 2017, MOT-MI-011 = Jeong et al. 2020; D-067); outdated notes and distinguishing texts found in QA corrected.
  更正 D-057 给号示例（D-067）；QA 中发现的过时 notes 与 distinguishing 已修正。

### Decisions / 决议
- Confirmed: D-057 (two-level identifiers), D-058 (number of homogeneous targets is a parameter; adding/removing a rest class is criterion 1), D-061 (concrete-paradigm markers are those documented; `marker inherited from class`, `stand-in marker`; class markers = union), D-062 (class origin = earliest bibliographically identifiable original study; `-001` = canonical configuration, never renumbered), D-063 (identifier meanings frozen from v0.1.0; IMG-MA-001/-002 not swapped; STA-SCP-001 redefinition accepted), D-072 (two-level source verification: bibliographic vs content; only content verification sets `verified: true`), D-073 (recalled DOI candidates allowed as query keys when the fetched record matches).
  已确认：D-057（两级标识符）、D-058（同质目标个数是参数；增删静息类属准则 1）、D-061（具体范式写有文献记载的标记物；类标记物 = 并集）、D-062（类源头 = 最早的书目可识别原始研究；`-001` 为标准配置，永不改号）、D-063（标识符含义自 v0.1.0 起冻结；IMG-MA-001/-002 不对调；接受 STA-SCP-001 改义）、D-072（两级核实：书目 vs 内容，只有内容核实设 `verified: true`）、D-073（取回记录一致时允许以回忆的候选 DOI 作查询键）。
- Drafts pending the next meeting: D-001 – D-056 (candidate decisions, origin vs first neural recording, status vocabulary, boundaries, taxonomy, markers; those marked "executed" are already applied), D-059, D-060, D-064 – D-070, and D-074 (47 not-found / TBD-open rows deferred until institutional database access).
  待例会确认的草案：D-001 – D-056（标"已执行"者已落实到文件）、D-059、D-060、D-064 – D-070，以及 D-074（47 行查不到 / TBD 开放，待取得机构数据库访问后处理）。

## [0.0.1] - 2026-10-01

### Added
- First public statement of the BCI Paradigm Atlas and Paradigm Factory concepts by 思维刻度 SavorCode.
  思维刻度首次公开提出脑机范式图谱与范式工厂概念。
- Two-layer data model: paradigm catalog and neural knowledge base (markers, regions, constructs).
  双层数据模型：范式目录与神经知识库（标记物、脑区、认知构念）。
- JSON Schemas v0.1 for paradigms, markers and vocabularies.
  范式、标记物与词表的 JSON Schema v0.1。
- Controlled vocabularies: recording modality, stimulus modality, paradigm family, marker type, evidence grade.
  受控词表：记录模态、刺激模态、范式族、标记物类型、证据等级。
- Methodology: definitions, inclusion criteria, source rules, origin attribution and evidence grading.
  方法说明：定义、纳入标准、出处规则、源头认定与证据分级。
- Seed entries (draft): oddball, cued motor imagery and SSVEP paradigms; P3a, P3b, SMR ERD/ERS and SSVEP markers.
  种子条目（草案）：Oddball、提示性运动想象、SSVEP 范式；P3a、P3b、SMR ERD/ERS、SSVEP 标记物。
- Validation with cross-reference checks, knowledge graph export, and continuous integration.
  含交叉引用检查的校验、知识图谱导出与持续集成。

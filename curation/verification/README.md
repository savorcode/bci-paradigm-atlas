# curation/verification/ — 第三冲刺：出处核实

## 两级核实（D-072，已确认 2026-10-07；D-073 凭记忆候选 DOI 的处理；D-074 遗留清单）

| 级别 | 含义 | 由谁做 | 写入哪里 |
|---|---|---|---|
| **书目核实**（bibliographic） | 题名、作者、年份、期刊、卷期页、DOI/PMID 与 Crossref 或 PubMed 的权威记录一致，必要时更正 | 审核人（本冲刺），用 Crossref / OpenAlex / PubMed 接口 | `sources_check.csv`；YAML 字段更正；`notes` 加 `bibliography confirmed (Crossref, 2026-10-05)` |
| **内容核实**（content） | 对照原文全文，确认该文献确实描述了该范式/配置，且是最早的 | 维护者或审核人，需要全文访问 | `verified: true`（方法说明 §3 的含义不变） |

本冲刺只做**书目核实**，`verified` 仍为 false。书目核实通过不等于内容核实通过。

## 内容核实的记录格式（D-084，2026-12-03 定稿）

内容核实的含义不变（D-072：对照原文全文，确认该文献描述了该范式/配置，且按 D-031、D-062 的口径是最早的；只有它能把 `verified` 置为 true）。本节只规定**怎么记**。

### 1. `content_check.csv`（一行一次核实，只追加不改写）

同一出处可以有多行（例如先 `blocked`，取得全文后再 `pass`）；**以日期最新的一行为准**。

| 列 | 取值 / 写法 |
|---|---|
| `entity_type` | `concrete`（具体范式 first_source）/ `variant`（变体 source）/ `class`（范式类 first_source） |
| `entity_id`, `variant_name` | 条目 ID；变体行填变体 `name`，其余留空 |
| `source_doi`, `source_pmid` | 核实时 YAML 中的出处标识符；之后若出处被改，报告会提示“核实后出处已变” |
| `fulltext_access` | 全文来源：`PMC`、`publisher`、`library`、`author`、`preprint`、`archive`；与 notes 短语中的写法相同 |
| `fulltext_ref` | 可复查的指向：PMCID、DOI 链接或馆藏号；**不存全文、不摘抄原文** |
| `locator` | 任务描述所在位置，如 `Methods 2.2; Fig. 1` |
| `describes_task` | `yes` / `partial` / `no`：文献是否描述了该任务 |
| `match_classes`, `match_cue`, `match_timing`, `match_feedback` | 对应编号四准则（类别集、提示/编码、试次结构、反馈）：`yes` / `no` / `na`；`no` 须在 `note` 写明原文是什么 |
| `earliest` | `yes`（检索后未发现更早来源，检索范围写在 `note`）/ `no`（D-031、D-062 口径） |
| `earlier_candidate` | `earliest = no` 时填更早文献（引文或 DOI） |
| `outcome` | `pass` / `fail_replace` / `fail_disputed` / `blocked`，见下 |
| `replaced_by` | `fail_replace` 时填新条目 ID |
| `checker`, `approver`, `date` | 核实人；批准人（转 `reviewed` 时必填，且不得是该条目的 contributor）；`YYYY-MM-DD` |
| `note` | 简短说明，英文（D-081） |

### 2. 结论与 YAML 中的写法

| `outcome` | 条件 | YAML |
|---|---|---|
| `pass` | `describes_task = yes`；四准则无 `no`；`earliest = yes` | 出处 `verified: true`；notes（变体为 `note`）加 `content verified (<fulltext_access>, <date>)` |
| `fail_replace` | 文献没有描述该配置、四准则有 `no`，或找到了更早的源头且须换源（`protocol` 不按原文改写：条目含义自 v0.1.0 冻结，D-063） | 旧条目 `status: deprecated`，按 D-063 给新号（`replaced_by`），新条目从 `draft` 开始 |
| `fail_disputed` | 有分歧但不足以换源（如年份口径、只有转述） | `verified` 保持 false；notes 加 `content disputed (<date>): <一句英文说明>` |
| `blocked` | 拿不到全文 | YAML 不变 |

改为 `reviewed`：条目的全部出处最新结论为 `pass`，且该行 `approver` 不是条目的 contributor（方法说明 §6）。

### 3. 检查

`python3 scripts/verification_report.py` 第 7 节核对：`verified: true` ⇔ 最新结论 `pass` ⇔ notes 有 `content verified (…)`，且短语中的来源与日期与 CSV 一致；`fail_disputed` 有 `content disputed` 短语；`fail_replace` 的旧条目已作废；CSV 中的 DOI 与 YAML 一致；`reviewed` 条目有合格的批准人。不一致数应为 0。

schema 0.3 若采纳 D-072 第 5 款的 `source_check.content`，其日期即取本表 `pass` 行的 `date`。

## 文件

- `queue_pkg_X.csv`：每个包要核的出处（具体范式、变体、范式类的 first_source）。
- `content_check.csv`：内容核实记录（D-084，见上节；2026-12-03 起，仅表头）。
- `sources_check.csv`：核实结果（维护者汇总，682 行，2026-10-07）。列：entity_type（concrete / variant / class）, entity_id, variant_name（仅变体行）, pkg, pkg_reviewer, check_status, source_api, matched_doi, matched_pmid, corrected_fields, note, checker, date。凭记忆候选 DOI 的行 note 含 "D-073: candidate from memory, record confirmed by API"。汇总脚本：`scripts/verification_report.py`。
  - check_status 取值：`confirmed`（一致）、`corrected`（有字段更正）、`mismatch`（DOI/PMID 指向另一篇，需人工）、`not_found`（查不到）、`tbd_resolved`（原 TBD 已找到源头候选）、`tbd_open`（仍无源头）。
- 过程文件在 `curation/work/pkg_X/sprint3/`。

## 工具可达性（2026-10-05 测试）

| 来源 | 状态 |
|---|---|
| Crossref REST（按 DOI 取记录、按书目检索） | 可用 |
| OpenAlex（按 DOI 取记录） | 可用，偶尔 429 |
| PubMed 文章页（按 PMID） | 可用 |
| Google Scholar、PubMed E-utilities、Semantic Scholar | robots.txt 禁止 |
| 出版社全文（Elsevier、APA 等） | 多数被拒 |

# 2026-12 第 1 周：规则与工具

决策：D-081（语言规范）、D-082（IMG 族改名，分类轴 schema 0.3 提议）、D-083（构念中文释义）、D-084（内容核实记录格式）、D-085（审核批准由负责人作出）。

| 目录 / 文件 | 内容 |
|---|---|
| `yamledit.py` | 在 YAML 文件中原位替换单个值、其余内容不动的辅助函数（下面两个脚本共用） |
| `language/apply_language_fixes.py` | D-081 执行脚本：规则 R1–R3 与手写英文 M；改动逐条记入 `changes.csv`（126 个值） |
| `language/manual.csv` | 手写英文：20 条 `stimulus_coding` 说明、3 条中英重复的 `distinguishing` |
| `language/lang_backlog.csv` | 第一次执行后 `lint_language.py --csv` 的输出：301 条中文 `distinguishing` |
| `language/en/batch1–5.csv`, `en/apply_en.py`, `en/changes_en.csv` | 301 条的英文译文与写入脚本；执行后 `lint_language.py --strict` 为 0 |
| `constructs/zh_glosses.csv` | 60 个构念的中文释义（56 个来自 10-28 交接，4 个本次核对发现） |
| `constructs/apply_glosses.py` | D-083 执行脚本：写入 `knowledge/constructs.yaml`，英文 Cognitive Atlas 说明移入 `cognitive_atlas_note` |
| `families/schema_0.3_axis_proposal.md` | 12 个族分类轴分离的 schema 0.3 提议 |
| `verification/` | 内容核实格式说明见 `curation/verification/README.md`“内容核实的记录格式”一节，模板为 `curation/verification/content_check.csv` |

复现（在仓库根目录，基于 main 0002d04）：

```bash
python3 curation/work/2026-12_w1/language/apply_language_fixes.py
python3 curation/work/2026-12_w1/constructs/apply_glosses.py
python3 curation/work/2026-12_w1/language/en/apply_en.py
python3 scripts/lint_language.py --strict # MIX 0, LANG 0
python3 scripts/validate.py               # 0 problem(s)
```

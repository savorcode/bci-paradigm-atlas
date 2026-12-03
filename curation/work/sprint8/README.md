# Sprint 8（2026-12 第 2 次会话）：扩展到 600+

决策 D-086。目标 D：在现行纳入标准下把具体范式扩展到 600 个以上。

| 文件 | 内容 |
|---|---|
| `gap/gap_summary.md` | 缺口分析：筛过的来源、新增 79 个类与 45 个兄弟配置的清单、未收录项及原因 |
| `paradigms/batch_1_perception.py`, `batch_2_cognition.py`, `batch_3_affect_state.py` | 133 个具体范式与 79 个新类的规格（含出处、协议、区别说明） |
| `paradigms/build.py` | 由规格生成 `paradigms/<family>/<ID>.yaml`、追加 `_classes.yaml`、写出 `classes_new.yaml` 与 `sources.csv` |
| `class_marker_updates.csv` | 16 个既有类因新增兄弟而补充的标记物（D-061 超集规则），由 `../sprint7/apply_class_markers.py` 应用 |
| `integrate_paradigms.py` | 写入 `literature.csv`（+128）、`paradigm_literature.csv`（+136）、`candidates.csv`（+79）、`registry/concrete_paradigms.csv`、`registry/paradigm_markers.csv`、`registry/markers.csv` |
| `marker_requests.csv` | 新增 1 条标记物申请（与第七冲刺的 7 条一并待定） |
| `proposals.csv` | 本轮未建的候选及原因 |

书目核实：133 条 first_source 全部对照 OpenAlex/Crossref 核对，129 条确认、4 条更正，记入 `curation/verification/sources_check.csv`，YAML notes 加 `bibliography confirmed|corrected (OpenAlex|Crossref, 2026-12-03)`。

复现（仓库根目录，基于 PR #16 合并后的 main）：

```bash
python3 curation/work/sprint8/paradigms/build.py
python3 curation/work/sprint7/apply_class_markers.py curation/work/sprint8/class_marker_updates.csv
python3 curation/work/sprint8/integrate_paradigms.py
python3 scripts/validate.py && python3 scripts/lint_language.py --strict && python3 scripts/check_siblings.py
```

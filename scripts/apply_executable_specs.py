"""把 curation/work/trial_design/executable_specs.yaml 的可执行规格写入各具体范式文件的 trial_structure。

只写表中给出的字段（phases / typical_trials / conditions），保留已有的 design 与其他内容；出处追加到 notes。
重复运行结果不变。
    python scripts/apply_executable_specs.py
"""
from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SHEET = ROOT / "curation" / "work" / "trial_design" / "executable_specs.yaml"
ORDER = ("design", "phases", "typical_trials", "conditions")


def main() -> int:
    files = {p.stem: p for p in (ROOT / "paradigms").glob("*/*.yaml") if not p.name.startswith("_")}
    n = 0
    for spec in yaml.safe_load(SHEET.read_text(encoding="utf-8"))["specs"]:
        path = files[spec["id"]]
        raw = path.read_bytes().decode("utf-8")
        nl = "\r\n" if "\r\n" in raw else "\n"
        d = yaml.safe_load(raw)
        ts = dict(d.get("trial_structure") or {})
        for k in ("phases", "typical_trials", "conditions"):
            if k in spec:
                ts[k] = spec[k]
        ts = {k: ts[k] for k in ORDER if k in ts} | {k: v for k, v in ts.items() if k not in ORDER}
        tag = f"Executable spec ({', '.join(k for k in ('phases', 'typical_trials', 'conditions') if k in spec)}) from: {spec['source']} [D-092]."
        notes = str(d.get("notes") or "")
        if tag not in notes:
            notes = (notes.rstrip() + " " + tag).strip()
        out: dict = {}
        for k, v in d.items():  # 保持原有键顺序；没有 trial_structure 时放在 protocol 之前
            if k == "protocol" and "trial_structure" not in d:
                out["trial_structure"] = ts
            out[k] = ts if k == "trial_structure" else v
        out["notes"] = notes
        new = yaml.safe_dump(out, allow_unicode=True, sort_keys=False, width=120).replace("\n", nl)
        if new != raw:
            path.write_bytes(new.encode("utf-8"))
            n += 1
    print(f"{n} file(s) updated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Replace one scalar value in a YAML file in place, keeping the rest of the file byte-for-byte.

The scalar is located through PyYAML's node marks. A folded (>-) scalar is rewritten as folded with the same
indentation; any other scalar is written on one line (plain if possible, quoted otherwise).
"""

from __future__ import annotations

import textwrap

import yaml

WIDTH = 124


def _find(node, path):
    for key in path:
        if isinstance(node, yaml.MappingNode):
            for k, v in node.value:
                if k.value == key:
                    node = v
                    break
            else:
                raise KeyError(key)
        elif isinstance(node, yaml.SequenceNode):
            node = node.value[int(key)]
        else:
            raise KeyError(key)
    return node


def _one_line(value: str) -> str:
    out = yaml.safe_dump(value, allow_unicode=True, width=10**6, default_flow_style=False)
    return out[:-5] if out.endswith("\n...\n") else out.rstrip("\n")


def replace_scalar(text: str, path: list, value: str) -> str:
    root = yaml.compose(text)
    node = _find(root, path)
    start, end = node.start_mark.index, node.end_mark.index
    if node.style == ">":
        body_start = text.index("\n", start) + 1
        indent = len(text[body_start:]) - len(text[body_start:].lstrip(" "))
        lines = textwrap.wrap(value, width=WIDTH - indent, break_long_words=False, break_on_hyphens=False)
        new = ">-\n" + "\n".join(" " * indent + ln for ln in lines)
        # a folded node's end mark sits at the start of the next line; keep that newline
        if text[end - 1] == "\n":
            new += "\n"
    else:
        new = _one_line(value)
    out = text[:start] + new + text[end:]
    check = yaml.safe_load(out)
    for key in path:
        check = check[int(key)] if isinstance(check, list) else check[key]
    if check != value:
        raise ValueError(f"round trip failed at {path}: {check!r}")
    return out

"""Append dataset entries to a concrete-paradigm YAML file in place, keeping the rest of the file byte-for-byte."""
import yaml


def add_datasets(text: str, entries: list[dict]) -> str:
    root = yaml.compose(text)
    keys = {k.value: (k, v) for k, v in root.value}
    block = yaml.safe_dump(entries, allow_unicode=True, sort_keys=False, width=120, default_flow_style=False)
    if "datasets" in keys:
        _, seq = keys["datasets"]
        end = seq.end_mark.index
        # the sequence's end mark sits at the start of the next key line
        return text[:end] + block + text[end:]
    # insert a new datasets key before interop / notes / status
    for nxt in ("interop", "notes", "status", "contributors"):
        if nxt in keys:
            k, _ = keys[nxt]
            pos = text.rfind("\n", 0, k.start_mark.index) + 1
            return text[:pos] + "datasets:\n" + block + text[pos:]
    return text.rstrip("\n") + "\ndatasets:\n" + block

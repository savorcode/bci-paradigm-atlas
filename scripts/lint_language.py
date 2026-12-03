# Copyright 2026 思维刻度 SavorCode
# SPDX-License-Identifier: Apache-2.0
"""Check the language of every free-text value in the atlas YAML files (D-081).

Rules (D-081):
  1  Bilingual pairs: a mapping with `en` / `zh` keys (name, description, taxonomy and vocabulary labels,
     family definitions). `en` holds English only (no Han characters, no full-width punctuation). `zh` holds
     Chinese; Latin script inside it is limited to abbreviations, symbols, proper names, citations, IDs and
     English terms of at most three words.
  2  Every other free-text value is English only: notes, protocol fields (classes, cue, stimulus_coding,
     distinguishing), aliases, dataset names, variant names and notes, trial structure, generator notes,
     vocabulary definitions.
  3  Exempt: bibliographic fields (citation, title, journal, authors), which keep the language of the source.
  4  Exception until schema 0.3: `notes` of knowledge/constructs.yaml may hold only the Chinese gloss read by
     the paradigm factory, in the form `中文释义（<来源>）：<一句话>`; that sentence follows the `zh` rule.

Two findings are reported:
  MIX   one value mixes the two languages (an English run of four or more words inside Chinese text, or Han
        characters inside English text that also has English words) -> always an error
  LANG  the value is in a single language but not the one the field requires (e.g. a Chinese
        `distinguishing`) -> warning; an error with --strict

Usage:
  python3 scripts/lint_language.py               summary per field; exit 1 if any MIX
  python3 scripts/lint_language.py --list        also list every finding (file, path, excerpt)
  python3 scripts/lint_language.py --strict      LANG findings are errors as well
  python3 scripts/lint_language.py --csv FILE    write all findings to a CSV file
"""

from __future__ import annotations

import argparse
import csv
import re
import signal
import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DATA_DIRS = ("paradigms", "knowledge", "taxonomy")

HAN = re.compile(r"[㐀-䶿一-鿿豈-﫿]")
FULLWIDTH = re.compile(r"[　-〿！-｠]")
BIBLIO_KEYS = {"citation", "title", "journal", "authors", "container"}
GLOSS = re.compile(r"^中文释义（[^）]+）：(?P<text>.+)$", re.S)

# Spans that may appear inside Chinese text without counting as English prose.
CITATION = re.compile(
    r"[A-Z][A-Za-z'\-]+(?:,? (?:and|&) [A-Z][A-Za-z'\-]+)?(?: et al\.)?,? (?:19|20)\d\d[a-z]?"
)
IDENT = re.compile(
    r"\b(?:[A-Z]{2,4}-[A-Z0-9]+(?:-\d{3})?|(?:MK|CN|BR)\.[A-Za-z0-9_]+|R\d{3,4}|D-\d{3}|S-\d{3})\b"
)
WORD = re.compile(r"[A-Za-z][A-Za-z'\-/]*")
CONNECTORS = {"of", "and", "the", "de", "van", "von", "for", "in", "on", "to", "a", "an"}


def english_run(text: str) -> int:
    """Length of the longest run of English words, ignoring citations, identifiers and abbreviations.

    A run is broken by any character that is not a letter, a space, a hyphen, an apostrophe or a slash, so that
    an English term in parentheses next to Chinese counts on its own. Proper-name sequences (capitalised words
    joined by short connectors, e.g. "Stockings of Cambridge") count as one word.
    """
    text = IDENT.sub(" # ", CITATION.sub(" # ", text))
    best = 0
    for chunk in re.split(r"[^A-Za-z'\-/ ]+", text):
        words = WORD.findall(chunk)
        run, i = 0, 0
        while i < len(words):
            w = words[i]
            if re.search(r"[A-Z].*[A-Z]", w) or (w.isupper() and len(w) > 1):
                run = 0  # abbreviation (EEG, SSVEP, Go/NoGo) breaks a prose run
                i += 1
                continue
            if w[0].isupper():
                j = i + 1  # swallow a proper-name sequence
                while j + 1 < len(words) and words[j] in CONNECTORS and words[j + 1][0].isupper():
                    j += 2
                while j < len(words) and words[j][0].isupper() and not words[j].isupper():
                    j += 1
                run += 1
                i = j
            else:
                run += 1
                i += 1
            best = max(best, run)
    return best


def english_words(text: str) -> int:
    return len([w for w in WORD.findall(text) if len(w) > 1 and not re.search(r"[A-Z].*[A-Z]", w)])


def check_zh(text: str) -> str | None:
    if english_run(text) >= 4:
        return "MIX"
    if not HAN.search(text) and english_words(text) >= 2:
        return "LANG"
    return None


def check_en(text: str) -> str | None:
    if HAN.search(text) or FULLWIDTH.search(text):
        return "MIX" if english_run(HAN.sub(" ", text)) >= 4 else "LANG"
    return None


def walk(node, path: tuple[str, ...] = ()):
    if isinstance(node, dict):
        for k, v in node.items():
            yield from walk(v, path + (str(k),))
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from walk(v, path + (str(i),))
    elif isinstance(node, str):
        yield path, node


def field_name(path: tuple[str, ...]) -> str:
    """Generic field name: list indexes and the leading `terms.<n>` are dropped (description.zh, protocol.cue)."""
    parts = [p for p in path if not p.isdigit()]
    if parts and parts[0] == "terms":
        parts = parts[1:]
    return ".".join(parts) or "(value)"


def data_files() -> list[Path]:
    files: list[Path] = []
    for d in DATA_DIRS:
        files += sorted(p for p in (ROOT / d).rglob("*.yaml") if p.name != "_template.yaml")
    return files


def lint_file(path: Path):
    rel = path.relative_to(ROOT).as_posix()
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    constructs = rel == "knowledge/constructs.yaml"
    for p, value in walk(data):
        if not value.strip():
            continue
        leaf = p[-1]
        if leaf in BIBLIO_KEYS or leaf in {"id", "schema_version", "prefix", "doi", "pmid", "url"}:
            continue
        if leaf == "zh":
            kind = check_zh(value)
        elif constructs and leaf == "notes" and (m := GLOSS.match(value.strip())):
            kind = check_zh(m.group("text"))
        else:
            kind = check_en(value)
        if kind:
            yield rel, ".".join(p), field_name(p), kind, value


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--list", action="store_true", help="list every finding")
    ap.add_argument("--strict", action="store_true", help="treat LANG findings as errors")
    ap.add_argument("--csv", type=Path, help="write all findings to this CSV file")
    args = ap.parse_args()
    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # allow piping into head

    files = data_files()
    findings = [f for path in files for f in lint_file(path)]
    by_field = Counter((f[2], f[3]) for f in findings)
    n_mix = sum(1 for f in findings if f[3] == "MIX")
    n_lang = sum(1 for f in findings if f[3] == "LANG")

    if findings:
        print("| field | MIX | LANG |\n|---|---|---|")
        for name in sorted({k for k, _ in by_field}):
            print(f"| {name} | {by_field[(name, 'MIX')]} | {by_field[(name, 'LANG')]} |")
        print()
    if args.list:
        for rel, p, _, kind, value in findings:
            excerpt = " ".join(value.split())
            print(f"{kind:4s}  {rel}  {p}  {excerpt[:140]}")
        print()
    if args.csv:
        with args.csv.open("w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["file", "path", "field", "finding", "value"])
            w.writerows(findings)

    print(f"{len(files)} files checked; MIX {n_mix}, LANG {n_lang}"
          + (" (LANG counted as errors: --strict)" if args.strict else " (LANG reported as warnings)") + ".")
    return 1 if n_mix or (args.strict and n_lang) else 0


if __name__ == "__main__":
    sys.exit(main())

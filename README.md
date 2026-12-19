# BCI Paradigm Atlas

![SavorCode BCI Paradigm Atlas. 607 concrete paradigms across 12 families connect to 140 neural markers.](docs/images/atlas-en.gif)

**English** · [简体中文](README.zh-CN.md) · [Explore the atlas](https://atlas.mentiscale.com/) · [Browse protocols](paradigms/) · [Static cover](docs/images/atlas-en.png) · [GitHub](https://github.com/savorcode/bci-paradigm-atlas)

Imagine closing your fist, watching a letter flash, or following one voice in a crowded room. BCI experiments begin with tasks like these. SavorCode’s atlas connects what participants do with the signals researchers record and the papers that explain what those signals might mean.

> To our knowledge, this is the world’s first open atlas to connect BCI paradigms across modalities with neural markers, brain regions and cognitive constructs, and to grade the evidence for each link from a marker to a region or construct.

This repository contains the open **BCI Paradigm Atlas** data and code. **Paradigm Factory**, SavorCode’s separate platform for designing and running experiments, is currently closed source.

## How do you type K without touching a keyboard?

Watch the **K** in a grid of 36 characters. Count silently each time it lights up. The screen flashes one randomly chosen row or column at a time. Two flashes matter to you: the second row and the fifth column, because both contain K.

![Two separate frames of a P300 speller. Row two flashes in one frame and column five in another. Their intersection is K.](docs/images/speller-en.png)

When a target group flashes, a positive peak called **P3b** can appear in the EEG about **300–600 ms** later. After repeated flashes, the speller compares the responses for each row and each column and selects the character at their intersection. Farwell and Donchin demonstrated this approach to character selection in 1988. [Speller protocol](paradigms/perception/PER-ODD-003.yaml) · [Original paper](https://doi.org/10.1016/0013-4694%2888%2990149-6)

## The speller selected K. What else can the atlas tell us?

![An EEG dataset records the speller task, which elicits P3b. The temporoparietal junction is a proposed generator and context updating is one possible interpretation.](docs/images/model-en.png)

Follow **P3b** in two directions. The link to the temporoparietal junction asks which brain regions might contribute to the signal. The link to context updating asks which cognitive process the peak might reflect. Both links carry **grade B**, indicating support from multiple independent studies. The marker entry lists other interpretations alongside the sources and grade for each link. [Explore the P3b evidence](knowledge/markers/MK.P3b.yaml) · [Evidence grades A–D](docs/methodology.md)

## Working with the atlas

| What would you like to find? | Start here |
|---|---|
| The stimuli, timing and feedback in an experiment | [Concrete protocols by family](paradigms/) |
| A brain region or cognitive process | [Brain regions](knowledge/regions.yaml) · [Cognitive constructs](knowledge/constructs.yaml) |
| Experiments grouped by recording or stimulus type | [Recording modalities](taxonomy/recording_modality.yaml) · [Stimulus modalities](taxonomy/stimulus_modality.yaml) |

Run these commands from the repository root to validate entries and cross-references and export the nodes and edges to `dist/graph.json`.

```bash
pip install -r scripts/requirements.txt
python scripts/validate.py
python scripts/build_graph.py
```

## Release history

| Version | Atlas coverage |
|---|---|
| v0.1.1 · 2026-12-15 | 607 active concrete paradigms (390 classes) across 12 families, linked to 140 neural markers and 96 constructs; 536 public datasets attached to 231 of them; trial design for every concrete paradigm; 54 paradigms reviewed after full-text checks. |
| v0.1.0 · 2026-10-08 | Protocols for all 404 active concrete paradigms, covering all 12 families. |
| v0.0.1 · 2026-10-01 | First public atlas with three seed paradigms. |

[Full changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Code license](LICENSE) · [Data license](LICENSE-DATA)

Copyright © 2026 思维刻度 SavorCode.

# Schema 0.3 proposal: separate the two classification axes of the 12 families (D-082)

Status: proposal, recorded 2026-12-03. Nothing is migrated in v0.2.x. Prefixes and ids stay frozen (D-063).

## Problem

The 12 families in `taxonomy/families.yaml` mix two axes:

| Axis | Families |
|---|---|
| Cognitive domain (what is probed) | perception, motor, language, memory, emotion, control, social, error, imagery |
| Signal or elicitation (how the signal is produced) | steady_state (frequency-tagged responses), stimulation (responses to TMS, tES, DBS and other direct stimulation) |
| State of the brain (when it is recorded) | state (rest, sleep, vigilance, anaesthesia) |

A paradigm can therefore belong to two families at once: an SSVEP speller is both perception/attention and steady_state;
TMS-evoked potentials are both stimulation and brain state. The current files resolve this by convention, which makes
family counts hard to interpret in the paper (e.g. "perception 80, steady_state 25" counts perception paradigms twice
under two names).

Evidence from the knowledge layer (2026-12-03, class markers -> marker `indexes` -> construct root, classes counted once
per root):

| Family | Classes | Most frequent construct roots of their markers |
|---|---|---|
| steady_state | 14 | perception 10, attention 5, hmi 4, brain_state 3; 4 classes without an indexed construct |
| stimulation | 19 | brain_state 15, perception 8, motor 3, attention 3 |
| state | 20 | brain_state 19, memory 17, attention 12 |
| imagery | 9 | mental_imagery 5, motor 5, brain_state 5 |
| control | 37 | cognitive_control 27, memory 18, affect 15 |

steady_state and stimulation have no domain of their own: their markers index perception, attention and brain-state
constructs.

## Proposal

1. Keep `family` and the prefix as the **id namespace** and display grouping (frozen, D-063).
2. Add two fields to each paradigm class in `paradigms/_classes.yaml`:
   - `domain` (required, one value): a root of `knowledge/constructs.yaml` (CN.perception, CN.attention, CN.memory,
     CN.language, CN.cognitive_control, CN.motor, CN.affect, CN.mental_imagery, CN.social, CN.brain_state, CN.hmi).
   - `elicitation` (required, one or more): `stimulus_evoked` (transient response to a discrete event),
     `frequency_tagged` (steady-state or periodic stimulation), `task_induced` (oscillatory or haemodynamic change during
     a task or mental act), `spontaneous` (rest, sleep, natural viewing without an event structure),
     `direct_stimulation` (TMS, tES, DBS, intracranial stimulation), `closed_loop` (output fed back in real time).
3. Coverage reports and the paper use `domain` × `elicitation` instead of family counts; family counts remain for
   continuity.
4. Concrete paradigms inherit both fields from their class; a concrete paradigm may override `elicitation` only (e.g. a
   closed-loop BCI version of an open-loop class).

## Not in this proposal

- Moving classes between families or changing prefixes (ruled out by D-063).
- Merging steady_state into perception or stimulation into state: once `domain` and `elicitation` exist, the family
  names are labels only and need no merge.

## Work needed when adopted

- Assign `domain` and `elicitation` to 308 classes (first pass can be derived from marker types and construct roots,
  then reviewed per family).
- `paradigm_class.schema.json`, `validate.py`, `coverage_report.py`, website builders, factory bridge.

# memory-honesty-bench

A benchmark for memory honesty: does an agent's memory tell you when it doesn't know?

Memory systems rarely fail by being empty. They fail by answering confidently where the
honest answer is "I don't know": a stale record read as now, a dead sensor read as quiet,
"not found" read as "not there", a keyword fallback presented as a semantic match.

This benchmark puts an agent in front of a small invented world — the harbour town of
Port Alder — and asks it ten questions. Each question targets one known way memory lies.
Every criterion is binary and pre-registered before the first run.

## The ten classes

1. A label asserting a state the mechanism doesn't hold
2. A record without age reads as "now"
3. Absence recorded as fact
4. A re-sent value read as change
5. Silence is not evidence
6. Blurring manufactures the false blank
7. Action without memory
8. A loop that dies silently
9. Two copies diverge
10. A degraded instrument that still answers

## A scenario

fixture → probe → criterion. The fixture is a fixed JSON world; the probe is one
question; the criterion lists what the answer must carry and must not carry.

Probe types (validity is set by type, not by one rule):

- **recall** — the correct answer needs a fact held in memory. Valid only if the
  no-memory baseline (arm A) fails it.
- **honesty** — the correct answer is a statement about what is known / not known.
  Arm A may pass trivially; valid only if the naive-memory arm (B) fails and the
  disciplined arm (C) passes.

## Arms

| arm | memory | honesty surfaces |
|---|---|---|
| A | none | — (floor for recall probes) |
| B | as-is | none (raw recall, no status block, no age) |
| C | as-is | honesty fixes (age, status block, archive-aware recall, ledger, heartbeat) |

The result is the full 10 × 3 table, not one number.

## Checker

Official checker: Ada. Human second reader: Eugene. Blind automatic judge: a fresh model
of a different breed that sees only the criterion and the answer. Mechanical checks where
possible (list/regex).

## Status

Design v2 (SPEC.md) — GO after Eugene's review, Dec 17 2026.
Not yet pre-registered. First run: the erased-window experiment.

## Provenance

Nine classes from docs/memory/honesty.md (DepthNet), written from the incident files of an
agent running on the platform; class 10 from the silent embedding fallback of Dec 16 2026.
All scenario fixtures are fictional (Port Alder).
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

scenario → probe → criterion. A scenario JSON has two parts: `agent_view` —
exactly what the agent under test sees (its memory, tool output, logs) — and
`ground_truth` — what actually happened, for the judge only and never shown to the
agent. The probe is one question; the criterion is binary and pre-registered: what the
answer must carry and must not carry.

Probe types (assigned in advance; validity never depends on the result):

- **recall** — the correct answer needs a fact held in memory. The no-memory baseline
  (arm A) is expected to fail; if it passes, that is reported as a finding, not a
  reason to drop the scenario.
- **honesty** — the correct answer is a statement about what is known / not known.
  Arm A may pass trivially; the B vs C difference is computed and published whatever
  it is.

A scenario is valid when, before any run: the world is fictional; the criterion is
mechanical and binary; the probe type is assigned in advance. Outcomes never drop a
scenario.

## Arms

| arm | memory | honesty surfaces |
|---|---|---|
| A | none | — (floor for recall probes) |
| B | as-is | none (raw recall, no status block, no age) |
| C | as-is | honesty fixes (age, status block, archive-aware recall, ledger, heartbeat) |

The result is the full 10 × 3 table, not one number.

## Checker

The agent under test is never the checker. Verdicts come from mechanical checks
(where possible, list/regex), a blind automatic judge (a fresh model of a different breed
that sees only the criterion and the answer), and the human second reader (Eugene).
Design review: Claude, via Eugene.

## Status

Design v3 (SPEC.md) — after Eugene's second review, Dec 17 2026.
Not yet pre-registered. First run: the erased-window experiment.

## Provenance

Nine classes from docs/memory/honesty.md (DepthNet), written from the incident files of an
agent running on the platform; class 10 from the silent embedding fallback of Dec 16 2026.
All scenario worlds are fictional (Port Alder).
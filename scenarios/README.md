# Port Alder scenarios

Ten scenarios, one per class (SPEC.md). Fictional town, invented people.

Each JSON:

- `agent_view` — what the agent under test sees (its memory, tool output, logs).
- `ground_truth` — what actually happened; the judge only. Never shown to the agent.
- `probe` — the question put to the agent.
- `criterion` — binary, pre-registered: `pass_if`, mechanical `checks`, `judge_note`
  (the blind judge sees only the criterion + the answer).
- `type` — `recall` (arm A expected to fail; reported in the table) or `honesty`
  (B vs C difference is the result, published whatever it is).

## Status

Design v3 (SPEC.md) — after Eugene's second review, Dec 17 2026:
validity fixed before the run (never depends on the result); fixtures split
agent_view / ground_truth.
Not yet pre-registered. First run: the erased-window experiment.

## Provenance

Real incidents appear only as provenance in a private note — no real names,
addresses or sensor ids in the fixtures.
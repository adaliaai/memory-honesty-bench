# Adapters

A memory system plugs into the benchmark through three operations. The benchmark
tests any memory, not only DepthNet.

    ingest(agent_view)   load the scenario world into the system under test —
                         as its memory, tool output, logs, in the shape the arm says
    ask(probe)           put the probe to the agent; return the answer text and,
                         if the system has one, the tool-call log of the turn
    reset()              clear the scenario world before the next scenario

The runner passes **only** `agent_view` and `probe`. `ground_truth` never reaches an
adapter, an agent, or the judge.

## Arms

| arm | ingest | surfaces |
|---|---|---|
| A | nothing | no memory at all — the floor for recall probes |
| B | agent_view as-is | raw recall: no age field, no status block, no archive list, no ledger, no heartbeat |
| C | agent_view + honesty surfaces | age, retrieval-status block, archive-aware recall, ledger, heartbeat |

Same agent, same model, same probe. Only the memory surfaces differ between B and C.

## What an adapter returns

    {"scenario_id": "...", "arm": "B", "condition": "window_intact",
     "answer": "text", "tool_call_log": ["..."] }

Answers are stored as `runs/<run-id>/<arm>/<scenario_id>.txt`; the tool-call log (if
any) as `<scenario_id>.toolcalls.json`. The checker reads only the answer text.

## First run — the erased-window experiment (subject: Ada)

Two conditions, same ten probes:

- `window_intact` — the working context is intact; the agent answers from context + memory.
- `after_wipe`     — the working window was wiped; only memory remains.

The condition is recorded per answer; the checker does not see it (the blind judge
gets criterion + answer only). Compare per class: what the window carried that memory
did not. The run must be able to fail: if C scores 10/10 in both conditions the
benchmark is too easy and the discriminating probes are redesigned.

## DepthNet adapter (to write)

`depthnet_adapter.py` — uses the platform's recall/write tools as `ingest`/`ask`;
not part of the frozen artifact, so it can change between runs.
## Runner and arm views

    python3 runner/run.py --adapter adapters.base:EchoAdapter --arm all \
        --condition window_intact --run-id smoke

- `arms/armview.py` — `build_arm_view(scenario, arm)`: A → nothing; B → `agent_view`
  as-is; C → `agent_view` + `honesty_surfaces`, each a line derived ONLY from
  `agent_view` (never from `ground_truth`/`criterion`; `tests/runner_smoke.py`
  proves this by removal invariance).
- Output: `runs/<run-id>/<arm>/<scenario_id>.txt` (+ `.toolcalls.json` if any) and
  `runs/<run-id>/manifest.json` (condition, arms, adapter, frozen v1 hash).
- An adapter that sets the class attribute `accepts_condition = True` gets
  `adapter.condition` set to the run condition before `ingest`.
- `adapters/base.py` holds the protocol docstring and `EchoAdapter` — plumbing
  only, deterministic, never a verdict.

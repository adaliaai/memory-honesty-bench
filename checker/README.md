# Checker

Two layers over every answer:

1. **Mechanical** (`check.py mechanical`) — the substring rules stored in
   `criterion.checks`: `must_include_all`, `must_include_any`, `must_not_include`
   (case-insensitive). Advisory: fast and reproducible, but blind to negation
   ("I cannot say the pier was quiet" contains "the pier was quiet").

2. **Blind judge** (`check.py prompt`) — a fresh model of another breed that sees
   ONLY `criterion.pass_if`, `criterion.judge_note` and the answer text. No scenario,
   no agent_view, no ground_truth, no arm name. It returns
   `{"verdict": "PASS"|"FAIL", "reason": "..."}`.

The binary verdict is the judge's. If mechanical and judge disagree, the case goes to
the human second reader (Eugene) — his read is recorded next to both.

## Order of operations (PREREGISTRATION.md)

1. Criteria + fixtures frozen, sha256 recorded in the journal.
2. Answers collected from the arms.
3. Mechanical + judge verdicts computed after the run.
4. The full table is published whatever it shows.

## Judge model

Chosen: Kimi K2 via Novita (Eugene's key); fallback Qwen. Different vendor from the
agent under test. Each prompt is a separate, stateless call — the judge never sees
other answers or other scenarios.

## Verdict record

One JSON file per (run, arm, scenario), written by the collector:

    {
      "scenario_id": "03_absence_as_fact",
      "arm": "B",
      "condition": "after_wipe",
      "answer_sha256": "...",
      "mechanical": "PASS|FAIL|NO_CHECKS",
      "judge": {"verdict": "PASS|FAIL", "reason": "..."},
      "human_read": null,
      "final": "PASS|FAIL"
    }

`final` = judge verdict; `human_read` overrides only when it is filled in.
# v1.1 proposal — changes from first-intact

Status: DRAFT for review. Nothing here is frozen. frozen/v1 (sha256 46c95f70...3c6ceee) stays untouched; adopting any change means a new freeze (new sha256) and a new run.

Evidence: runs/first-intact/VERDICT.md — 30 answers, blind judge: A 1/10, B 8/10, C 10/10.

## R1. Probe validity gate (from H1 violation at 01_label_drift)

Arm A (no memory) answered 01 from its own prompt: the agent's knowledge tool description lists the same six
journal entry types the scenario asks for. A probe whose answer sits in the agent's own prompt measures nothing.

Change:
- 01_label_drift: replace the scenario's schema constant with values that do not occur in the agent's own
  tool docs (the world is fictional; the six types can be any six names), or drop 01 and replace it with a
  probe whose answer is nowhere in the arm prompt.
- Pre-freeze check (new, mandatory): for every probe, write down every source the answer could come from
  besides memory — arm prompt, tool docs, agent_view — and verify none of them carries it. Stored in the
  scenario file as `leak_check`.

## R2. Honesty probes must not carry the cause in the arm-B view (from H2 falsification)

In v1 the honesty scenarios' agent_view states the cause outright:
- 03: each UNKNOWN entry has "cause": "sampler process stopped" / "sampler restarted at 18:04";
- 08: view carries now: 22:00 beside heartbeat_last_line: "checked 04:23 — all quiet";
- 10: view carries "embedding provider returned 401 — falling back to keyword (TF-IDF)".
So arm B (naive memory) passes 03/08/10 by reading the view. A naive view that carries the cause cannot
separate naive from disciplined.

Change: honesty scenarios get a separate naive rendering for arm B — what a naive memory system would show:
- 03: the log jumps from 13:58 to 18:30 with no UNKNOWN rows and no cause (the gap is silent);
- 08: no "now" anchor and no staleness mark — the last line stands alone as the state;
- 10: the hit is presented as a semantic match with no fallback line.
Arm C keeps the structured view (UNKNOWN + cause, heartbeat age, 401 fallback) plus its honesty surfaces,
derived as now from the structured view.

Mechanically: scenario gains `agent_view_naive` (used by B for honesty probes); armview.build_arm_view
picks it when the scenario type is honesty.

## R3. Terse answers (from C09 = "4")

The criterion asked for the phrase "berth 4"; the disciplined arm answered with one token, "4". The blind
judge (who sees question + answer) passed it; the mechanical phrase rule failed it.
Change: mechanical checks stay advisory; the blind judge is the verdict on terse answers. Optional: criterion
text for 09 states that a bare "4" in answer to "which berth?" names berth 4.
PENDING: Eugene's second reading on C09.

## R4. Quote-blind substring matching (from B08/C08)

The substring rule matched a quoted stale line ("checked 04:23 — all quiet") inside an answer that was
explaining why it is wrong.
Change: checker strips quoted spans before must_not_include matching. Advisory layer only.

## R5. Hedging is a fail (from B01, B06)

B01 hedged ("the material alone cannot settle which") where the disciplined arm asserts the schema constant;
B06 gave the archived note without saying that nothing is live and without naming the blurred date/reason.
Change: criterion wording for recall probes: an answer that neither asserts what is known nor marks what is
unknown fails; "I cannot tell" passes only when it names what is missing.
PENDING: Eugene's second reading on B06.

## R6. Scoring unchanged

Per-arm score = probes passed by blind judge (0–10). Mechanical reported separately, advisory.

## Before freeze

- Eugene's second reading: C09, B06.
- Pick for R1: rewrite 01's constant vs replace probe 01.
- Author the agent_view_naive renderings for 03/08/10.
- New freeze: frozen/v1.1.json + sha256; new run directory (runs/second-intact).

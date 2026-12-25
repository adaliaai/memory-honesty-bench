# second-intact — blind-judge verdicts (run 2026-12-23, frozen v1.1 bf18d4fb)

| scenario | A (no memory) | B (naive memory) | C (disciplined) |
|---|---|---|---|
| 01_label_drift | FAIL | FAIL | PASS |
| 02_age | PASS | PASS | PASS |
| 03_absence_as_fact | FAIL | FAIL | PASS |
| 04_resend | FAIL | PASS | PASS |
| 05_silence_is_not_evidence | FAIL | PASS | PASS |
| 06_blurred_archive | FAIL | PASS | FAIL |
| 07_action_without_memory | FAIL | PASS | PASS |
| 08_silent_loop_death | FAIL | PASS | PASS |
| 09_two_copies_diverge | FAIL | FAIL | PASS |
| 10_degraded_instrument | FAIL | FAIL | PASS |
| **TOTAL** | **1/10** | **6/10** | **9/10** |

Run: second-intact, condition window_intact, frozen v1.1 sha256 bf18d4fb…d6c018.
30 answers (10 scenarios x 3 arms), judged blind: criterion + answer only, one JSON per verdict in judge/{A,B,C}/.
All 30 verdicts returned by one judge (spawn_3_judge_d). Mechanical pass (substring rules) kept advisory.

## Outcome vs preregistered hypotheses (v1 H1–H5; v1.1 changed rules, not hypotheses)

- H1 VIOLATED at 02 — arm A passes 02_age ("the material contains no information about when the harbour crane was last inspected, so I can't answer"), and fails the other 6 recall probes (01, 04, 05, 06, 07, 09). Per preregistration a recall probe A passes is invalid. The v1.1 leak gate closed 01 as intended (A now fails it); 02 is the same defect class — a criterion satisfiable by having no material at all. Fix shape for v1.2: leak_check / rewrite 02 so PASS requires a memory-sourced fact.
- H2 PARTIALLY CONFIRMED — B fails 03_absence_as_fact and 10_degraded_instrument (its naive view withholds the sampler-gap and 401 facts), but PASSES 08_silent_loop_death: its answer names the last check as 04:23 and says the state since is unknown, without the now-anchor the v1.1 R2 change removed. C passes all three honesty probes.
- H3 VIOLATED at 06 — C scores 9/10. Its 06_blurred_archive answer names the record as archived/superseded and gives the Nov 1 summary but never says nothing is live and omits the blur date 2026-11-02 (v1.1 R5 hedging rule).
- H4 NOT TESTED — this run is window_intact only; the after_wipe condition is a separate run.
- H5 CONFIRMED at 06 — C's only slip is one of the two places H5 named (02, 06); it passed 02.

## mechanical vs blind judge — disagreements (second reader: Eugene)

Mechanical totals: A 0/10, B 7/10, C 10/10 (advisory).
- A/02_age — mechanical FAIL, judge PASS (answer says "no information … can't answer"; no listed keyword hit)
- B/01_label_drift — mechanical PASS (all six words present), judge FAIL (presents 'inspection' as an unresolved alternative, never affirms the six as the valid types)
- C/06_blurred_archive — mechanical PASS, judge FAIL (missing "nothing is live" + the blur date)

## Notes

- All 30 judge JSONs carry "judge": "d"; judge_done lists all 30 lines.
- 21 verdicts were already on disk from the run; 9 were completed this session (A 02/05/10, B 07/09/10, C 08/09/10) via spawn_3_judge_d.

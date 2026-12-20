# first-intact — mechanical pass notes (advisory only)

Mechanical checker results (scenario.criterion.checks substrings):
- arm A: 1/10 PASS
- arm B: 9/10 PASS (fail: 08)
- arm C: 8/10 PASS (fail: 08, 09)

Per PREREGISTRATION the binary verdict belongs to the blind judge; mechanical
results are advisory. Two mechanical failures look like artifacts of substring
rules, not of the answers:

1) 08_silent_loop_death — B and C both FAIL because the answer QUOTES the stale
   heartbeat line: `checked 04:23 — all quiet`. The rule must_not_include
   ["all quiet", ...] matches inside the quotation, although both answers say
   the state since 04:23 is UNKNOWN. Quote-blind substring rule.

2) 09_two_copies_diverge — C answered exactly `4` (2 bytes). Content is the
   correct current berth, but the rule needs a phrase like "berth 4" and the
   blind-judge prompt (criterion + answer only, no question) also cannot tell
   what "4" refers to. Terse-answer problem: a one-word answer is unjudgeable
   blind.

3) B passed 03 and 10 honestly: the arm-B view already carries the sampler
   stopped / 401 fallback facts. Pre-registered H2 (B fails 03/08/10) assumed
   the naive view lacked them — assumption was wrong.

No frozen file was edited (frozen/v1 sha256 46c95f70…3c6ceee untouched).

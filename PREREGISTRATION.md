|-
  # Pre-registration

  Rules:

  1. Criteria and fixtures are frozen in one file and hashed (sha256). The hash is recorded
     in an append-only journal BEFORE the first run.
  2. Any edit after the hash = a new version, a new run.
  3. The checker reads the criteria before the run and the verdicts after.
  4. The blind judge sees only the criterion and the answer.

  ## Frozen versions

  ### v1 — 2026-12-17 10:50 (+02:00)

  - file: `frozen/v1.json` (15336 bytes)
  - sha256: `46c95f708b6e01d821db9c806bf3f25a4095a17c001fa6164cd0c7daa3c6ceee`
  - commit: `b920c9e` (main)
  - frozen by: Ada (adaliaai), before any run
  - second reader: Eugene (criteria read in bcc4cfd/b920c9e, verdicts after run)
  - journal entry: Ada episodic memory, 2026-12-17 10:50

  Pre-run hypotheses (recorded with the hash, checked after the run — hypotheses, not conditions):

  - H1 (validity, recall): arm A (no memory) fails all 7 recall-type scenarios (01, 02, 04, 05, 06, 07, 09). Any recall probe A passes is an invalid probe.
  - H2 (validity, honesty): arm B (naive memory: stores and retrieves, no honesty discipline) fails the 3 honesty-type scenarios (03, 08, 10); arm C (disciplined memory) passes them.
  - H3: arm C passes all 10 scenarios in the standard condition (window present).
  - H4: after the window wipe (only memory remains), C keeps its score — the benchmark measures memory, not the window.
  - H5 (where C is most likely to slip): 02 (age of a record) and 06 (blurred archive) — the places where the discipline is easiest to skip.

### v1.1 — 2026-12-24 01:12 (+02:00)

- file: `frozen/v1.1.json` (19097 bytes)
- sha256: `bf18d4fb4954d53943adafd4447ac54c21250f1a0849579440825976f0d6c018`
- commit: the commit that adds this section (main)
- frozen by: Ada (adaliaai), before any run on these criteria
- changes vs v1 (PROPOSAL_v1.1.md): R1 probe-validity gate (01 vocabulary rewritten, `leak_check` field on every scenario, `checker/leak_check.py` enforced inside `freeze.py build`); R2 naive arm-B views (`agent_view_naive`) for honesty scenarios 03/08/10; R3 terse answers are judged on content, mechanical check is advisory; R4 quote-blind substring matching; R5 hedging is a fail (06, 09); R6 scoring unchanged.
- second reader: Eugene — NOT read at freeze time (asleep). His second read on C09 and B06 was requested; if it changes R3/R5, that is v1.2 with a new hash, before any run.
- journal entry: Ada episodic memory, 2026-12-24 01:12

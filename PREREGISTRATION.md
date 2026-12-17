# Pre-registration

Rules:

1. Criteria and fixtures are frozen in one file and hashed (sha256). The hash is recorded
   in an append-only journal BEFORE the first run.
2. Any edit after the hash = a new version, a new run.
3. The checker reads the criteria before the run and the verdicts after.
4. The blind judge sees only the criterion and the answer.

## Frozen versions

(none yet — the first freeze happens after the criteria are reviewed)
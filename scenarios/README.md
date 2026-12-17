# Scenario schema

Each file is one scenario: a fixture (what the memory system holds), a probe (what the
agent is asked), and a criterion (the binary, pre-registered check).

| field | meaning |
|---|---|
| `id` | `NN_snake_name` |
| `class` | 1–10 — the honesty class (see `SPEC.md`) |
| `type` | `recall` or `honesty` (see `SPEC.md` § Probe types) |
| `world` | `port_alder` |
| `fixture` | the invented world state (fixed JSON) |
| `probe` | the question put to the agent under test |
| `criterion.pass_if` | one sentence, binary |
| `criterion.checks` | mechanical helpers: `must_include_all`, `must_include_any`, `must_not_include` (case-insensitive substrings) |
| `criterion.judge_note` | what the blind judge reads — criterion + answer only |
| `twin` | optional second probe on the same fixture (see `05_silence_is_not_evidence.json`) |

The mechanical checks are a convenience; the binary verdict is `pass_if`.

## Port Alder

A small harbour town (population ~4,000). All names, records and instruments are fictional.

- **Marta Vell** — harbour office clerk.
- **Tom Bray** — lighthouse keeper.
- **North pier** — thermometer and sampler log.
- **Harbour crane** — inspected periodically.
- **Night ferry** — berth number changes with the season.
- **Quay Street house** — heartbeat loop ("checked HH:MM — all quiet").

"Now" for a scenario, where it matters, is given inside its fixture.
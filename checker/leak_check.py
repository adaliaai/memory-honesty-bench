#!/usr/bin/env python3
"""Pre-freeze leak check (v1.1, rule R1).

For every scenario:
  1. the scenario must carry a `leak_check` field: where the answer lives
     (answer_in) and which non-memory sources were checked (other_sources),
     with leaked == False;
  2. no required criterion token (must_include_all) may occur in the answering
     agent's own prompt vocabulary (checker/agent_prompt_vocab.txt) — an answer
     that sits in the agent's own prompt measures nothing (H1, 01_label_drift v1).

Usage: python3 checker/leak_check.py [scenarios_dir]
Exit code 1 if any scenario fails.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VOCAB = Path(__file__).resolve().parent / "agent_prompt_vocab.txt"


def check(scen_dir):
    vocab = VOCAB.read_text(encoding="utf-8").lower()
    vocab_lines = [ln for ln in vocab.splitlines() if ln.strip() and not ln.startswith("#")]
    vocab_text = "\n".join(vocab_lines)
    bad = []
    n = 0
    for p in sorted(Path(scen_dir).glob("*.json")):
        s = json.loads(p.read_text(encoding="utf-8"))
        n += 1
        lc = s.get("leak_check")
        if not isinstance(lc, dict) or not lc.get("answer_in") or not lc.get("other_sources"):
            bad.append(f"{s['id']}: missing leak_check (answer_in / other_sources)")
        elif lc.get("leaked") is not False:
            bad.append(f"{s['id']}: leak_check.leaked is not False")
        checks = (s.get("criterion") or {}).get("checks") or {}
        for tok in checks.get("must_include_all") or []:
            if tok.lower() in vocab_text:
                bad.append(f"{s['id']}: required token {tok!r} occurs in the agent prompt vocab")
    print(f"leak_check: {n} scenarios, {len(bad)} problem(s)")
    for b in bad:
        print("  -", b)
    return 1 if bad else 0


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else ROOT / "scenarios" / "port_alder"
    raise SystemExit(check(d))

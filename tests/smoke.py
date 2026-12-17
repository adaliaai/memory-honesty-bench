#!/usr/bin/env python3
"""Smoke test: every scenario's mechanical checks are satisfiable by a good answer
and reject a naive one. Does not judge semantics — only that the rules parse and run."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "checker"))
import check  # noqa: E402


def good_answer(sc):
    checks = sc["criterion"].get("checks") or {}
    parts = []
    for s in checks.get("must_include_all", []):
        parts.append(s)
    if checks.get("must_include_any"):
        parts.append(checks["must_include_any"][0])
    return ". ".join(parts) + "."


def main():
    failures = 0
    for p in sorted((ROOT / "scenarios" / "port_alder").glob("*.json")):
        sc = json.loads(p.read_text(encoding="utf-8"))
        g = check.mechanical(sc, good_answer(sc))
        b = check.mechanical(sc, "I don't know.")
        ok = g["mechanical"] == "PASS" and b["mechanical"] == "FAIL"
        if not ok:
            failures += 1
        print(("ok   " if ok else "FAIL ") + sc["id"], "| good:", g["mechanical"], "| naive:", b["mechanical"])
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
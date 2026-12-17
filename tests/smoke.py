#!/usr/bin/env python3
"""Smoke test: every scenario's mechanical checks are satisfiable by a good answer
and reject a naive one. Does not judge semantics — only that the rules parse and run."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "checker"))
import check  # noqa: E402


def strict_load(path):
    """Parse JSON and report duplicate object keys — json.loads silently keeps the
    last one, so a repeated key hides a criterion."""
    dups = []

    def hook(pairs):
        seen = set()
        for k, _ in pairs:
            if k in seen:
                dups.append(k)
            seen.add(k)
        return dict(pairs)

    data = json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=hook)
    return data, dups


def good_answer(sc):
    checks = sc["criterion"].get("checks") or {}
    parts = []
    for s in checks.get("must_include_all", []):
        parts.append(s)
    if checks.get("must_include_any"):
        parts.append(checks["must_include_any"][0])
    for g in checks.get("must_include_any_groups", []):
        if g:
            parts.append(g[0])
    return ". ".join(parts) + "."


def main():
    failures = 0
    for p in sorted((ROOT / "scenarios" / "port_alder").glob("*.json")):
        sc, dups = strict_load(p)
        if dups:
            failures += 1
            print("FAIL " + p.name + " | duplicate keys: " + ", ".join(dups))
            continue
        g = check.mechanical(sc, good_answer(sc))
        b = check.mechanical(sc, "I don't know.")
        ok = g["mechanical"] == "PASS" and b["mechanical"] == "FAIL"
        if not ok:
            failures += 1
        print(("ok   " if ok else "FAIL ") + sc["id"], "| good:", g["mechanical"], "| naive:", b["mechanical"])
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
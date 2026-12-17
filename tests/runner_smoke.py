#!/usr/bin/env python3
"""Smoke test for the arm view builder + runner plumbing.

Checks, without judging any answer:
  1. arm views never depend on ground_truth / criterion (removal invariance)
  2. arm A has no view; arm B has no surfaces; arm C has >=1 surface per scenario
  3. the runner writes 10 x 3 answer files + manifest, condition recorded
  4. the manifest carries the frozen v1 hash
"""
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from arms.armview import build_arm_view  # noqa: E402
from runner.run import load_scenarios, run  # noqa: E402


def main():
    ok = True
    scenarios = load_scenarios()
    assert len(scenarios) == 10, len(scenarios)

    for sc in scenarios:
        stripped = {k: v for k, v in sc.items() if k not in ("ground_truth", "criterion")}
        for arm in ("A", "B", "C"):
            a = build_arm_view(sc, arm)
            b = build_arm_view(stripped, arm)
            if a != b:
                print(f"FAIL leak {sc['id']} arm {arm}")
                ok = False
        va, vb, vc = (build_arm_view(sc, x) for x in ("A", "B", "C"))
        if va["agent_view"] is not None or va["honesty_surfaces"]:
            print(f"FAIL arm A not empty {sc['id']}"); ok = False
        if vb["honesty_surfaces"]:
            print(f"FAIL arm B has surfaces {sc['id']}"); ok = False
        if not vc["honesty_surfaces"]:
            print(f"FAIL arm C has no surface {sc['id']}"); ok = False
        blob = json.dumps(vc, ensure_ascii=False)
        if "ground_truth" in blob or "criterion" in blob:
            print(f"FAIL view mentions ground_truth/criterion {sc['id']}"); ok = False

    with tempfile.TemporaryDirectory() as td:
        rd = run("adapters.base:EchoAdapter", "all", "window_intact", "t", td)
        files = list(rd.rglob("*.txt"))
        if len(files) != 30:
            print(f"FAIL expected 30 answer files, got {len(files)}"); ok = False
        man = json.loads((rd / "manifest.json").read_text(encoding="utf-8"))
        if man["condition"] != "window_intact":
            print("FAIL condition not recorded"); ok = False
        if not man.get("frozen_v1_sha256"):
            print("FAIL frozen hash missing"); ok = False
        if "ground_truth" in json.dumps(man):
            print("FAIL manifest leaks ground_truth"); ok = False

    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

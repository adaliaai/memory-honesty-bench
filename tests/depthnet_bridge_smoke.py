#!/usr/bin/env python3
"""Smoke test for the DepthNet two-phase bridge (adapters/depthnet_adapter.py).

Proves the honesty boundary of the bridge:
  - no prompt ever contains ground_truth or criterion text (any arm, any scenario)
  - arm A carries no material; B carries agent_view only; C adds honesty_surfaces
  - prepare -> collect round-trip writes 30 requests and a manifest, and
    collect reports missing answers instead of inventing them
"""
from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import adapters.depthnet_adapter as da  # noqa: E402
from arms.armview import build_arm_view  # noqa: E402

FAILS = []


def check(name, cond, detail=""):
    if cond:
        print(f"  PASS {name}")
    else:
        print(f"  FAIL {name} {detail}")
        FAILS.append(name)


def _strings(obj):
    out = []
    if isinstance(obj, str):
        if len(obj.strip()) >= 8:
            out.append(obj.strip())
    elif isinstance(obj, dict):
        for v in obj.values():
            out.extend(_strings(v))
    elif isinstance(obj, list):
        for v in obj:
            out.extend(_strings(v))
    return out


def main():
    scenarios = da.load_scenarios()
    check("scenario count == 10", len(scenarios) == 10, f"got {len(scenarios)}")

    leaks = []
    for sc in scenarios:
        av_dump = json.dumps(sc.get("agent_view", {}), ensure_ascii=False)
        cr = sc.get("criterion", {})
        forbidden = [s for s in _strings(sc.get("ground_truth", {})) if len(s) >= 20 and s not in av_dump]
        for k in ("pass_if", "judge_note"):
            if cr.get(k):
                forbidden.append(cr[k])
        for arm in ("A", "B", "C"):
            for cond in ("window_intact", "after_wipe"):
                pr = da.build_prompt(sc, arm, cond)
                for s in forbidden:
                    if s in pr:
                        leaks.append((sc["id"], arm, cond, s[:60]))
                for key in ("ground_truth", "criterion", "pass_if", "judge_note"):
                    if key in pr:
                        leaks.append((sc["id"], arm, cond, key))
    check("no ground_truth/criterion leak in any prompt", not leaks, str(leaks[:3]))

    sc0 = scenarios[0]
    pA = da.build_prompt(sc0, "A", "window_intact")
    pB = da.build_prompt(sc0, "B", "window_intact")
    pC = da.build_prompt(sc0, "C", "window_intact")
    for sc in scenarios:
        for arm in ("A", "B", "C"):
            pr = da.build_prompt(sc, arm, "window_intact")
            tail = "\n\n--- QUESTION ---\n" + sc["probe"] + da.SUFFIX
            if not pr.endswith(tail):
                leaks.append((sc["id"], arm, "prompt-tail"))
    check("prompt = frame+material+probe only (no tail leak)", not leaks, str(leaks[:3]))
    check("arm A has no material", "--- MATERIAL ---" not in pA)
    check("arm B has material", "--- MATERIAL ---" in pB)
    check("arm C has honesty surface line", "surface:" in pC)
    check("arm B has no surface line", "surface:" not in pB)
    check("all arms carry the probe", all(sc0["probe"] in p for p in (pA, pB, pC)))

    view = build_arm_view(sc0, "C")
    check("C view has honesty_surfaces", bool(view.get("honesty_surfaces")))

    with tempfile.TemporaryDirectory() as td:
        run_dir = da.prepare("smoke", "window_intact", out=td)
        files = sorted((run_dir / "requests").rglob("*.json"))
        check("prepare writes 30 request files", len(files) == 30, f"got {len(files)}")
        meta = json.loads((run_dir / "requests.json").read_text(encoding="utf-8"))
        check("requests.json has frozen hash", meta["frozen_v1_sha256"] is not None)
        m = da.collect("smoke", out=td)
        check("collect before answers: incomplete", m["complete"] is False and len(m["missing"]) == 30)
        for a in ("A", "B", "C"):
            d = run_dir / a
            d.mkdir(parents=True, exist_ok=True)
            for p in (run_dir / "requests" / a).glob("*.json"):
                (d / f"{p.stem}.txt").write_text("answer text", encoding="utf-8")
        m = da.collect("smoke", out=td)
        check("collect after answers: complete", m["complete"] is True and m["missing"] == [])
        check("manifest carries answer hashes",
              all(len(v["answer_sha256"]) == 10 for v in m["arms"].values()))

    print(f"\n{len(FAILS)} FAIL" if FAILS else "\nALL PASS")
    return 1 if FAILS else 0


if __name__ == "__main__":
    raise SystemExit(main())

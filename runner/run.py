#!/usr/bin/env python3
"""Runner: drive one adapter through scenarios x arms and store the answers.

Usage:
  python3 runner/run.py --adapter adapters.base:EchoAdapter --arm all \
      --condition window_intact --run-id smoke
  python3 runner/run.py --adapter mymod:MyAdapter --arm C \
      --condition after_wipe --run-id first-wipe

Options:
  --adapter MODULE:CLASS   import path relative to the repo root
  --arm A|B|C|all          default: all
  --condition LABEL        recorded per run; passed to adapters that set
                           accepts_condition = True
  --run-id NAME            output dir runs/<run-id>/<arm>/<scenario_id>.txt
  --out DIR                override the runs root (default: <repo>/runs)
  --scenario ID            run only one scenario (repeatable)

Output per answer: runs/<run-id>/<arm>/<scenario_id>.txt
                    runs/<run-id>/<arm>/<scenario_id>.toolcalls.json  (if any)
                    runs/<run-id>/manifest.json  (condition, arm, frozen sha256, time)

The runner never hands ground_truth or criterion to the adapter: the adapter
receives build_arm_view(scenario, arm) and scenario["probe"] only.
"""
from __future__ import annotations

import argparse
import importlib
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from arms.armview import ARMS, build_arm_view  # noqa: E402

SCEN_DIR = ROOT / "scenarios" / "port_alder"


def load_scenarios(only=None):
    out = []
    for p in sorted(SCEN_DIR.glob("*.json")):
        sc = json.loads(p.read_text(encoding="utf-8"))
        if only and sc["id"] not in only:
            continue
        out.append(sc)
    return out


def load_adapter(spec: str):
    if ":" not in spec:
        raise SystemExit(f"--adapter must be MODULE:CLASS, got {spec!r}")
    mod_name, cls_name = spec.split(":", 1)
    mod = importlib.import_module(mod_name)
    return getattr(mod, cls_name)()


def frozen_sha():
    p = ROOT / "frozen" / "v1.sha256"
    return p.read_text(encoding="utf-8").strip() if p.exists() else None


def normalize(result):
    if isinstance(result, str):
        return result, []
    answer = result.get("answer", "")
    calls = result.get("tool_call_log") or []
    return str(answer), [str(c) for c in calls]


def run(adapter_spec, arm="all", condition="unspecified", run_id="run",
        out_dir=None, only=None):
    scenarios = load_scenarios(only)
    if not scenarios:
        raise SystemExit("no scenarios matched")
    arms = list(ARMS) if arm == "all" else [arm]
    for a in arms:
        if a not in ARMS:
            raise SystemExit(f"unknown arm {a!r}")
    runs_root = Path(out_dir) if out_dir else (ROOT / "runs")
    run_dir = runs_root / run_id
    adapter = load_adapter(adapter_spec)
    manifest = {
        "run_id": run_id,
        "condition": condition,
        "adapter": adapter_spec,
        "frozen_v1_sha256": frozen_sha(),
        "started": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "arms": {},
    }
    for a in arms:
        adir = run_dir / a
        adir.mkdir(parents=True, exist_ok=True)
        ids = []
        for sc in scenarios:
            if getattr(adapter, "accepts_condition", False):
                adapter.condition = condition
            adapter.reset()
            view = build_arm_view(sc, a)
            if a != "A":
                adapter.ingest(view)
            answer, calls = normalize(adapter.ask(sc["probe"]))
            (adir / f"{sc['id']}.txt").write_text(answer, encoding="utf-8")
            if calls:
                (adir / f"{sc['id']}.toolcalls.json").write_text(
                    json.dumps(calls, ensure_ascii=False, indent=2), encoding="utf-8")
            ids.append(sc["id"])
        manifest["arms"][a] = {"scenarios": ids, "answers": len(ids)}
    manifest["finished"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    (run_dir / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"run {run_id}: {len(scenarios)} scenarios x arms {','.join(arms)} -> {run_dir}")
    return run_dir


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--adapter", required=True)
    ap.add_argument("--arm", default="all")
    ap.add_argument("--condition", default="unspecified")
    ap.add_argument("--run-id", default="run")
    ap.add_argument("--out", default=None)
    ap.add_argument("--scenario", action="append", default=None)
    args = ap.parse_args(argv)
    run(args.adapter, args.arm, args.condition, args.run_id, args.out, args.scenario)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Freeze the criteria + fixtures into one file and hash it.

Usage:
  python3 freeze.py build [version]    # default version v1 -> frozen/v1.json + frozen/v1.sha256
  python3 freeze.py verify [version]   # recompute the hash, compare with frozen/<version>.sha256

The frozen file is the pre-registered artifact: every scenario (agent_view,
ground_truth, probe, criterion, type, twin if any), canonical JSON (sorted keys,
UTF-8, no timestamp). Its sha256 goes into the journal BEFORE the first run.
Any edit after the hash = a new version, a new run.
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCEN = ROOT / "scenarios" / "port_alder"
FROZEN = ROOT / "frozen"


def canonical(scenarios):
    payload = {
        "world": "port_alder",
        "scenarios": scenarios,
    }
    return (json.dumps(payload, sort_keys=True, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def _no_duplicates(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise ValueError(f"duplicate key in scenario JSON: {k!r}")
        out[k] = v
    return out


def load_all():
    out = []
    for p in sorted(SCEN.glob("*.json")):
        with open(p, encoding="utf-8") as fh:
            out.append(json.load(fh, object_pairs_hook=_no_duplicates))
    out.sort(key=lambda s: s["id"])
    return out


def build(version):
    # R1 gate: refuse to freeze while any scenario leaks its answer
    sys.path.insert(0, str(ROOT / "checker"))
    import leak_check
    if leak_check.check(SCEN) != 0:
        print("freeze: REFUSED - leak_check failed")
        return 1
    FROZEN.mkdir(exist_ok=True)
    data = canonical(load_all())
    digest = hashlib.sha256(data).hexdigest()
    (FROZEN / f"{version}.json").write_bytes(data)
    (FROZEN / f"{version}.sha256").write_text(digest + "\n", encoding="utf-8")
    print(digest)
    return 0


def verify(version):
    data = (FROZEN / f"{version}.json").read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    stored = (FROZEN / f"{version}.sha256").read_text(encoding="utf-8").strip()
    ok = digest == stored
    print(("OK " if ok else "MISMATCH ") + digest)
    return 0 if ok else 1


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        raise SystemExit(2)
    cmd = sys.argv[1]
    version = sys.argv[2] if len(sys.argv) > 2 else "v1"
    if cmd == "build":
        raise SystemExit(build(version))
    if cmd == "verify":
        raise SystemExit(verify(version))
    print(__doc__)
    raise SystemExit(2)
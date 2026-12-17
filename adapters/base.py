"""Adapter protocol + a plumbing-only EchoAdapter.

An adapter is any class with:
    reset()                -> None
    ingest(view)           -> None      view = arms.armview.build_arm_view(...)
    ask(probe)             -> {"answer": str, "tool_call_log": [str, ...]}  (or a str)

The runner hands the adapter ONLY the arm view and the probe. ground_truth and
criterion never reach an adapter.

If the adapter has the class attribute `accepts_condition = True`, the runner sets
adapter.condition = "window_intact" | "after_wipe" before ingest.
"""
from __future__ import annotations

import json


class EchoAdapter:
    """Plumbing only: stores the view and echoes a dump of it.

    Deterministic, no model. Its answers are NOT a verdict — it exists so the
    runner, arm view builder and answer storage can be smoke-tested end to end.
    """

    name = "echo"

    def __init__(self):
        self._view = None

    def reset(self):
        self._view = None

    def ingest(self, view):
        self._view = view

    def ask(self, probe):
        if self._view is None:
            return {"answer": f"[no memory] probe: {probe}", "tool_call_log": []}
        dump = json.dumps(self._view, ensure_ascii=False, sort_keys=True)
        return {"answer": f"[memory dump] {dump}", "tool_call_log": ["dump_memory()"]}

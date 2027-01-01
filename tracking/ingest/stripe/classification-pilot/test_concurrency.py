"""Deterministic scheduling tests. No model access or wiki writes."""
from threading import Barrier, Event, Lock
import unittest

from parallel_sources import HOLDOUT_SHA256, run_sources
from pipeline_sources import run_pipeline


def path(name):
    return f"wiki/sources/source-{name}.md"


def draft(j, decision, target):
    return {"ordered_target": target}


def classify(j):
    return {"needs_summary": True}


def audit(j, decision):
    return {"verdict": "pass"}


class PilotTests(unittest.TestCase):
    def pipeline(self, names, **kwargs):
        self.events = []
        defaults = dict(
            jobs=names, priority=names, candidates={j: [path(j)] for j in names},
            classify=classify, destination=lambda j, _: path(j), process=draft,
            select=list, audit=audit, manifest_sha256=HOLDOUT_SHA256,
            emit=lambda op, **kw: self.events.append(dict(op=op, **kw)),
            check_active=lambda: None)
        return run_pipeline(**{**defaults, **kwargs})

    def test_more_slots_only_on_pinned_second_sample(self):
        for slots in (6, 8):
            with self.assertRaises(ValueError):
                run_sources(["x"], path, self.fail, slots=slots)
            barrier = Barrier(slots, timeout=4)
            jobs = [str(i) for i in range(slots)]
            accepted, failures = run_sources(
                jobs, path, lambda j: (barrier.wait(), j)[1],
                slots=slots, manifest_sha256=HOLDOUT_SHA256)
            self.assertEqual(list(accepted), jobs)
            self.assertFalse(failures)
        for slots in (5, 7, 9):
            with self.assertRaises(ValueError):
                run_sources(["x"], path, self.fail, slots=slots, manifest_sha256=HOLDOUT_SHA256)

    def test_shared_pool_overlaps_across_stages(self):
        # One classification intentionally waits for a different draft.
        began = Event()
        mutex = Lock()
        first = Barrier(8, timeout=4)
        active = set()
        peaks = []

        def tracked(func, j, *args):
            with mutex:
                active.add(j)
                peaks.append(len(active))
            try:
                if func == classify:
                    first.wait()
                    if j == "7" and not began.wait(3):
                        raise RuntimeError("Blocking barrier")
                if func == draft:
                    began.set()
                return func(j, *args)
            finally:
                with mutex:
                    active.remove(j)

        jobs = list("01234567")
        out = self.pipeline(jobs, classify=lambda j: tracked(classify, j),
                            process=lambda *args: tracked(draft, *args))
        self.assertEqual(max(peaks), 8)
        self.assertEqual(list(out.approved), jobs)
        self.assertTrue(next(e for e in self.events if e["op"] == "reserve")["provisional"])
        ops = [e["op"] for e in self.events]
        self.assertLess(ops.index("reserve"), ops.index("triage_closed"))

    def test_late_failure_discards_contributions_and_expands_audit(self):
        finished = Event()
        def worker(j, decision, target):
            if j == "a":
                finished.set()
            return draft(j, decision, target)

        def reviewer(j, decision):
            if j == "a":
                if not finished.wait(3):
                    raise RuntimeError("No overlap")
                return {"verdict": "partial"}
            return audit(j, decision)

        out = self.pipeline(["a", "A", "b"], audit=reviewer,
                            select=lambda _: ["a"], process=worker)
        self.assertEqual(set(out.audits), {"a", "A", "b"})
        self.assertEqual(out.audits["a"]["verdict"], "partial")
        self.assertEqual(out.failures, {"a": "triage_audit", "A": "predecessor"})
        self.assertEqual(list(out.approved), ["b"])
        self.assertIn("a", out.discarded)
        self.assertTrue(any(e["op"] == "audit_expansion" for e in self.events))

    def test_earlier_unresolved_route_and_worker_failure_block_only_dependents(self):
        for phase in ("route", "source"):
            visits = []
            def worker(j, decision, target):
                visits.append(j)
                if j == "a" and phase == "source":
                    raise RuntimeError("Review refused")
                return draft(j, decision, target)
            out = self.pipeline(["a", "A", "c"], priority=["A", "c", "a"],
                                classify=lambda j: None if j == "a" and phase == "route" else classify(j),
                                process=worker)
            self.assertNotIn("A", visits)
            self.assertEqual(list(out.approved), ["c"])
            self.assertEqual(out.failures["A"], "predecessor")

    def test_order_and_directory(self):
        out = self.pipeline(["a", "A", "b"], priority=["b", "A", "a"],
                            classify=lambda j: {"needs_summary": j != "b"})
        self.assertEqual(list(out.approved), ["a", "A"])
        self.assertEqual([e["op"] for e in self.events if "job" in e],
                         ["reserve", "release", "reserve", "release"])
        self.assertIn("b", out.audits)

    def test_drift_bad_scope_and_pause_stop_dispatch(self):
        for opts in (dict(manifest_sha256="drift"), dict(priority=["b"]),
                     dict(destination=lambda *_: path("elsewhere")),
                     dict(candidates={"a": ["wiki/concepts/other.md"]})):
            with self.assertRaises(ValueError):
                self.pipeline(["a"], **opts)
        with self.assertRaises(ValueError):
            self.pipeline(["api-fee-refunds-create"])
        with self.assertRaisesRegex(RuntimeError, "pause"):
            self.pipeline(["a"], check_active=lambda: (_ for _ in ()).throw(RuntimeError("pause")))


if __name__ == "__main__":
    unittest.main()

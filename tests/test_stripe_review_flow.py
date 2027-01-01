"""Offline tests for the Stripe source adapter and coordinator."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from dataclasses import replace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from stripe_ingest_scheduler import CallPool, CleanupError, RoleTimeout, run_role
from stripe_merge_queue import Revision
from stripe_review_flow import Corrections, digest, preflight, render_handoff


class Handoff(unittest.TestCase):
    def test_probes_include_both_checkers_and_two_answers(self):
        seen = []
        def adapter(*args):
            result = render_handoff(*args)
            claims = json.loads(result.split("\nLOCAL CHECKS\n")[1])
            answers = json.loads(result.split("\nANSWERS\n")[1].split("\nLOCAL CHECKS\n")[0])
            seen.append((len(answers), bool(claims["claim_checks"]["findings"]),
                         bool(claims["standalone_checks"])))
            return result
        self.assertEqual(len(set(preflight(adapter))), 2)
        self.assertEqual(seen, [(2,False,False), (2,True,True)])

    def test_original_failure_stops_the_probe(self):
        def broken(*args):
            block = render_handoff(*args)
            checks = json.loads(block.split("\nLOCAL CHECKS\n")[1])
            return checks["claim_checks"] + checks["standalone_checks"]
        with self.assertRaises(TypeError):
            preflight(broken)

    def test_cannot_silently_omit_a_check_or_answer(self):
        for field in ("claim_checks", "standalone_checks", "Earlier and current conditions."):
            with self.assertRaises(ValueError):
                preflight(lambda *a: render_handoff(*a).replace(field,""))

    def test_mismatched_attempt_and_checker_schema_fail_closed(self):
        def stale(order,guide,body,receipt,cues):
            return render_handoff(order,guide,body,dict(receipt,attempt=0),cues)
        with self.assertRaises(ValueError):
            preflight(stale)
        with patch("stripe_review_flow.source_findings",return_value={}):
            with self.assertRaises(ValueError):
                preflight()


class Coordinator(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.pool = CallPool(self.root, 10, 8)
        self.queue = Corrections()
        self.report = dict(verdict="changes_requested", required_changes=["Check the exception"])
        self.stamp = digest(json.dumps(self.report,indent=2)+"\n")

    def enqueue(self, group, *others):
        self.queue.returned(group,1,self.report,self.stamp,[group,*others],limit=4)
        return Revision(group,2,digest(group),frozenset([group]))

    def submit(self, item, blocked=()):
        self.queue.submit(self.queue.next_ready(blocked),item,blocked,previous=self.stamp)

    def test_unrelated_corrections_bypass_the_slow_source(self):
        first=self.enqueue("invoice","slow")
        other=self.enqueue("wallet")
        self.submit(other,{"slow"})
        self.assertIsNone(self.queue.next_ready({"slow"}))
        self.assertEqual(first.group,self.queue.next_ready(set()).group)
        self.assertIsNone(self.queue.next_ready(set(),hold=True))

    def test_linked_evidence_and_catalog_collision(self):
        one=self.enqueue("group1","catalog/shared")
        self.enqueue("group2","catalog/shared")
        self.submit(one)
        self.assertIsNone(self.queue.next_ready(set()))
        self.assertIsNone(self.queue.take(self.pool,lambda _:one,urgent=True))
        ticket,lease=self.queue.take(self.pool,lambda _:one)
        self.queue.invalidate({"catalog/shared"})
        lease.close()
        self.assertFalse(self.queue.finish(ticket,lambda _:one))
        self.assertFalse(self.queue.dependencies or self.queue.waiting)

    def test_return_hash_budget_and_duplicate_checks(self):
        for n,h in [(1,"x"),(4,self.stamp)]:
            with self.assertRaises(ValueError):
                self.queue.returned("A",n,self.report,h,{"A"},limit=4)
        a=self.enqueue("A")
        with self.assertRaises(ValueError):
            self.enqueue("A")
        with self.assertRaises(ValueError):
            self.submit(replace(a,destinations=frozenset({"A","new"})))
        with self.assertRaises(ValueError):
            self.queue.submit(self.queue.next_ready(set()),a,(),previous="stale")

    def test_stale_pending_does_not_reserve_resources(self):
        a=self.enqueue("A")
        self.submit(a)
        self.assertIsNone(self.queue.take(self.pool,lambda _:replace(a,key="changed")))
        self.assertFalse(self.queue.dependencies)
        self.pool.pause()
        self.assertIsNone(self.pool.try_acquire())

    def test_timeout_reaps_then_retries_same_bytes_under_eight(self):
        # Only local disposable processes. The first one writes a partial response.
        leases = [self.pool.try_acquire() for _ in range(10)]
        for lease in leases:
            self.addCleanup(lease.close)
        payload = b"same pinned review"
        with self.assertRaises(RoleTimeout) as raised:
            run_role([sys.executable,"-c","print('partial',flush=True)\nimport time\ntime.sleep(2)"],
                     self.root,payload,deadline=.15,poll=.02,pool=self.pool)
        recovery=raised.exception.recovery
        self.assertTrue(recovery["reaped"] and recovery["group_gone"] and self.pool.reduced.exists())
        self.assertLessEqual(recovery["cleanup"],2)
        for lease in leases[:2]:
            lease.close()
            self.assertIsNone(self.pool.try_acquire())
        leases[2].close()
        with self.pool.try_acquire():
            result=run_role([sys.executable,"-c","import sys\nsys.stdout.buffer.write(sys.stdin.buffer.read())"],
                            self.root,payload,deadline=2,pool=self.pool)
            self.assertEqual(result.stdout,payload)
            self.assertIsNone(self.pool.try_acquire())

    def test_unconfirmed_cleanup_pauses_all_queues(self):
        with self.pool.try_acquire(), patch("stripe_ingest_scheduler._group_alive", return_value=True):
            with self.assertRaises(CleanupError):
                run_role([sys.executable,"-c","import time\ntime.sleep(2)"],self.root,b"local",
                         deadline=.12,cleanup_timeout=.06,pool=self.pool)
        self.assertTrue(self.pool.hold.exists())
        self.assertIsNone(CallPool(self.root,10,8).try_acquire())


if __name__=="__main__":
    unittest.main()


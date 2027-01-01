"""Drop a finding, change evidence or remove approval. No saved inputs are modified."""
import copy
import unittest

from evidence import Corpus, reconstruct
from score import evaluate
from timing import intervals, replay_tickets, schedule


class ReplayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c = Corpus()
        cls.c.sources()
        cls.versions = dict(cls.c.versions())
        cls.found = cls.c.scan(cls.versions)

    def test_every_return_needs_its_own_evidence(self):
        for key in self.c.pins["prepared"]:
            findings = copy.deepcopy(self.found)
            for flags in findings[key].values():
                for issue in flags:
                    issue["evidence"] = {}
            self.assertEqual(evaluate(self.c, self.versions, findings)["complete_returns"], 8, key)

    def test_later_defect_does_not_count_as_the_earlier_finding(self):
        bad = copy.deepcopy(self.found)
        bad["S1183/1"] = copy.deepcopy(self.found["S1183/2"])
        self.assertFalse(evaluate(self.c, self.versions, bad)["reports"]["S1183/1"]["complete"])
        bad["S1183/2"] = copy.deepcopy(self.found["S1183/1"])
        with self.assertRaisesRegex(ValueError, "S1183/2 claim"):
            evaluate(self.c, self.versions, bad)

    def test_unchanged_final_pages(self):
        self.assertEqual(self.c.finish(self.versions)["installed_hashes"], 138)
        for key, snapshots in self.found.items():
            k, n = key.split("/")
            if self.c.archive[k]["merge/approved.json"]["attempt"] == int(n):
                self.assertFalse(any(snapshots.values()), key)

    def test_bad_patch(self):
        path, change = next(iter(self.c.packets["S1183/1"]["changes"].items()))
        with self.assertRaises(ValueError):
            reconstruct(self.c.base[path], dict(change, patch=change["patch"] + "\n+extra"))

    def test_answer_and_audit_drift_block(self):
        for k, label in [("S1183", "body"), ("S1157", "audit")]:
            c = Corpus()
            if label == "audit":
                c.archive[k]["route-audit/approved.json"]["result"]["checks"][0] = "wrong sample"
            else:
                c.archive[k]["source/approved.json"]["body"]["answers"][0] += " extra"
            with self.assertRaises(ValueError):
                c.sources()

    def test_check_all_failed_transports(self):
        events = self.c.events.copy()
        lost = next(ev for ev in events if ev["op"] == "fallback" and ev["reason"] == "deadline")
        events.remove(lost)
        with self.assertRaises(ValueError):
            intervals(events)

    def test_cost_and_caps(self):
        tickets = replay_tickets(self.c, self.versions, self.found)
        b = schedule(self.c, tickets, "recorded")
        x = schedule(self.c, tickets, "individual", 1)
        self.assertEqual((234, 10, b["job_seconds"]), (x["transports"], x["peak"], x["job_seconds"]))
        self.assertEqual(9, len(x["corrected_reviews"]))
        self.assertAlmostEqual(x["seconds"], x["any_call"] + x["no_call"], places=3)
        self.assertEqual(4, x["corrected_reviews"]["S1183/2"]["cumulative_attempt"])
        self.assertLess(x["seconds"], b["seconds"])


if __name__ == "__main__":
    unittest.main()

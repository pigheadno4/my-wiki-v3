"""Negative controls on copies. No saved evidence is modified."""
import unittest
from copy import deepcopy
from unittest.mock import patch

from evidence import Corpus, reconstruct
from scan import guides, source_scan, topic_scan
from score import score, rubric, SOURCE, MERGE, fingerprint
from timing import schedule, timeline


class ReplayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        c = cls.c = Corpus()
        c.sources()
        cls.versions = dict(c.versions())
        cls.docs = guides(c)
        cls.sources = source_scan(c, cls.docs)
        cls.topics = topic_scan(c, cls.docs, cls.versions)
        c.finish(cls.versions)

    def evaluate(self, sources, topics):
        # Disable the frozen first-pass equality check to exercise the
        # request-level checks on their own.
        with patch("score.verify_scans"):
            return score(self.c, self.docs, self.versions, sources, topics)

    def test_drop_each_source_witness(self):
        count = 0
        for key, requests in rubric(SOURCE).items():
            for rule, fields, *_ in requests:
                bad = deepcopy(self.sources[key])
                match = next(v for v in bad["findings"]
                             if v["rule"] == rule and v["field"] == fields.split(",")[0])
                match["evidence"]["current"]["lines"] = []
                with self.subTest(key=key, rule=rule), self.assertRaises(ValueError):
                    self.evaluate({**self.sources, key:bad}, self.topics)
                count += 1
        self.assertEqual(count, 39)

    def test_drop_each_merge_location_even_when_other_hits_remain(self):
        count = 0
        for key, requests in rubric(MERGE).items():
            for rule, _, nums, *_ in requests:
                bad = deepcopy(self.topics[key])
                claims = bad["data"]["findings"]
                claims.remove(next(v for v in claims if v["rule"] == rule and v["line"] == int(nums.split(",")[-1])))
                bad["checksum"] = fingerprint(bad["data"])
                with self.subTest(key=key, rule=rule), self.assertRaises(ValueError):
                    self.evaluate(self.sources, {**self.topics, key:bad})
                count += 1
        self.assertEqual(count, 16)

    def test_later_revision_cannot_substitute_for_original(self):
        for a, b in (("S2748/1", "S2748/2"), ("S3164/2", "S3164/3")):
            with self.assertRaises(ValueError):
                self.evaluate({**self.sources, a:self.sources[b]}, self.topics)
        with self.assertRaises(ValueError):
            self.evaluate(self.sources, {**self.topics, "S2970/1":self.topics["S2970/2"]})

    def test_wrong_linked_snapshot(self):
        entry = deepcopy(self.sources["S3144/1"])
        entry["findings"][0]["evidence"]["linked"]["sha256"] = "f"*64
        with self.assertRaises(ValueError):
            self.evaluate({**self.sources, "S3144/1":entry}, self.topics)

    def test_quote_and_caption_are_distinct(self):
        entry = deepcopy(self.sources["S3152/1"])
        entry["findings"] = [f for f in entry["findings"] if f["field"] != "caption_quotes"]
        with self.assertRaises(ValueError):
            self.evaluate({**self.sources, "S3152/1":entry}, self.topics)

    def test_bad_patch(self):
        path, change = next(iter(self.c.packets["S2970/2"]["changes"].items()))
        with self.assertRaises(ValueError):
            reconstruct(self.c.base[path], dict(change, patch=change["patch"]+"\n+invalid"))

    def test_answer_and_audit_drift(self):
        for edit in ("answer", "audit"):
            c = Corpus()
            if edit == "answer":
                c.archive["S3164"]["source/approved.json"]["body"]["answers"][1] += " extra"
            else:
                k = c.manifest["audit_job_ids"][0]
                c.archive[k]["route-audit/approved.json"]["result"]["checks"][1] = "other"
            with self.assertRaises(ValueError):
                c.sources()

    def test_timing_keeps_all_intervals(self):
        times = schedule(self.c, 0.5)
        self.assertEqual(times["control"]["calls"], 303)
        self.assertEqual(times["preserved_log_reviews"], 6)
        self.assertEqual(times["sensitivity_only"][0]["seconds_saved"], -0.5)
        self.assertLess(times["unoccupied_before_recording"], times["control"]["no_active"])
        with self.assertRaises(ValueError):
            timeline([(0, 1)]*11)


if __name__ == "__main__":
    unittest.main()

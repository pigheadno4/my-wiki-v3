import unittest

from scripts.paypal_review_preparation import (
    Capture, CorrectionQueue, EvidencePairs, align, correction, digest, fingerprint, replacement, unpack
)


class PayPalPreparationTests(unittest.TestCase):
    def setUp(self):
        self.a = "raw/paypal-new/a/earlier.md"
        self.b = "raw/paypal-new/a/later.md"
        self.left = "A\nA\nonly earlier\nblank\n\n3\tX\n"
        self.right = "A\nonly later\nA\nblank\n\n3\tX\n"
        self.x = Capture("owner", self.a, digest(self.left))
        self.y = Capture("owner", self.b, digest(self.right))
        self.pairs = EvidencePairs("scope", {"owner": (self.x, self.y)})
        self.orders = {"A": "one", "B": "two"}
        self.q = CorrectionQueue(self.orders)
        self.state = {"page": digest("old")}
        self.rows = [self.item("A")]

    def item(self, group, advice="Replace “old” with “new”."):
        pin = self.orders[group]
        p = dict(order_pin=pin, proposal_only=True, affected={}, review=dict(input_sha256=pin, target=group),
                 request=dict(target="page", claim="old", evidence=["note"], proposed_correction=advice))
        return correction(p, "old", self.state, self.orders)

    def test_round_trip_preserves_duplicated_lines_tabs_empty_lines_and_versions(self):
        rows = align(self.left, self.right)
        self.assertEqual(unpack(rows), (self.left, self.right))
        self.assertEqual(rows.count("blank"), 1)
        self.assertEqual(unpack(align("é\n", "e\u0301\n")), ("é\n", "e\u0301\n"))
        for line in ("1\t1\tx\n", "2\t1\ty\n", "-\t-\tz\n", "1\t1\tx"):
            with self.subTest(line=line), self.assertRaises(ValueError):
                unpack(rows + line)

    def test_unrepresentable_evidence_goes_back_to_separate_files(self):
        for text in ("x", "a\r\n", "foo\u2028bar\n"):
            self.assertIsNone(align(text, self.right))

    def test_cache_rechecks_each_consumer_and_cannot_cross_identities(self):
        for _ in range(2):
            paired = self.pairs.render(self.x, self.y, self.left, self.right)
            self.assertIn(self.a, paired)
            self.assertIn(self.b, paired)
        self.assertEqual(self.pairs.hits, 1)
        cases = [(self.x, self.y, self.left, "stale"), (self.y, self.x, self.right, self.left),
                 (self.x, Capture("other", self.b, digest(self.right)), self.left, self.right)]
        for args in cases:
            with self.assertRaises(ValueError):
                self.pairs.render(*args)
        self.pairs.cache[next(iter(self.pairs.cache))] = align("a\n", "b\n")
        with self.assertRaises(ValueError):
            self.pairs.render(self.x, self.y, self.left, self.right)

    def test_ambiguous_replacement_stays_manual(self):
        self.assertIsNone(replacement("old old", "Replace “old” with “new”."))
        self.assertIsNone(replacement("old", "Add more context."))
        self.assertEqual(self.rows[0]["edit"]["preview_sha256"], digest("new"))

    def test_barrier_is_required_and_provisional_work_is_private(self):
        self.q.receive("A", "one", "changes_requested", self.rows)
        self.rows[0]["readers"].append("mutated")
        with self.assertRaises(ValueError):
            self.q.reconcile(self.orders, self.state, self.q.completed)
        self.q.receive("B", "two", "approved", [])
        result = self.q.reconcile(self.orders, self.state, self.q.completed)
        self.assertEqual(result["page"]["readers"], ["A", "B"])
        self.assertTrue(result["page"]["for_review_only"])
        with self.assertRaises(ValueError):
            self.q.receive("A", "one", "approved", [])

    def test_late_same_page_report_reopens_work_and_keeps_both(self):
        self.q.receive("A", "one", "changes_requested", self.rows)
        later = [self.item("B", "Replace “old” with “different”.")]
        self.q.receive("B", "two", "changes_requested", later)
        ticket = self.q.reconcile(self.orders, self.state, {"A":fingerprint(self.rows),"B":fingerprint(later)})
        self.assertTrue(ticket["page"]["needs_rebuild"])
        self.assertEqual(len(ticket["page"]["reports"]), 2)

    def test_missing_evidence_blocks_early_edit(self):
        missing = self.item("A", "Verify raw/paypal-new/absent.md")
        self.assertEqual(missing["missing"], ["raw/paypal-new/absent.md"])
        self.q.receive("A", "one", "changes_requested", [missing])
        self.q.receive("B", "two", "approved", [])
        self.assertTrue(self.q.reconcile(self.orders, self.state, self.q.completed)["page"]["needs_rebuild"])

    def test_stale_invalid_and_wrong_reviewer_fail(self):
        for args in (("A", "old", "approved", []), ("A", "one", "changes_requested", []),
                     ("A", "one", "approved", self.rows), ("B", "two", "changes_requested", self.rows),
                     ("A", "one", "changes_requested", self.rows * 2)):
            with self.assertRaises(ValueError):
                self.q.receive(*args)
        self.q.receive("A", "one", "changes_requested", self.rows)
        self.q.receive("B", "two", "approved", [])
        for args in (({}, self.state, self.q.completed), (self.orders, {}, self.q.completed),
                     (self.orders, self.state, {})):
            with self.assertRaises(ValueError):
                self.q.reconcile(*args)

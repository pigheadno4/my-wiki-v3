"""Coverage for full-topic prompts and single-coordinator corrected review dispatch."""
import hashlib
import sys
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from stripe_decision_review import Evidence, decision_findings, related_statements
from stripe_ingest_scheduler import CallPool
from stripe_merge_queue import ReadyReviews, revision


def source(route, text, name="x", chapter="## Current\nSummary\n"):
    url = "https://docs.stripe.com/" + route
    raw = f"<!-- Source URL: {url} -->\n" + text
    return Evidence(name, url, "raw/item.md", hashlib.sha256(raw.encode()).hexdigest(),
                    raw, "wiki/sources/entry.md", chapter)


class DecisionTests(unittest.TestCase):
    def test_removed_qualifier_and_aliases(self):
        old = "## Start\nKeep `cash_limit`.\n## Scope\n| cash_limit | manual |\n## Note\nCashLimit is set."
        new = old.replace("Keep `cash_limit`.", "See policy.")
        found = related_statements(old, new, aliases=[["cash_limit", "CashLimit"]])
        self.assertEqual(found["cash_limit"], [(4, "## Scope"), (6, "## Note")])

    def test_table_and_unlinked_warning(self):
        old = "## Legacy\n> Check refund_mode.\n## Quick start\n| refund_mode | automatic |"
        self.assertEqual([2, 4, 5], [n for n, _ in related_statements(
            old, old + "\nRemove refund_mode before confirming.")["refund_mode"]])

    def test_bad_pin_and_wrong_provider(self):
        doc = source("api", "hello")
        for patch in [dict(raw="bad"), dict(url="https://merchant.example/api"), dict(chapter="")]:
            with self.assertRaises(ValueError):
                replace(doc, **patch)
        with self.assertRaises(ValueError):
            decision_findings("test", [doc, doc])

    def test_distinct_variants_cannot_complete_each_other(self):
        line = "- Disputes: No"
        parts = ["✓ Full disputes\n✓ Partial disputes", "Wero disputes vary by bank."]
        a = source("payments/wero?variant=one", parts[0])
        b = source("payments/wero?variant=two", parts[1], "y")
        self.assertFalse(decision_findings(line, [a, b]))
        self.assertFalse(decision_findings(line, [source("payments/other", "\n".join(parts))]))
        result, = decision_findings(line, [source("payments/wero", "\n".join(parts))])
        self.assertEqual(result["evidence"], {"x": [2, 3, 4]})

    def test_lifecycle_row_requires_own_qualification(self):
        doc = source("billing/subscriptions/build-subscriptions",
                     "For delayed methods fulfill only when payment is successful.")
        topic = ("## Overview\nActive when processing, but can fail.\n"
                 "## Webhooks\n| Use entitlements to grant paid access |\n"
                 "## Extensions\nEntitlements grant paid features after delayed payment success.")
        flag, = decision_findings(topic, [doc])
        self.assertEqual((4, [2]), (flag["line"], flag["related_lines"]))
        self.assertEqual([], decision_findings(topic.replace("access |", "access after delayed success |"), [doc]))

    def test_detail_must_exist_in_named_section(self):
        doc = source("payments/checkout/pricing-table", "## X\nintro\n## Y\ntest+location")
        for anchor in ("raw/item#X", "entry#Current", "raw/item|lines 1–3", "raw/item|lines 2–9",
                       "raw/item|see here]] [[other|lines 4–5"):
            self.assertTrue(decision_findings(f"test+location [[{anchor}]]", [doc]))
        for anchor in ("raw/item#Y", "raw/item|lines 4–5"):
            self.assertFalse(decision_findings(f"test+location [[{anchor}]]", [doc]))
        valid = replace(doc, chapter="## Current\nUse test+location in this session.")
        self.assertFalse(decision_findings("test+location [[entry#Current]]", [valid]))

    def test_clause_requires_evidence(self):
        bad = "Intent creation from 2023-08-16. Omit both settings."
        doc = source("payments/payment-methods/dynamic-payment-methods",
                     "Omit unless configuring allow_redirects.\nallow_redirects=never permits no return URL.")
        self.assertEqual("redirect_policy", decision_findings(bad, [doc])[0]["rule"])
        self.assertFalse(decision_findings(bad, []))


class DispatchTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.pool = CallPool(Path(self.tmp.name), 2, 1)
        self.queue = ReadyReviews()
        h = "a" * 64
        self.data = dict(group="A", attempt=2, expected=["x", "y"], approved={"x": h, "y": h},
                         outputs={"topic": h}, previous=h, rules=h, baselines={"topic": h},
                         evidence={"x": h, "y": h}, audits=h, routes=h, dispositions=h,
                         verified=True, limit=3)
        self.a = revision(**self.data)
        self.b = replace(self.a, group="B", key="c"*64, destinations=frozenset(["other"]))
        self.state = {"A": self.a, "B": self.b}

    def test_missing_approval_and_attempt_limit(self):
        for extra in [dict(attempt=4), dict(expected=["y", "x"]), dict(audits=""),
                      dict(evidence={}), dict(verified=False), dict(baselines={}), dict(outputs={})]:
            with self.assertRaises(ValueError):
                revision(**{**self.data, **extra})

    def test_dispatch_without_waiting_for_unrelated_correction(self):
        self.queue.submit(self.a)
        item, lease = self.queue.take(self.pool, self.state.get)
        self.assertEqual(item, self.a)
        self.queue.submit(self.b)
        item2, lease2 = self.queue.take(self.pool, self.state.get)
        self.assertEqual(item2, self.b)
        self.assertIsNone(self.pool.try_acquire())
        lease.close()
        lease2.close()
        self.assertTrue(self.queue.finish(item, self.state.get))
        with self.assertRaises(ValueError):
            self.queue.submit(item)

    def test_shared_destination_and_hold(self):
        self.queue.submit(self.a)
        a, first = self.queue.take(self.pool, self.state.get)
        self.state["B"] = replace(self.b, destinations=self.a.destinations)
        self.queue.submit(self.state["B"])
        self.assertIsNone(self.queue.take(self.pool, self.state.get))
        first.close()
        self.queue.finish(a, self.state.get)
        self.pool.pause()
        self.assertIsNone(self.queue.take(self.pool, self.state.get))

    def test_drain_then_use_fallback(self):
        self.queue.submit(self.a)
        self.queue.submit(self.b)
        self.assertIsNone(self.queue.take(self.pool, self.state.get, blocked=True))
        item, lease = self.queue.take(self.pool, self.state.get)
        self.pool.reduce()
        self.assertIsNone(self.queue.take(self.pool, self.state.get))
        lease.close()
        self.queue.finish(item, self.state.get)
        item, lease = self.queue.take(self.pool, self.state.get)
        self.assertEqual(item, self.b)
        lease.close()

    def test_invalidated_before_or_during_execution(self):
        self.queue.submit(self.a)
        self.queue.submit(self.b)
        self.state["A"] = revision(**{**self.data, "dispositions": "b"*64})
        item, lease = self.queue.take(self.pool, self.state.get)
        self.assertEqual(item, self.b)
        self.queue.withdraw("B")
        lease.close()
        self.assertFalse(self.queue.finish(item, self.state.get))
        with self.assertRaises(ValueError):
            self.queue.submit(self.a)

    def test_failed_revalidation_releases_slot(self):
        self.queue.submit(self.a)
        self.pool.reduce()
        with self.assertRaises(KeyError):
            self.queue.take(self.pool, {}.__getitem__)
        lease = self.pool.try_acquire()
        self.assertIsNotNone(lease)
        lease.close()

"""Synthetic examples are deliberately distinct from the historical merge findings."""

from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from stripe_ingest_coordinator import ConflictIndex, routing_allowance, _claims


class SchedulingTests(unittest.TestCase):
    def allowance(self, running=2, busy=5, pending=3, queued=0, audits=3, cap=10, hold=False):
        return routing_allowance(limit=cap, reviewing=running, active=busy, unfinished=pending,
                                 queued=queued, audit_slots=audits, hold=hold)

    def test_queue_then_use_surplus_only(self):
        self.assertEqual(self.allowance(queued=1), 0)
        self.assertEqual(self.allowance(), 5)
        self.assertEqual(self.allowance(pending=7), 1)
        self.assertEqual(self.allowance(running=1, busy=9, pending=12, queued=4), 1)

    def test_preserve_audit_slots(self):
        self.assertEqual(self.allowance(busy=2, pending=0), 5)
        self.assertEqual(self.allowance(busy=2, pending=0, audits=0), 8)
        self.assertEqual(self.allowance(audits=10), 0)

    def test_fallback_drain_and_hold(self):
        self.assertEqual(self.allowance(cap=8), 3)
        self.assertEqual(self.allowance(cap=8, busy=9), 0)
        self.assertEqual(self.allowance(cap=8, busy=8), 0)
        self.assertEqual(self.allowance(hold=True), 0)
        with self.assertRaises(ValueError):
            self.allowance(busy=1)


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        gen = ROOT / "tracking/ingest/stripe/stripe-campaign-46/source-generation"
        self.order = json.loads((gen / "manifest.json").read_bytes())["jobs"][0]
        saved = json.loads((gen / "attempts" / (self.order["job_id"] + ".json")).read_bytes())
        self.attempt = saved["attempts"][str(saved["accepted"])]
        self.raw = (ROOT / self.order["raw_path"]).read_text()
        self.index = ConflictIndex("pinned")

    def test_drift_removes_old_evidence(self):
        self.index.add(self.order, self.attempt, self.raw)
        self.assertIn(self.order["job_id"], self.index.sources)
        with self.assertRaisesRegex(ValueError, "drift"):
            self.index.add(self.order, self.attempt, self.raw + "x")
        self.assertFalse(self.index.sources)
        with self.assertRaisesRegex(ValueError, "drift"):
            self.index.add(dict(self.order, target="other.md"), self.attempt, self.raw)

    def test_independent_review_required(self):
        for key, value in (("review_scope", "partial"), ("verdict", "changes_requested")):
            attempt = deepcopy(self.attempt)
            attempt["reviewer"]["result"][key] = value
            with self.assertRaises(ValueError):
                self.index.add(self.order, attempt, self.raw)
        review = self.attempt["reviewer"]["call"]
        review["session_sha256"] = self.attempt["worker"]["call"]["session_sha256"]
        with self.assertRaises(ValueError):
            self.index.add(self.order, self.attempt, self.raw)

    def test_different_amounts_and_reason_names(self):
        details = ("Eligible under 400 GBP (L6).\nAvailable at most 400 GBP (L12).\n"
                   "Code `held_back` indicated a pending check (L15).\n"
                   "`held_back` could mean either lateness or a failed check (L31).")
        self.assertEqual([(kind, value, side) for kind, value, side, *_ in _claims(
            {"details": details}, "")], [
                ("threshold", "400 GBP", "exclusive"), ("threshold", "400 GBP", "inclusive"),
                ("diagnosis", "held_back", "single"), ("diagnosis", "held_back", "alternatives")])

    def test_country_scope_and_no_hardware(self):
        raw = ("- DE\\*\nCountries marked with an asterisk support only Tap to Pay.\n"
               "| DE | - Tap to Pay on Android |\n| CH | - Stripe Reader Q900 |\n"
               "Q900 is generally available in Germany, in public preview in Spain.")
        self.assertEqual([(k, s) for k, s, *_ in _claims({"details": ""}, raw)], [
            ("reader access", "DE"), ("reader access", "CH"), ("availability", "Q900 / Germany")])

    def test_counterexamples_avoid_same_source_or_same_scope(self):
        a, b = ("availability", "T300 / Spain", "generally available"), ("availability", "T300 / Spain", "in public preview")
        self.index.sources["one"] = {a: {"job": "one", "side": a[-1]}, b: {"job": "one", "side": b[-1]}}
        self.assertEqual(self.index.candidates(), [])
        del self.index.sources["one"][b]
        self.index.sources["two"] = {a: {"job": "two", "side": a[-1]}}
        self.assertEqual(self.index.candidates(), [])
        self.index.sources["two"] = {b: {"job": "two", "side": b[-1]}}
        self.assertEqual(len(self.index.candidates()), 1)
        self.index.invalidate("one")
        self.assertEqual(self.index.candidates(), [])

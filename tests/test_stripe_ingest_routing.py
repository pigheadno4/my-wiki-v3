import hashlib
from pathlib import Path
import tempfile
import unittest

from scripts.stripe_ingest_routing import candidates, retry_action, subject


class StripeRoutingTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / "raw").mkdir()
        (self.root / "wiki/sources").mkdir(parents=True)
        self.url = "https://docs.stripe.com/keys"
        self.proposal = {"a": {"disposition": "source_required", "concept": "stripe-api-tokens",
                               "target": "new"}}

    def capture(self, name, url, title="New", body="", date="2026-11-07"):
        path = f"raw/stripe-{name}.md"
        data = f"<!-- Source URL: {url} -->\n<!-- Fetched: {date} -->\n# {title}\n{body}".encode()
        (self.root / path).write_bytes(data)
        return {"job_id": "a", "raw_path": path, "raw_sha256": hashlib.sha256(data).hexdigest(),
                "canonical_url": url}

    def owner(self, name):
        (self.root / f"wiki/sources/source-stripe-{name}.md").write_text(
            '---\ntype: source\nraw_files:\n  - "stripe-old.md"\n---\n'
            '## Related raw API references\n- [[raw/stripe-nav]]\n')

    def test_subject_and_retry_owner(self):
        for path in ["/keys", "/keys-best-practices", "/keys/managed-api-keys"]:
            self.assertEqual(subject("https://docs.stripe.com" + path), "stripe-api-keys")
        self.assertEqual(subject("https://docs.stripe.com/partners/apps"), "stripe-partners")
        self.assertIsNone(subject("https://docs.stripe.com/js/tokens"))
        self.assertIsNone(subject("https://docs.stripe.com/partnerships"))
        self.assertIsNone(subject("https://example.org/keys"))
        self.assertEqual(retry_action(rejected_fields=["summary", "tag"]), "return_to_coordinator")
        self.assertEqual(retry_action(rejected_fields=["summary"]), "correct_content")
        self.assertEqual(retry_action(rejected_fields=["target"], evidence_changed=True), "recheck_identity")

    def test_variants_kept_exact_multiple_owners_and_navigation_ignored(self):
        old = self.url + "?platform=android"
        current = self.url + "?platform=ios"
        self.capture("old", old)
        self.capture("nav", current)
        self.owner("alpha")
        self.owner("beta")
        report = candidates(self.root, [self.capture("new", current)], self.proposal)["a"]
        self.assertTrue(report["check_concept"])
        match, = report["matches"]
        self.assertEqual(len(match["source_baselines"]), 2)
        self.assertTrue(match["query_variant"])
        self.assertEqual((match["prior_url"], match["canonical_url"]), (old, current))
        self.assertFalse(match["same_url"])
        self.assertEqual(self.proposal["a"]["target"], "new")

    def test_changed_heading_future_snapshot_and_exact_url(self):
        text = " ".join(map(str, range(100)))
        new = self.capture("new", self.url, body=text)
        self.owner("a")
        self.capture("old", self.url + "/other", "Old", text, "2026-10-15")
        self.assertGreater(candidates(self.root, [new], self.proposal)["a"]["matches"][0]["similarity"], .9)
        self.capture("old", self.url, "Older")
        self.assertTrue(candidates(self.root, [new], self.proposal)["a"]["matches"][0]["same_url"])
        self.capture("old", self.url, "Older", text, "2027-01-01")
        self.assertFalse(candidates(self.root, [new], self.proposal)["a"]["matches"])

    def test_missing_topic_and_raw_only(self):
        new = self.capture("new", self.url)
        self.proposal["a"]["concept"] = "stripe-api-keys"
        self.assertTrue(candidates(self.root, [new], self.proposal)["a"]["check_concept"])
        path = self.root / "wiki/concepts/stripe-api-keys.md"
        path.parent.mkdir()
        path.touch()
        self.assertFalse(candidates(self.root, [new], self.proposal)["a"]["check_concept"])
        self.proposal["a"]["disposition"] = "raw_reference"
        self.assertEqual(candidates(self.root, [new], self.proposal), {})

    def test_drift_duplicate_and_incomplete_input(self):
        new = self.capture("new", self.url)
        for bad in [[new, new], [], [dict(new, canonical_url=self.url + "?platform=web")],
                    [dict(new, raw_sha256="invalid")]]:
            with self.assertRaises(ValueError):
                candidates(self.root, bad, self.proposal)

"""Routing signals cannot issue approvals, cross variants or bypass a review."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from stripe_routing_evidence import digest, prepare, prioritize, recheck  # noqa: E402


class Routing(unittest.TestCase):
    def setUp(self):
        self.url = "https://docs.stripe.com/sample"
        self.path = "raw/stripe-sample-2026-12-29.md"
        self.owner = "wiki/sources/source-stripe-older.md"
        self.raw = "raw/stripe-sample-older-2026-11-07.md"
        self.topic = "[[source-stripe-older]] — Whole-array line-item changes"
        self.files = {
            self.owner: ('---\ntype: source\ncanonical_url: "' + self.url + '/older"\nraw_files:\n'
                         '  - "' + self.raw[4:] + '"\ntags: [stripe]\n---\n\n## Raw Sources\n'
                         '- [[' + self.raw[:-3] + '|earlier]]\n'),
            self.raw: ("<!-- Source URL: " + self.url + "/older -->\n<!-- Fetched: 2026-11-07 -->\n"
                       "Send the entire array of line items.\nTo remove a line item, omit its ID.\n"),
        }
        self.landing = ("[Setup (preview)](" + self.url + "/older.md#go)\n"
                        "| [Options](" + self.url + "/options.md) | standard or custom reasons |")
        self.write = "stripe.checkout.sessions.update(id, {\n  line_items: [\n   item\n  ]\n});"

    def args(self, body, classify=True):
        current = "<!-- Source URL: " + self.url + " -->\n<!-- Fetched: 2026-12-29 -->\n" + body
        self.files[self.path] = current
        order = dict(id="job", raw_path=self.path, raw_sha256=digest(current),
                     canonical_url=self.url, concept_path="wiki/concepts/stripe-sample.md")
        return order, classify, self.topic, digest(self.topic), self.files.get

    def test_overview_keeps_complete_owner_and_exact_rows(self):
        p = prepare(*self.args(self.landing))
        self.assertEqual(p["coverage"][self.owner]["full"], self.files[self.owner])
        self.assertEqual(set(p["overview"]), {"3", "4"})
        self.assertNotIn("disposition", p)
        self.assertIsNone(prepare(*self.args(self.landing, False)))

    def test_query_variants_are_distinct_and_do_not_multiply_child_count(self):
        other = self.landing.replace("older.md", "older.md?platform=ios")
        self.assertFalse(prepare(*self.args(other))["coverage"])
        self.assertIsNone(prepare(*self.args(other.replace("options.md", "older.md?platform=web"))))

    def test_navigation_only_and_external_links(self):
        self.assertIsNone(prepare(*self.args(self.landing.replace(" (preview)", "").split("|")[0])))
        self.assertIsNone(prepare(*self.args(self.landing.replace(".com/", ".com.example.org/"))))
        self.assertIsNone(prepare(*self.args(self.landing.replace(" (preview)", "").replace("standard or custom", "more"))))

    def test_creation_and_retrieval_do_not_trigger_update(self):
        for verb in ("create", "retrieve"):
            self.assertIsNone(prepare(*self.args(self.write.replace("update", verb))))
        self.assertIsNone(prepare(*self.args(self.write.replace("line_items", "metadata"))))

    def test_pinned_update_has_exact_numbered_witness(self):
        p = prepare(*self.args(self.write))
        r = p["references"][self.owner]
        self.assertEqual(r["digest"], digest(self.files[self.raw]))
        self.assertEqual(r["lines"]["4"], self.files[self.raw].splitlines()[3])

    def test_dated_alias_requires_matching_heading_path_and_month(self):
        heading = "November 2026 · sample/older"
        self.topic = self.topic.replace("]]", "#" + heading + "]]")
        base = self.files[self.owner].replace("/older\"", "/renamed\"")
        self.files[self.owner] = base
        self.assertTrue(prepare(*self.args(self.write))["pending"])
        self.files[self.owner] = base + "\n## " + heading + "\n"
        self.assertIn(self.owner, prepare(*self.args(self.write))["references"])
        self.files[self.raw] = self.files[self.raw].replace("/older ", "/older?country=CA ")
        self.assertFalse(prepare(*self.args(self.write))["references"])
        self.files[self.raw] = self.files[self.raw].replace("?country=CA", "")
        self.topic = self.topic.replace("November", "May")
        self.files[self.owner] = self.files[self.owner].replace("November", "May")
        self.assertFalse(prepare(*self.args(self.write))["references"])

    def test_raw_attachment_must_be_factual_and_available(self):
        original = self.files[self.owner]
        for altered in (original.replace("Raw Sources", "Related raw API references"),
                        original.replace("|earlier]]", "|earlier]] — navigation only"),
                        original.replace("raw_files:", "navigation:"), None):
            self.files[self.owner] = altered
            packet = prepare(*self.args(self.write))
            self.assertTrue(packet["pending"])
            self.assertFalse(packet["references"])
        self.files[self.owner] = original
        del self.files[self.raw]
        self.assertFalse(prepare(*self.args(self.write))["references"])

    def test_duplicate_attachment_cannot_be_chosen_silently(self):
        other = self.raw.replace("older", "copy")
        self.files[other] = self.files[self.raw]
        self.files[self.owner] = self.files[self.owner].replace(
            "raw_files:\n", 'raw_files:\n  - "' + other[4:] + '"\n') + "- [[" + other[:-3] + "]]\n"
        self.assertFalse(prepare(*self.args(self.write))["references"])

    def test_changed_topic_owner_raw_or_packet_invalidates_preparation(self):
        args = self.args(self.write)
        packet = prepare(*args)
        self.assertTrue(recheck(packet, *args))
        for path in (self.raw, self.owner, self.path):
            old = self.files[path]
            self.files[path] += "\nmore"
            with self.assertRaises(ValueError):
                recheck(packet, *args)
            self.files[path] = old
        with self.assertRaises(ValueError):
            recheck(packet, args[0], True, self.topic + " ", *args[3:])
        packet["references"].clear()
        with self.assertRaises(ValueError):
            recheck(packet, *args)

    def test_queue_preserves_audits_holds_direct_jobs_and_ties(self):
        order = ["audit", "x", "direct", "y", "job"]
        packets = {"job": prepare(*self.args(self.landing))}
        self.assertEqual(prioritize(order, ["x", "y", "job", "audit"], ["audit"], packets),
                         ["audit", "job", "direct", "x", "y"])
        for bad in (["unknown"], ["x", "missing"]):
            with self.assertRaises(ValueError):
                prioritize(order, bad, [], packets)
        with self.assertRaises(ValueError):
            prioritize(order, ["x"], [], {"x": packets["job"]})


if __name__ == "__main__":
    unittest.main()

import unittest
from types import SimpleNamespace

from scripts.adyen_captions import Captions
from scripts.adyen_routes import RouteError, digest, resolve_routes
from scripts.adyen_priority import ContributorQueue


def context(raw, old=("Guide",), previous=""):
    targets, views = [], {}
    for i, text in enumerate(old):
        page = f"## Sources\nAbove\n- [[source-shop]] — {text}\nBelow\n## Next\nOther"
        name = f"concept-{i}.md"
        views[name] = page.splitlines()
        targets.append(resolve_routes(name, page, digest(page), ["source-shop.md"])["source-shop.md"])
    evidence = SimpleNamespace(lines=raw.splitlines(), previous_lines=previous.splitlines())
    return Captions(evidence, targets, views)


def edit(text, i=0):
    return dict(target_path=f"concept-{i}.md", update_kind="reciprocal_source_link",
                anchor="## Sources", proposed_markdown="- [[source-shop]] — date · " + text)


class CaptionsTest(unittest.TestCase):
    def test_actor_object_stage_and_channel(self):
        for evidence, label, wrong, right in [
            ("Staff select a button to start.", "start_actor", "Terminal-initiated staff interaction",
             "Staff initiate payment on the terminal"),
            ("Request payment methods for a merchant account", "request_object",
             "Requests for merchant accounts", "Request payment methods for merchant accounts"),
            ("When a shopper has responded the terminal sends the request with a tip", "tip_sequence",
             "Tips during authorization", "Tips before authorization"),
            ("Close a store using the API", "close_object", "Permanent API closure", "Store closure via API"),
            ("Adyen settles a settlement batch after its sales day ends and the settlement delay passes.",
             "batch_availability", "Capture sets availability", "Capture sets the batch assignment"),
        ]:
            with self.subTest(label=label):
                c = context(evidence, previous="Preamble\n" + evidence)
                risky = c.packet([edit(wrong)], caption=wrong)
                self.assertEqual([label], [h["rule"] for h in c.review(risky, right)])
                self.assertEqual((1, 2), (c.hints()[0]["current_line"], c.hints()[0]["previous_line"]))
                self.assertEqual([], c.review(c.packet([edit(right)]), ""))
                self.assertEqual([], context("Other topic").review(context("Other topic").packet([edit(wrong)]), ""))

    def test_secondary_evidence_and_context(self):
        c = context("## Adobe Commerce\n## NetSuite", ("Adobe Commerce", "NetSuite"))
        text = "Adobe Commerce migrations"
        packet = c.packet([edit(text, 1), edit(text)], caption=text)
        self.assertEqual([2, 4], [r["line"] for r in packet[0]["around"]])
        self.assertEqual(["concept-1.md"], [h["target"] for h in c.review(packet, "Includes NetSuite")])
        self.assertEqual([], c.review(c.packet([edit("Adobe Commerce and NetSuite", i) for i in (0, 1)]), ""))

    def test_source_and_audit_reject_incomplete_or_changed_packet(self):
        c = context("", ("a", "b"))
        a, b = edit("scope"), edit("scope", 1)
        for edits in ([a], [a, a], [a, b, b], [a, dict(b, anchor="## Related")], [a, edit("another", 1)]):
            with self.assertRaises(RouteError):
                c.packet(edits, caption="scope")
        packet = c.packet([a, b])
        with self.assertRaises(RouteError):
            c.review(packet[:1], "")
        packet[0]["prior"]["heading"] = "## Other"
        with self.assertRaises(RouteError):
            c.review(packet, "")
        with self.assertRaises(RouteError):
            c.review(c.packet([a, b])[::-1], "")

    def test_missing_locator_needs_same_source(self):
        c = context("## Release 4.0.2\n### Fixed\nWe fixed the error in v4.0.1.",
                    ("v4.0.1 error marked fixed in v4.0.2.",))
        row = edit("Plugin fixes")["proposed_markdown"]
        other = "4.0.1 issue and 4.0.2 fix. [[other]]"
        self.assertEqual("release_locator", c.shared("concept-0.md", row, [row, other])[0]["rule"])
        self.assertEqual([], c.shared("concept-0.md", row, [row, other.replace("other", "source-shop")]))
        for lines in ([], [row, row]):
            with self.assertRaises(RouteError):
                c.shared("concept-0.md", row, lines)

    def test_wrong_product_version_scope(self):
        c = context("## Release 4.0.2\n## Unrelated 5.0.0\nFixed v4.0.1.",
                    ("v4.0.1 error fixed in v4.0.2.",))
        self.assertFalse(c.fixes)


class PriorityTest(unittest.TestCase):
    def setUp(self):
        self.sizes = {str(i): 100-i for i in range(16)}
        self.pages = {"A": ["0", "1", "10", "11"], "B": ["2", "3", "12", "13"]}

    def test_rotate_and_bound_priority_burst(self):
        q = ContributorQueue(self.sizes, self.pages, limit=4)
        records = [q.take(q.pending) for _ in self.sizes]
        self.assertEqual(["0", "1", "2", "3", "10", "12", "4", "11", "13", "5"],
                         [k for k, _ in records[:10]])
        self.assertEqual(set(self.sizes), {k for k, _ in records})
        self.assertIsNone(q.take(self.sizes))

    def test_blocked_member_and_recovery(self):
        q = ContributorQueue(self.sizes, self.pages, limit=4, opened=list("0123"))
        self.assertIsNone(q.take(set()))
        self.assertEqual(("4", ()), q.take(q.pending))
        self.assertEqual(("12", ("B",)), q.take(q.pending - {"10"}))
        self.assertEqual(("5", ()), q.take(q.pending - {"10", "13"}))

    def test_invalid_graph_and_no_shared_pages(self):
        for bad in (["0", "0"], ["unknown"], []):
            with self.assertRaises(ValueError):
                ContributorQueue(self.sizes, {"bad": bad}, limit=8)
        q = ContributorQueue(dict.fromkeys(self.sizes, 1), {}, limit=8)
        self.assertEqual(list(self.sizes), [q.take(self.sizes)[0] for _ in self.sizes])

    def test_secondary_destinations_share_one_admission(self):
        self.pages["B"][-2] = "10"
        q = ContributorQueue(self.sizes, self.pages, limit=4)
        for _ in range(4):
            q.take(q.pending)
        self.assertEqual(("10", ("A", "B")), q.take(q.pending))
        self.assertNotIn("10", set.union(*q.remaining.values()))

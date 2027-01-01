import unittest
from dataclasses import replace
from types import SimpleNamespace

from scripts.adyen_actors import ActorChecks, shared_actors
from scripts.adyen_preparation import Proposal, Scope, digest, encode, prepare
from scripts.adyen_routes import resolve_routes


AUTH = "| - networkProcessingMode | auth | If automatic capture is off, you must manually capture the funds. |"
REFUND = "| enableUnreferencedRefunds | You're fully liable for losses from fraudulent or duplicate refunds. |"
TIP = "| skipTipConfirmationOnTerminal | Only if your own app that handles tipping is installed. |"
EMAIL = "| supportEmail | Your customer support email address, used by Afterpay. Use one you monitor. |"


def checks(current, previous=""):
    return ActorChecks(SimpleNamespace(lines=current.splitlines(), previous_lines=previous.splitlines()))


class ActorTest(unittest.TestCase):
    def test_evidence_is_exact_and_keeps_sibling_locators(self):
        obj = checks("intro\n" + AUTH + "\n" + AUTH, AUTH)
        cue = obj.hints()["capture_actor"]
        self.assertEqual(cue["current"], [dict(line=n, sha256=digest(AUTH)) for n in (2, 3)])
        self.assertEqual(cue["previous"][0]["line"], 1)
        self.assertFalse(checks("GET /merchants/{id}", AUTH).hints())
        self.assertFalse(checks(AUTH.replace("you must", "the merchant must")).hints())

    def test_independent_summary_and_answer_fields(self):
        wrong = "The caller must manually capture funds."
        obj = checks(AUTH)
        neutral = "Manual capture is required unless automatic capture is configured."
        w = dict(overview=wrong, details=neutral, change="Manual capture by the merchant.",
                 caption=neutral, answers=[neutral, "Auth requires the platform to capture manually."])
        self.assertEqual([h["field"] for h in obj.draft(w)], ["overview", "change", "answer_2"])
        w.update(overview=neutral, change=neutral, answers=[wrong, neutral], caption=wrong)
        self.assertEqual([h["field"] for h in obj.draft(w)], ["caption", "answer_1"])

    def test_qualified_and_unrelated_statements(self):
        obj = checks("\n".join([AUTH, REFUND, EMAIL, TIP]))
        fields = ["Whether the merchant must capture manually is unspecified.",
                  "This operation does not establish that the merchant must capture manually.",
                  "The merchant is fully liable for unrelated equipment damage.",
                  "The merchant is fully liable for fraudulent or duplicate ticket sales.",
                  "Another provider uses the merchant's support email.",
                  "The old wiki incorrectly said merchants bear full losses from unreferenced refunds.",
                  "You are fully liable for losses from fraudulent or duplicate unreferenced refunds.",
                  "The warning does not allocate liability between merchant and platform.",
                  "Use your own tipping app installed on the same terminal.",
                  "Use a real customer support address you monitor for Afterpay.",
                  "The merchant account has a PayPal capture setting."]
        self.assertFalse(obj.review(dict(enumerate(fields))))

    def test_positive_risks_and_split_fields(self):
        obj = checks("\n".join([REFUND, EMAIL, TIP]))
        for text, name in [
            ("The merchant’s own tipping app is required.", "tip_owner"),
            ("Use the caller's app that handles tipping.", "tip_owner"),
            ("Merchants bear full losses from fraudulent or duplicate unreferenced refunds.", "refund_actor"),
            ("Full merchant liability for unreferenced refunds.", "refund_actor"),
            ("Afterpay directs merchants to use a monitored support address.", "support_actor")]:
            with self.subTest(text=text):
                self.assertEqual([h["rule"] for h in obj.review({"details": text})], [name])
        other = checks("| supportEmail | The email address of merchant support. |")
        self.assertFalse(other.review({"answer_2": "Use the merchant’s support address."}))

    def test_combined_citation_scope_and_removals(self):
        actors = {"a": checks(AUTH), "b": checks(REFUND)}
        diff = "-The merchant must capture manually. [[a]]\n+The merchant must capture manually. [[b]]"
        self.assertFalse(shared_actors(actors, diff))
        separated = "+The merchant must capture manually.\n@@ -44 +45 @@\n+Another claim. [[a]]"
        self.assertFalse(shared_actors(actors, separated))
        hits = shared_actors(actors, diff.replace("[[b]]", "[[a]]"))
        self.assertEqual([(h["owner"], h["field"]) for h in hits], [("a", "combined")])


class PreparationTest(unittest.TestCase):
    def setUp(self):
        self.base = "## Sources\n- [[b]] old\n- [[a]] old\n"
        self.scope = Scope("p.md", digest(self.base), ("a", "b"), "controls", "dependencies")
        self.queue = Proposal(self.scope)
        self.a, self.b = self.build("a"), self.build("b")
        self.live = {"b": self.b.pin, "a": self.a.pin}

    def build(self, k, **options):
        raw, previous = "# Current\nNew chapter", "# Prior\nOld chapter"
        path = k + ".md"
        route = resolve_routes("p.md", self.base, digest(self.base), [path])[path]
        edit = dict(update_kind="reciprocal_source_link", anchor=route.heading, target_path="p.md",
                    proposed_markdown=f"- [[{k}]] new", warnings=["dated change"])
        job = dict(job_id=k, source_target=path, raw_sha256=digest(raw), previous_sha256=digest(previous),
                   raw_path="new", previous_path="old", route_pins=[route.packet()], questions=["Q1", "Q2"])
        answers = [dict(question=q, answer="answer") for q in job["questions"]]
        receipt = dict(job_id=k, attempt=1, source_page="new\n## Historical snapshot\nold",
                       suggestions=dict(concepts=[edit]), quotes=[dict(location="line 2", text="New chapter")],
                       raw_sha256=job["raw_sha256"], raw_path="new")
        review = dict(job_id=k, verdict=options.get("verdict", "approved"), required_changes=[],
                      review_scope=options.get("review_scope", "full"), attempt=1)
        decision = dict(job_id=k, attempt=1, state="approved", source_target=path, raw_sha256=job["raw_sha256"],
                        receipt_sha256=digest(encode(receipt)), review_sha256=digest(encode(review)),
                        candidate_sha256=digest(receipt["source_page"]), pair_sha256=digest(encode(answers)))
        if options.get("tamper"):
            answers[1]["answer"] = "changed"
        return prepare(self.scope, job, decision, route, receipt, review, answers,
                       options.get("edit", edit), (raw, previous), complete=False)

    def test_out_of_order_is_manifest_order_only_when_complete(self):
        self.queue.stage(self.b)
        self.assertEqual(self.queue.preview(self.scope, self.b.pin)["warnings"], ["dated change"])
        with self.assertRaises(ValueError):
            self.queue.finish(self.scope, self.live)
        self.queue.stage(self.a)
        packet = self.queue.finish(self.scope, self.live)
        self.assertEqual([p["id"] for p in packet["evidence"]], ["a", "b"])
        self.assertNotIn("Historical snapshot", packet["evidence"][0]["chapter"])

    def test_reopening_invalidates_and_reapproval_replaces(self):
        self.queue.stage(self.a)
        self.queue.stage(self.b)
        revised = replace(self.a, pin=replace(self.a.pin, review="new"))
        with self.assertRaises(ValueError):
            self.queue.stage(revised)
        self.queue.discard("a")
        with self.assertRaises(ValueError):
            self.queue.preview(self.scope, self.a.pin)
        with self.assertRaises(ValueError):
            self.queue.finish(self.scope, self.live)
        self.queue.stage(self.a)
        with self.assertRaises(ValueError):
            self.queue.finish(self.scope, dict(self.live, a=revised.pin))

    def test_changed_or_partial_review(self):
        for options in [dict(verdict="changes_requested"), dict(review_scope="partial"),
                        dict(tamper=True), dict(edit={})]:
            with self.assertRaises(ValueError):
                self.build("a", **options)

    def test_fresh_bindings_and_context_required(self):
        self.queue.stage(self.a)
        self.queue.stage(self.b)
        for k in ("baseline", "controls", "dependencies", "target", "owners"):
            with self.assertRaises(ValueError):
                self.queue.finish(replace(self.scope, **{k: ("b","a") if k == "owners" else "x"}), self.live)
        for k in ("current", "previous", "receipt", "review", "route", "candidate", "answers"):
            with self.assertRaises(ValueError):
                self.queue.finish(self.scope, dict(self.live, a=replace(self.a.pin, **{k: "x"})))

    def test_required_expansion_checks_both_hashes(self):
        self.queue.stage(self.a)
        self.queue.stage(self.b)
        with self.assertRaises(ValueError):
            self.queue.finish(self.scope, self.live, require_complete=["b"])
        with self.assertRaises(ValueError):
            self.queue.expand("b", ("bad", "pair"))
        self.queue.expand("b", ("# Current\nNew chapter", "# Prior\nOld chapter"))
        packet = self.queue.finish(self.scope, self.live, require_complete=["b"])
        self.assertEqual(list(packet["complete"]), ["b"])
        self.assertIn("old\n1\t# Prior\n2\tOld chapter\nnew\n1\t# Current", packet["supplement"])

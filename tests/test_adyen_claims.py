import re
import unittest

from scripts.adyen_claims import SOURCE, CAPTIONS, SHARED
from scripts.adyen_refresh import RefreshEvidence, review_merge, review_draft, render_callout


def inspect(current, previous="", history="", **changes):
    text = current + "\nanother example\nthird line"
    draft = dict(overview="Overview", details="Details", answers=["Current", "Earlier"],
                 change="Comparison", caption="Guide",
                 quotes=[dict(line=n, text=t) for n, t in enumerate(text.splitlines()[:3], 1)])
    draft.update(changes)
    page = (draft["overview"] + "\n" + draft["details"] + "\n" + render_callout(draft["change"])
            + "\n## Historical snapshot\n" + history)
    return review_draft(RefreshEvidence(text, previous), draft, page, "")


class ClaimsTest(unittest.TestCase):
    def test_rule_fields_and_patterns(self):
        for r in SOURCE + CAPTIONS + SHARED:
            self.assertLessEqual(set(r.fields.split()),
                                 set("caption overview current answer_1 answer_2 history change merge".split()))
            self.assertTrue(r.question and r.anchor)
            re.compile(r.claim)
            re.compile(r.qualified)

    def test_metadata_is_not_a_guide_claim(self):
        cue = "track them by listening to webhooks"
        x = RefreshEvidence("---\ndescription: " + cue + "\n---\n# Bank")
        self.assertNotIn("claim_tracking_channel", x.hints())
        y = RefreshEvidence("# Bank\n" + cue)
        self.assertEqual(y.hints()["claim_tracking_channel"]["current_line"], 2)

    def test_check_retained_chapter_before_writing(self):
        raw = "Individuals who want to accept in-person payments."
        stale = "Individual users accepting in-person payments."
        key = "claim_onboarding_intent"
        self.assertNotIn(key, RefreshEvidence(raw).hints(stale))
        pair = RefreshEvidence(raw, "Details\n" + raw)
        self.assertNotIn(key, pair.hints("The previous guide"))
        self.assertEqual(pair.hints(stale)[key]["previous_line"], 2)
        for warning, found in [("This is unchanged.", True),
                               ("The old summary missed users who want to accept payments.", False)]:
            flags = inspect(raw, raw, stale, details=raw, change=warning)
            self.assertEqual(any(r["field"] == "history" for r in flags), found)

    def test_chapter_cannot_repair_an_answer(self):
        raw = "The count has to be provided and should be >= 1."
        bad = "Non-adhoc mandates require a count of at least one."
        for n in range(2):
            flags = inspect(raw, raw, answers=[bad if n == 0 else raw, "Earlier " + raw],
                            details=raw if not n else bad)
            self.assertEqual([x["field"] for x in flags if x["rule"] == "mandate_minimum"],
                             ["current" if n else "answer_1"])

    def test_session_action_cannot_clear_another_flow(self):
        raw = "If the shopper cancels the gift card payment in Drop-in, Drop-in cancels the order."
        flags = inspect(raw, answers=["The shopper cancels in Drop-in. The callback fires when the "
                                      "shopper cancels the gift-card transaction.", raw])
        self.assertIn("gift_order_trigger", {x["rule"] for x in flags})

    def test_application_or_account(self):
        flags = inspect("Deactivate a payout schedule applied to a balance account.", "Earlier",
                        answers=["Remove is an account deletion route.", "Earlier account deactivation."],
                        change="Earlier account deactivation instructions.")
        self.assertEqual({x["field"] for x in flags if x["rule"] == "applied_schedule"},
                         {"answer_1", "answer_2", "change"})

    def test_earlier_disappearance(self):
        new = "The payout schedule is disabled."
        earlier = "manuallySkippedByAdyen"
        stale = "The guide lists blocked schedules."
        self.assertTrue(any(x["rule"] == "blocked_object" for x in inspect(new, earlier, stale)))
        self.assertFalse(any(x["rule"] == "blocked_object" for x in inspect(new, new, stale)))

    def test_guide_or_wiki(self):
        raw = "Android Component\nSessions flow iOS Components integration"
        bad = "The guide covers setup and flags conflicting platform prerequisites."
        good = "The guide covers setup. The wiki flags conflicting platform prerequisites."
        self.assertIn("platform_attribution", {r["rule"] for r in inspect(raw, caption=bad)})
        self.assertNotIn("platform_attribution", {r["rule"] for r in inspect(raw, caption=good)})

    def test_caption_uses_its_own_evidence_and_new_row_only(self):
        evidence = {"source-a": RefreshEvidence("Track them by listening to webhooks."),
                    "source-b": RefreshEvidence("Another flow")}
        old = "Initiating and tracking transfers through the Transfers API."
        good = "Start transfers using the API. Track them with webhooks."
        for name, caption, expected in [("source-b", old, False), ("source-a", good, False),
                                        ("source-a", old, True)]:
            diff = f"-- [[source-a]] — {old}\n+- [[{name}]] — {caption}"
            flags = [x for x in review_merge(evidence, diff, "", [], set()) if x["rule"] == "tracking_channel"]
            self.assertEqual(bool(flags), expected)
            if expected:
                self.assertEqual(flags[0]["field"], "diff:2")
                self.assertEqual(flags[0]["evidence"][0][0]["contributor"], "source-a")

    def test_definition_is_checked_until_removed(self):
        ev = {"source-a": RefreshEvidence("In your payment request, you specify the split instructions.")}
        old = "A request without split instructions books all funds to one account."
        for diff, expected in [("+New refund rules", True), ("-" + old + "\n+Payment allocation rules", False)]:
            flags = review_merge(ev, diff, old, [], set(ev))
            self.assertEqual(any(f["rule"] == "allocation_request" for f in flags), expected)

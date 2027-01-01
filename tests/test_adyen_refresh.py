import re
import subprocess
import unittest
from unittest.mock import patch

from scripts import adyen_refresh as checks
from scripts.adyen_qualifiers import SOURCE, MERGE


def inspect(raw, first="No claim.", second="Earlier and current guidance.", change="Dated note.",
            previous="Earlier edition", history="", concept="", details="Details"):
    ev = checks.RefreshEvidence("One\nTwo\nThree\n" + raw, previous)
    draft = dict(overview="Overview", caption="Caption", details=details, answers=[first, second],
                 quotes=[dict(line=n, text=s) for n, s in enumerate(ev.lines[:3], 1)], change=change)
    page = f"Overview\n{details}\n{checks.render_callout(change)}\n## Historical snapshot\n{history}"
    return checks.review_draft(ev, draft, page, concept)


class RefreshTests(unittest.TestCase):
    def test_guards_are_unique_and_executable(self):
        rules = SOURCE + MERGE
        self.assertEqual(len(rules), len({g.rule for g in rules}))
        for g in rules:
            re.compile(g.claim)
            re.compile(g.unless)
            self.assertTrue(g.question)
        for g in SOURCE:
            self.assertLessEqual(set(g.fields.split()), {"answer_1", "answer_2", "details",
                                                        "overview", "current", "change", "caption"})

    def test_dates_are_checked_in_the_answer_itself(self):
        hits = inspect("<!-- Fetched: 2027-02-12 -->", second="February documents a new route.",
                       change="January differs from February.", previous="<!-- Fetched: 2027-01-02 -->")
        self.assertEqual([(f["rule"], f["current_line"], f["previous_line"]) for f in hits],
                         [("earlier_side", 4, 1)])

    def test_same_month_needs_disambiguation(self):
        hits = inspect("<!-- Fetched: 2027-01-12 -->", second="January changed the default.",
                       previous="<!-- Fetched: 2027-01-02 -->")
        self.assertEqual({f["rule"] for f in hits}, {"earlier_side", "current_side"})

    def test_only_current_for_new_source(self):
        self.assertFalse(inspect("The reference may be a purchase order number.", previous="",
                                 second="The purchase order remains an example."))

    def test_cannot_borrow_scope_from_another_field(self):
        question = "Cross-border transfers can use numberAndBic."
        flags = inspect("For EUR, GBP, USD supply numberAndBic.", first=question,
                        details="For EUR, GBP and USD use numberAndBic.")
        self.assertEqual([(x["field"], x["rule"]) for x in flags], [("answer_1", "cross_border_currency")])
        self.assertFalse(inspect("Other operation.", first=question))

    def test_sdk_exception_and_event_names(self):
        hits = inspect("SCA_UNAVAILABLE\nbalancePlatform.transfer.created",
                       first="The browser raises SCA_UNAVAILABLE. Listen for transfer.updated.")
        self.assertEqual({x["rule"] for x in hits}, {"sdk_error_origin", "event_namespace"})
        self.assertFalse(inspect("SCA_UNAVAILABLE\nbalancePlatform.transfer.created",
                                 first="The SDK raises SCA_UNAVAILABLE. Listen for balancePlatform.transfer.updated."))

    def test_old_warning_needs_resolution(self):
        flags = inspect("Ireland only", previous="Ireland only", history="Ireland and UK examples.")
        self.assertEqual(flags[0]["field"], "history")
        self.assertFalse(inspect("Ireland only", previous="Ireland only", history="Ireland and UK examples.",
                                 change="The earlier chapter incorrectly calls the Ireland requirement an example."))

    def test_conflict_needs_distinct_contributors(self):
        a = checks.RefreshEvidence("Return in full if it declines.")
        b = checks.RefreshEvidence("Return in full or in part.")
        diff = "+Buy-back requested. [[source-first]]"
        group = {"source-first": a, "source-second": b}
        hit, = checks.review_merge(group, diff, "", [], set())
        self.assertEqual(hit["rule"], "decline_amount")
        self.assertEqual(len(hit["evidence"]), 2)
        self.assertFalse(checks.review_merge(group, diff + "\n+The other guide allows all or part.", "", [], set()))
        self.assertFalse(checks.review_merge({"source-first": a}, diff, "", [], {"source-first"}))

    def test_definition_checked_even_if_unchanged(self):
        group = {"source-x": checks.RefreshEvidence("payout frequency and payout delay")}
        old = "The platform pays a batch after a fixed delay."
        hits = checks.review_merge(group, "+A new detail.", old, [], set(group))
        self.assertEqual(hits[0]["field"], "prior:1")
        self.assertFalse(checks.review_merge(group, "-" + old + "\n+Batch assignment follows the delay.",
                                             old, [], set(group)))

    def test_missing_packet_is_independent_of_wording(self):
        group = {"source-x": checks.RefreshEvidence("Today", "Before")}
        self.assertEqual(checks.review_merge(group, "+Same", "", [], set())[0]["rule"], "complete_pair")
        self.assertFalse(checks.review_merge(group, "+Same", "", [], set(group)))
        with self.assertRaises(ValueError):
            checks.review_merge(group, "+Same", "", [], {"source-other"})
        self.assertNotEqual(checks.numbered_digest([("old", ["a"]), ("new", ["b"])]),
                            checks.numbered_digest([("new", ["b"]), ("old", ["a"])]))

    def test_render_exact_text_and_no_blank_space(self):
        self.assertEqual(checks.render_callout("Conflict\n\n`>`\n> example"),
                         "> [!warning] Contradiction\n> Conflict\n>\n> `>`\n> > example")
        for text in ("", " \n", "text  \nnext", "text\n \nnext"):
            with self.assertRaises(ValueError):
                checks.render_callout(text)

    @patch("scripts.adyen_refresh.shutil.which", return_value="/test/codex")
    @patch("scripts.adyen_refresh.subprocess.run")
    def test_startup_uses_only_local_commands(self, run, _which):
        run.side_effect = [subprocess.CompletedProcess([], 0, s, "") for s in (
            "version", "plugins stable false\napps stable false\nmemories stable false",
            "--no-subagents --sandbox read-only --json")]
        profile = checks.check_startup()
        self.assertEqual(run.call_count, 3)
        self.assertEqual(run.call_args.args[0], [*profile["command"], "--help"])
        self.assertEqual(profile["command"].count("--disable"), 3)
        self.assertTrue(all(c.kwargs["timeout"] == 10 for c in run.call_args_list))

    @patch("scripts.adyen_refresh.shutil.which", return_value="/test/codex")
    @patch("scripts.adyen_refresh.subprocess.run")
    def test_startup_rejects_unknown_or_enabled_features(self, run, _which):
        for value in ("plugins stable false", "memories stable false\napps stable false\nplugins stable true"):
            run.side_effect = [subprocess.CompletedProcess([], 0, s, "") for s in ("version", value)]
            with self.assertRaises(RuntimeError):
                checks.check_startup()

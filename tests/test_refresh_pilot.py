import unittest

from scripts import refresh_pilot as pilot


def body(claim):
    return dict(summary="", details=claim, caption="", definition="", change="", answers=["a", "b"])


class RefreshPilotTests(unittest.TestCase):
    def test_rename_and_consequence_are_distinct(self):
        s = "The cursor changed from `p` in October to `p` in December."
        same = pilot.literal_checks(body(s), ["p"], ["p"], {})
        self.assertEqual(same[0]["kind"], "same_name")
        self.assertEqual(same[0]["evidence"], {"p": [[1], [1]]})
        self.assertFalse(pilot.literal_checks(body(s.replace("to `p`", "to `q`")), ["p"], ["q"], {}))

    def test_unambiguous_bounds(self):
        query = ["  name: limit", "  in: query", "  schema:", "    type: integer",
                 "    minimum: 1", "    maximum: 100", "Next:", "  type: number"]
        self.assertTrue(pilot.parameter_pairs(query, query)["limit"]["same"])
        changed = query.copy()
        changed[5] = "    maximum: 99"
        self.assertFalse(pilot.parameter_pairs(query, changed)["limit"]["same"])
        self.assertEqual(pilot.parameter_pairs(query + query, changed), {})
        claim = body("The range stays the same, but `limit` is an integer.")
        self.assertTrue(pilot.literal_checks(claim, query, query, pilot.parameter_pairs(query, query)))
        self.assertFalse(pilot.literal_checks(claim, query, changed, pilot.parameter_pairs(query, changed)))

    def test_wrong_quote_or_line_stays_blocked(self):
        q = dict(quotes=[dict(line=i, text=t) for i, t in enumerate("abc", 1)])
        rec = dict(quotes=[dict(location=f"L{i}", text=t) for i, t in enumerate("abc", 1)])
        self.assertEqual(pilot.verify_quotes(q, rec, ["a", "b", "c"]), [1, 2, 3])
        with self.assertRaises(ValueError):
            pilot.verify_quotes(q, rec, ["a", "B", "c"])
        q["quotes"][1]["line"] = 0
        with self.assertRaises(ValueError):
            pilot.verify_quotes(q, rec, ["a", "b", "c"])

    def test_equal_warning_fields_are_prompts(self):
        warning = "> [!warning] Contradiction\n> `v` has a different spelling, `v`."
        self.assertTrue(pilot.literal_checks(body(warning), ["v"], ["v"], {}))
        changed = warning.replace("`v`.", "`V`.")
        self.assertFalse(pilot.literal_checks(body(changed), ["v"], ["V"], {}))
        self.assertFalse(pilot.literal_checks(body("`v` is required if `v` is selected."), [], [], {}))

    def test_mixed_reviewer_report_retains_real_change(self):
        report = dict(required_changes=["Replace `one` with `one`. Also check access."])
        self.assertEqual(pilot.reviewer_literals(report, ["one"]), {"one": [1]})
        self.assertIn("check access", report["required_changes"][0])

    def test_expansion_requires_positive_proof(self):
        self.assertTrue(pilot.expand(["k"], {}))
        self.assertTrue(pilot.expand(["k"], {"k": "partial"}))
        self.assertTrue(pilot.expand(["k"], {"k": "unknown"}, {"k"}))
        self.assertFalse(pilot.expand(["k"], {"k": "fail"}, {"k"}))
        self.assertFalse(pilot.expand(["k"], {"k": "pass"}))

    def test_fixed_sample_and_additions_only(self):
        j = dict(id="A", provider="metronome", priority="04", title="Setup")
        self.assertEqual(pilot.select_audit(j, [], 1, False), [])
        self.assertEqual(pilot.select_audit(j, ["A"], 2, True), ["fixed", "open", "revised"])
        self.assertIn("sensitive", pilot.select_audit(dict(j, title="Create invoices"), [], 1, False))

    def test_correction_needs_scope_and_unchanged_support(self):
        before = body("")
        after = dict(before, answers=["a", "changed"])
        request = dict(verdict="changes_requested", retry_review_scope="targeted")
        self.assertEqual(pilot.correction(before, after, request, True, False)["scope"],
                         "targeted candidate")
        for equal, reopened in [(False, False), (True, True)]:
            self.assertEqual(pilot.correction(before, after, request, equal, reopened)["scope"], "full")
        self.assertEqual(pilot.correction(before, after, dict(request, retry_review_scope="full"),
                                          True, False)["scope"], "full")
        self.assertEqual(pilot.correction(before, dict(after, change="new meaning"),
                                          request, True, False)["scope"], "full")

    def test_missing_linked_authority_has_no_comparison(self):
        j = dict(id="A", concept="metronome-credits-and-commits")
        raw = ["prepaid commit gets consumed first"]
        self.assertFalse(pilot.evidence_pairs(j, [], raw, {}, []))
        pairs = pilot.evidence_pairs(j, [], raw, {"B": ["rollover before prepaid"]}, [])
        self.assertEqual(pairs[0]["lines"], [[1], [1]])
        self.assertEqual(pairs[0]["right"], "B")

    def test_prior_body_and_wrong_owner(self):
        job = dict(id="T", raw_path="raw/new.md", prior_raw="raw/old.md",
                   raw_sha256="a", title="Title")
        old = "---\nold.md\n---\n\nText\n## Raw Sources\n\n- old\n"
        job["source_sha256"] = pilot.sha(old)
        page = ("---\nnew.md\nold.md\n---\n## Earlier documentation\n\n"
                "The following notes reflect earlier captures. Use the dated update above for changed guidance.\n\n"
                + pilot.prior_body(job, old))
        rec = dict(source_page=page, job_id="T", raw_sha256="a", raw_path="raw/new.md")
        self.assertEqual(pilot.verify_history(job, old, rec), [])
        with self.assertRaises(ValueError):
            pilot.verify_history(job, old, dict(rec, source_page=page.replace("Text", "Edited")))
        with self.assertRaises(ValueError):
            pilot.verify_history(job, old, dict(rec, job_id="Z"))

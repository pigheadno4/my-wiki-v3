from dataclasses import replace
import unittest

from scripts.paypal_topic_review import (
    Change, Passage, TopicPlan, digest, eligibility_questions, rechecks,
)


class EligibilityTests(unittest.TestCase):
    def scan(self, row, evidence="| Seller countries | 33 countries |"):
        topic = "wiki/concepts/paypal-apm.md"
        path = "raw/paypal-new/method.md"
        doc = "## Sources\n\n### Other sources\n" + row
        return eligibility_questions({topic: doc}, {path: evidence},
                                     {topic:digest(doc), path:digest(evidence)})

    def test_inherited_row_with_real_locators(self):
        row = "- [[source-old]] same restrictions as other bank redirect APMs"
        scan = self.scan(row)
        self.assertEqual(scan["questions"][0]["line"], 4)
        self.assertEqual(scan["questions"][0]["claim"], digest(row))
        self.assertFalse(scan["needs_evidence"])
        self.assertEqual(next(iter(scan["comparisons"].values()))["lines"][0][0], 1)

    def test_distinct_geographies_and_universal_rules(self):
        for line in ("onboarded sellers and payers in Mexico", "all merchants qualify",
                     "available worldwide", "same eligibility requirements", "global merchants (ex US)"):
            with self.subTest(line=line):
                self.assertTrue(self.scan(line)["questions"])

    def test_missing_comparison_is_open_and_drift_stops(self):
        self.assertTrue(self.scan("identical restrictions", "Unrelated")["needs_evidence"])
        self.assertFalse(self.scan("identical restrictions",
                                   "Available to merchants globally, excluding Brazil.")["needs_evidence"])
        with self.assertRaises(ValueError):
            eligibility_questions({"topic":"old"}, {"raw":"body"}, {"topic":digest("old")})

    def test_nonclaims(self):
        for row in ("Compare all payment methods", "Configure any merchant-collected fields",
                    "All webhooks use HTTPS", "Onboard sellers accepting payments from payers in Mexico"):
            self.assertFalse(self.scan(row)["questions"])


class TopicReviewTests(unittest.TestCase):
    def setUp(self):
        self.part = Passage("### Legacy", "a", ("a", "b"), "One comparison", "source-a")
        self.plan = TopicPlan("wiki/concepts/paypal-apm.md", ("a", "b", "c"), (self.part,))
        self.old = "## Privacy\nText\n### Legacy\n- [[source-a]] Old\n## Other\nText\n"
        self.new = self.old.replace("Old", "New")
        self.inputs = {g:dict(rules="v1", role=g, baseline="old", receipts=["a"], sources=["a"],
                              evidence=["raw"], routes=["here"], checks=["flag"], feedback=[])
                       for g in self.plan.groups}
        self.keys = {g:self.plan.key(self.old, g, ctx) for g,ctx in self.inputs.items()}
        self.edit = Change(digest("- [[source-a]] Old\n"), digest("- [[source-a]] New\n"),
                           "Verified the other family is unrelated", self.part.readers)
        self.changes = {self.part:self.edit}

    def review(self, **kwargs):
        params = dict(plan=self.plan, old=self.old, new=self.new, previous=self.inputs,
                      current=self.inputs, confirmed=self.keys, changes=self.changes, pending=set())
        return rechecks(**(params | kwargs))

    def test_only_explicit_exclusion(self):
        self.assertEqual(self.review(), {"a", "b"})
        self.assertEqual(self.review(confirmed={}), set("abc"))
        self.assertEqual(self.review(pending={"c"}), set("abc"))
        self.assertEqual(self.review(changes={}), set("abc"))

    def test_cross_family_and_uncertainty(self):
        for op in (dict(before="bad"), dict(after="bad"), dict(reason=" "),
                   dict(readers=("a",)),dict(readers=("a","b","c"))):
            self.assertEqual(self.review(changes={self.part:replace(self.edit, **op)}), set("abc"))

    def test_changed_inputs_reopen(self):
        for field in self.inputs["c"]:
            current = dict(self.inputs, c=dict(self.inputs["c"], **{field:"different"}))
            self.assertEqual(self.review(current=current), set("abc"))

    def test_common_text_and_links(self):
        for body in (self.new.replace("Privacy", "Fulfillment"), self.new.replace("Text", "Shared"),
                     self.new.replace("New", "New [[source-b]]"), self.new + "added"):
            self.assertEqual(self.review(new=body), set("abc"))

    def test_ambiguous_and_missing(self):
        for body in (self.new.replace("### Legacy","### Moved"), self.new * 2,
                     self.new.replace("[[source-a]]","[[source-b]]")):
            with self.assertRaises(ValueError):
                self.review(new=body)
        with self.assertRaises(ValueError):
            self.review(current={"a":self.inputs["a"]})

    def test_separate_section_projection(self):
        field = replace(self.part,source="")
        plan = replace(self.plan,passages=(field,))
        texts = [self.old, self.new]
        self.assertEqual(*[plan.key(doc,"c",self.inputs["c"]) for doc in texts])
        self.assertNotEqual(*[plan.key(doc,"b",self.inputs["b"]) for doc in texts])
        with self.assertRaises(ValueError):
            replace(plan,passages=(field,self.part)).split(self.old)

    def test_rejects_undeclared_owner(self):
        with self.assertRaises(ValueError):
            replace(self.plan,passages=(replace(self.part,owner="c"),)).split(self.old)

    def test_unmarked_warnings_remain_shared(self):
        plan = replace(self.plan,passages=(replace(self.part,source=""),))
        keys = [plan.key(doc + "\n", "c", self.inputs["c"]) for doc in (
            self.old.replace("## Other","> [!warning] Old\n## Other"),
            self.old.replace("## Other","> [!warning] New\n## Other"))]
        self.assertNotEqual(*keys)


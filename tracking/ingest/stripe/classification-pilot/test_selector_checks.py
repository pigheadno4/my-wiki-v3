"""Adversarial controls for accepted selector evidence."""
from copy import deepcopy
import unittest

from selector_replay import orders, assemble
from selector_checks import check_answer, duration_summary


class ResultTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.order = orders()["stripe-apps-components-tabs"]
        cls.answer = assemble(cls.order, dict(lines=[5, 7, 11], q1="Tabs display sections of content",
            q2="The SDK index only points to component variants.", disposition="raw_reference",
            owner="source-stripe-apps-components"), 1)

    def test_clean(self):
        check_answer(self.order, self.answer)

    def test_unsafe_edits(self):
        for key, value in [("target", "source-stripe-apps"), ("concept", "stripe-apps"),
                           ("needs_summary", True), ("raw_sha256", ""), ("q1", "Tabs."),
                           ("q2", "Covered."), ("navigation_caption", "Tabs"),
                           ("variants", self.answer["variants"][::-1])]:
            with self.subTest(field=key), self.assertRaises(ValueError):
                check_answer(self.order, dict(self.answer, **{key: value}))

    def test_usage_without_wall_double_counting(self):
        data = duration_summary([(1, 4), (2, 3), (5, 7)])
        self.assertEqual((data["call_seconds"], data["span_seconds"],
                          data["busy_seconds"], data["peak"]), (6, 6, 5, 2))

    def test_each_variant_field(self):
        for key in ["inventory", "label", "url", "line", "fetch_url"]:
            changed = deepcopy(self.answer)
            changed["variants"][2][key] = None
            with self.subTest(field=key), self.assertRaises(ValueError):
                check_answer(self.order, changed)

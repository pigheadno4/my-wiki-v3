"""Controls for the deterministic candidate and review boundary."""
from copy import deepcopy
import unittest

import selector_extraction as experiment
from selector_replay import orders


class DeterministicTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cohort = orders()
        cls.box = cls.cohort["stripe-apps-components-box"]
        cls.challenges = experiment.challenges(cls.cohort)

    def test_without_model_or_historical_answers(self):
        variants = []
        for k, o in self.cohort.items():
            c = experiment.extract(o)
            self.assertEqual(c["disposition"], "raw_reference")
            self.assertIn(o["raw"].splitlines()[6], c["q1"])
            self.assertIn(c["target"], c["q2"])
            self.assertEqual(c["variants"], o["variants"])
            self.assertTrue(3 <= len(c["quotes"]) <= 5)
            variants.extend(v["url"] for v in c["variants"])
        self.assertEqual(len(set(variants)), 104)

    def test_counterexamples(self):
        self.assertEqual(len(self.challenges), 14)
        for case in self.challenges.values():
            self.assertEqual(experiment.extract(case["input"]) is None, case["gate_block"])
        self.assertEqual(sum(not q["gate_block"] for q in self.challenges.values()), 4)

    def test_no_approval_of_failed_gate(self):
        result = {"decision": "accept", "reason": "Index only", "line": 7}
        self.assertFalse(experiment.accepted(None, result, self.box))
        self.assertTrue(experiment.accepted(experiment.extract(self.box), result, self.box))
        for change in [{"decision": "escalate"}, {"decision": "uncertain"},
                       {"line": 6}, {"line": 200}, {"reason": ""}]:
            self.assertFalse(experiment.accepted(experiment.extract(self.box),
                                                {**result, **change}, self.box))

    def test_fail_closed(self):
        for changed in [{"raw_sha256": "x"}, {"parents": {}}, {"variants": []},
                        {"raw": self.box["raw"] + "new"}, {"canonical_url": "http://example.org"}]:
            with self.subTest(fields=list(changed)), self.assertRaises(ValueError):
                experiment.extract({**self.box, **changed})

    def test_status_tampering(self):
        changed = deepcopy(self.box)
        changed["variants"][1]["inventory"] = "captured"
        with self.assertRaises(ValueError):
            experiment.extract(changed)

    def test_strict_selector_is_provisional(self):
        case = next(v for v in self.challenges.values() if not v["gate_block"])
        c = experiment.extract(case["input"])
        self.assertIsNotNone(c)
        self.assertFalse(experiment.accepted(c, {"decision": "escalate", "line": 7,
                                               "reason": "Binding condition."}, case["input"]))

    def test_order_does_not_name_the_test(self):
        for k, case in self.challenges.items():
            o = case["input"]
            text = experiment.review_prompt(o, experiment.extract(o))
            self.assertNotIn(k, text)
            self.assertNotIn("gold", text)
            self.assertNotIn("gate_block", text)
            self.assertIn(o["raw"].splitlines()[6], text)

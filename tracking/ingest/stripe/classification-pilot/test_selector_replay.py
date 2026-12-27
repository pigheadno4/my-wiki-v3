"""Isolated S44 selector controls. Mutations never touch the wiki."""
import unittest

import selector_replay as replay


class SelectorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.orders = replay.orders()
        cls.sample = cls.orders["stripe-apps-components-box"]
        cls.raw = cls.sample["raw"]
        cls.url = cls.sample["canonical_url"]

    def test_exact_selection(self):
        self.assertEqual(len(self.orders), 49)
        self.assertEqual(sum(len(o["variants"]) for o in self.orders.values()), 104)
        self.assertEqual({v["inventory"] for o in self.orders.values() for v in o["variants"]},
                         {"collection gap"})

    def test_restrictions_in_intro(self):
        for s in ["Deprecated in 2026.", "Only eligible US accounts can use this.",
                  "Private preview.", "You must migrate before switching.",
                  "Limited to ten items.", "Requires approval."]:
            with self.subTest(message=s), self.assertRaises(ValueError):
                replay.parse(self.raw.replace("Use boxes", s + " Use boxes"), self.url, set())

    def test_ambiguous_language_goes_to_both_roles(self):
        for job in ["buttongroup", "tasklist"]:
            order = self.orders["stripe-apps-components-" + job]
            self.assertTrue(order["scope_flags"])
            self.assertIn(order["raw"].splitlines()[6], order["scope_flags"])

    def test_changed_structure_and_identity(self):
        for altered in [self.raw + "\n## Extra\n", self.raw.replace("/box.md?", "/icon.md?", 1),
                        self.raw.replace("[v8]", "[v9]"), self.raw.replace("=9)", "=8)"),
                        self.raw.replace("=9)", "=9&vendor=sample)"),
                        self.raw.replace("2026-11-07", "2026-12-07"),
                        self.raw.replace("docs.stripe.com", "untrusted.example", 1),
                        self.raw.replace("## Index", "## FAQ")]:
            with self.subTest(fragment=altered[-80:]), self.assertRaises(ValueError):
                replay.parse(altered, self.url, set())

    def test_distinct_inventory(self):
        url = self.sample["variants"][1]["url"]
        v = replay.parse(self.raw, self.url, {url})
        self.assertEqual([x["inventory"] for x in v], ["collection gap", "captured"])

    def test_competing_and_missing_owners(self):
        sample = self.orders["stripe-apps-back-end-app-example"]
        self.assertEqual(len(sample["parents"]), 2)
        exact = "source-stripe-apps-build-backend"
        self.assertTrue(replay.valid_parent(sample, exact))
        self.assertFalse(replay.valid_parent(sample, "source-stripe-apps"))
        self.assertFalse(replay.valid_parent(dict(sample, parents={}), exact))
        self.assertFalse(replay.valid_parent(dict(sample, parents={**sample["parents"],
            "also": sample["parents"][exact]}), exact))

    def test_exact_quotes(self):
        for lines in [[3], [5, 7, 7], [1, 2, 3], [5, 7, 90], [5, 6, 7]]:
            with self.subTest(lines=lines), self.assertRaises(ValueError):
                replay.quotes(self.raw, lines)

    def test_reject_stale_hash(self):
        with self.assertRaises(ValueError):
            replay.check_identity(self.sample, self.raw + "\n")

    def test_unseen_evidence_does_not_imply_removal(self):
        self.assertIn("unverified", replay.caption(self.sample))
        self.assertIn("9Next", replay.caption(self.orders["stripe-apps-components-tabs"]))
        self.assertIn("dashboard", replay.caption(
            self.orders["stripe-apps-components-detailpagetable"]).lower())


if __name__ == "__main__":
    unittest.main()

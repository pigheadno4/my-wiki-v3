import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from scripts.adyen_actors import ActorChecks, shared_actors
from scripts.adyen_crosscheck import decision_evidence, decision_questions
from scripts.wiki_catalog_search import Catalog, PAIRED


class EvidenceTests(unittest.TestCase):
    def test_second_person_warning_in_prose_and_table(self):
        warning = "You are fully liable for losses resulting from fraudulent or duplicate unreferenced refunds."
        c = ActorChecks(SimpleNamespace(lines=["| Risk | (bad amount)" + warning + " |", warning],
                                        previous_lines=["Merchant profile"]))
        cue = c.hints()["refund_actor"]
        self.assertEqual([p["line"] for p in cue["current"]], [1, 2])
        self.assertEqual(cue["previous"], [])
        self.assertEqual(cue["field"], "refund warning")
        bad = {"details": "The merchant bears all losses from fraudulent or duplicate unreferenced refunds.",
               "overview": "The merchant must reconcile refunds manually and bears full liability for fraudulent or duplicate losses.",
               "answer_2": "Adyen assigned full liability for fraudulent or duplicate losses to the merchant.",
               "caption": "POS refund messages and merchant liability."}
        self.assertEqual({p["field"] for p in c.review(bad)}, bad.keys())
        self.assertFalse(c.review({"caption": "The warning does not assign merchant liability.",
                                   "details": "The merchant is liable for equipment.",
                                   "answer_1": warning}))
        self.assertTrue(shared_actors({"page": c}, "+[[page]] merchant liability for unreferenced refunds"))
        self.assertFalse(ActorChecks(SimpleNamespace(lines=[warning.replace("You are", "Merchants are")],
                                                     previous_lines=[])).hints())

    def test_overview_and_request_both_directions(self):
        base = "https://docs.adyen.com/marketplaces/cash-out-instantly"
        jobs = {1: dict(canonical_url=base, raw_path="overview"),
                2: dict(canonical_url=base + "/cashout-request", raw_path="request")}
        raw = {1: {"raw": "Header\n| Minimum amount | M |"},
               2: {"raw": "Minimum required amount not reached"}}
        evidence = list(decision_evidence(SimpleNamespace(jobs=jobs, raw=raw)))
        self.assertEqual(len(evidence), 2)
        for key, rule, pairs in evidence:
            self.assertEqual(pairs, ["overview:2", "request:1"])
            fields = dict(details="The minimum is M.\n\nA settlement conflict is unresolved.",
                          answer1="The minimum is unresolved.")
            self.assertEqual([h["field"] for h in decision_questions(key, {rule: pairs}, fields)], ["details"])
        jobs.pop(1)
        self.assertTrue(next(decision_evidence(SimpleNamespace(jobs=jobs, raw=raw)))[2][0]
                        .startswith("Verify separately: "))

    def test_amount_exception_and_missing_channel(self):
        c = SimpleNamespace(jobs={1: dict(canonical_url="https://example.com/how-adyen-applies-split-instructions",
                                          raw_path="pilot")},
                            raw={1: {"raw": "Split instructions in the original authorisation"}})
        key, name, sources = next(decision_evidence(c))
        self.assertEqual(len(sources), 4)
        claim = "At capture reuse splits from authorization."
        change = " If the amount changes, missing instructions send funds to the liable account."
        parts = dict(details=claim + change, answer2=claim)
        self.assertEqual([h["field"] for h in decision_questions(key, {name: sources}, parts)], ["answer2"])


class CatalogTests(unittest.TestCase):
    def test_cached_titles_variants_and_current_prose(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            owners = root / "wiki/sources/adyen"
            owners.mkdir(parents=True)
            names = ["source-adyen-ios-get", "source-adyen-web-post"]
            (root / "wiki/adyen-index.md").write_text("".join(f"- [[{name}]] — demo\n" for name in names))
            for n, name in enumerate(names):
                (owners / (name + ".md")).write_text(
                    f'---\ntitle: "Example {n}"\n---\n## Overview\nowner{n}\n## Historical snapshot\nstale\n')
            plain = Catalog("adyen", root, headings=False)
            catalog = Catalog("adyen", root, multi=True)
            self.assertEqual(plain.rank("example"), [])
            self.assertEqual(len(catalog.rank("example")), 2)
            self.assertEqual(catalog.rank("example web POST"), list(reversed(names)))
            self.assertEqual(catalog.rank_multi("owner1")[0], names[1])
            self.assertFalse(catalog.rank_multi("stale"))
            (owners / (names[1] + ".md")).unlink()
            self.assertEqual(catalog.rank("example web POST")[0], names[1])
            with self.assertRaises(ValueError):
                Catalog("adyen", root)
            self.assertEqual(PAIRED, ("braintree", "paypal"))

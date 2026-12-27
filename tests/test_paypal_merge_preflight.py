import unittest
from scripts.paypal_merge_preflight import Source, concept_questions, digest, prepare_references


class PayPalMergePreflightTests(unittest.TestCase):
    def setUp(self):
        self.group = "wiki/concepts/paypal-example.md"
        self.a = "wiki/sources/paypal/source-a.md"
        self.b = "wiki/sources/paypal/source-b.md"
        self.versions = ("raw/paypal-new/b-2026-12-26.md", "raw/paypal-new/b-2026-07-15.md")
        self.docs = {
            self.group:"## Review\n\nCompare [[source-b#Markets|Canadian terms]].\n",
            self.a:"---\ntype: source\nraw_files:\n  - a.md\n---\n## States\n[[source-b]]\n",
            self.b:"---\ntype: source\nraw_files:\n  - paypal-new/b-2026-12-26.md\n"
                   "  - paypal-new/b-2026-07-15.md\n---\n## Markets\nSee [[source-a]].\n",
            self.versions[0]:"Current facts", self.versions[1]:"Previous facts", "raw/a.md":"States",
        }
        self.sources = {self.a:Source(("raw/a.md",)),self.b:Source(self.versions)}

    def run_check(self, *, prior="", remove=None, declared=(), supplied=None):
        pins = {p:digest(t) for p,t in self.docs.items()}
        if remove:
            pins.pop(remove)
        staged = {p:(prior,digest(prior)) for p in (self.group,self.a,self.b)}
        return prepare_references(self.group,staged,self.sources,pins,
                                  supplied or {self.group:pins[self.group]},
                                  self.docs.__getitem__,declared=declared)

    def test_nested_links_cycles_aliases_and_deduplication(self):
        edges,extra=self.run_check()
        self.assertEqual(len(edges),3)
        self.assertEqual(set(extra),set(self.docs)-{self.group})
        self.assertIn(self.versions[1],edges[0]["evidence"])
        _,already=self.run_check(supplied={p:digest(v) for p,v in self.docs.items()})
        self.assertEqual({},already)

    def test_unknown_ambiguous_or_missing_heading_blocks(self):
        other="wiki/sources/legacy/source-b.md"
        self.sources[other]=Source(self.versions)
        with self.assertRaisesRegex(ValueError,"ambiguous"):
            self.run_check()
        del self.sources[other]
        for target in ("source-b#Removed", "source-absent", "../source-b", "source-b#Unverified"):
            with self.subTest(target=target),self.assertRaises(ValueError):
                self.docs[self.group]="[["+target+"]]"
                self.run_check()

    def test_validate_every_version_and_supplied_copy(self):
        for path in self.versions:
            with self.subTest(path=path),self.assertRaises(ValueError):
                self.run_check(remove=path)
        with self.assertRaisesRegex(ValueError,"stale staged input"):
            self.run_check(supplied={self.group:digest(self.docs[self.group]),self.b:digest("old")})
        self.sources[self.b]=Source(self.versions[:1])
        with self.assertRaisesRegex(ValueError,"incomplete"):
            self.run_check()

    def test_changed_claim_with_existing_link_and_explicit_evidence(self):
        prior="Unconditional [[source-b]]"
        self.docs[self.group]="Conditional [[source-b]]"
        self.assertIn(self.b,self.run_check(prior=prior)[1])
        self.docs[self.group]="Call requires country approval."
        self.assertIn(self.b,self.run_check(declared=[(self.group,1,"source-b","")])[1])

    def test_old_navigation_unchanged(self):
        self.docs[self.group]="## Sources\n[[source-b]]\n"
        self.assertEqual(([],{}),self.run_check(prior=self.docs[self.group]))

    def test_pinned_concept_question_and_clean_control(self):
        k=self.versions[0]
        raw={k:"By default each individual payment is limited to a fixed amount."}
        old="## Fees\nIndividual max is $50.\n## Sources\nIndividual max is $100."
        pins={self.group:digest(old), k:digest(raw[k])}
        questions=concept_questions(self.group,old,raw,pins)
        self.assertEqual(questions[0]["statements"],[(2,digest(old.splitlines()[1]))])
        self.assertIn(k,questions[0]["evidence"])
        with self.assertRaises(ValueError):
            concept_questions(self.group,old,{k:"changed"},pins)
        with self.assertRaises(ValueError):
            concept_questions(self.group,old,raw,pins,sections=["## Missing"])
        clean="## Fees\nSee the current terms."
        self.assertFalse(concept_questions(self.group,clean,raw,{**pins,self.group:digest(clean)}))

    def test_stale_baseline_or_changed_staged_input(self):
        pins={p:digest(s) for p,s in self.docs.items()}
        with self.assertRaisesRegex(ValueError,"baseline"):
            prepare_references(self.group,{self.group:("x",digest("y"))},self.sources,pins,
                               {self.group:pins[self.group]},self.docs.__getitem__)
        self.docs[self.b]+="\nNew condition"
        with self.assertRaisesRegex(ValueError,"changed input"):
            prepare_references(self.group,{self.group:("",digest(""))},self.sources,pins,
                               {self.group:pins[self.group]},self.docs.__getitem__)

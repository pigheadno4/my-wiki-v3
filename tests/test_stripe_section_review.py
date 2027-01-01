"""Fail closed on drift, competing edits and incomplete correction instructions."""
from dataclasses import replace
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import stripe_section_review as ss


class SectionReviewTests(unittest.TestCase):
    def setUp(self):
        self.owner = "wiki/sources/source-stripe-api-account-sessions-object.md"
        topic = "wiki/concepts/stripe-connect-embedded-components.md"
        self.base = """---
date_updated: 2026-12-29
raw_files:
  - "stripe-a-2026-11-07.md"
  - "stripe-b-2026-11-07.md"
---

## Previous

Keep me.

## Raw Sources

- [[raw/stripe-a-2026-11-07|A]]
- [[raw/stripe-b-2026-11-07|B]]
"""
        self.manifest = dict(jobs=[], audit_job_ids=[], baselines={
            self.owner:ss.digest(self.base), topic:ss.digest("topic")})
        self.data, self.routes, self.matches, self.links, self.jobs = {}, {}, {}, {}, {}
        for k in "ab":
            url = "https://docs.stripe.com/connect/supported-embedded-components/"+k
            old, new = [f"raw/stripe-{k}-{day}.md" for day in ("2026-11-07","2026-12-29")]
            for f in old,new:
                self.data[f] = f"<!-- Source URL: {url} -->\n<!-- Fetched: {f[-13:-3]} -->\n"
            self.data[k] = "diff "+k
            j = dict(id=k, title=k.upper(), source_target=self.owner, provider="stripe", concept_path=topic,
                     concept=Path(topic).stem, canonical_url=url, raw_path=new, prior_raw=old,
                     source_paths=self.owner, source_sha256=ss.digest(self.base), possible_parents=[],
                     raw_sha256=ss.digest(self.data[new]), prior_sha256=ss.digest(self.data[old]),
                     diff_path=k, diff_sha256=ss.digest(self.data[k]))
            self.jobs[k] = j
            self.manifest["jobs"].append(j)
            self.routes[k] = dict(concept=j["concept"], disposition="source_required",
                                  chosen_owner=self.owner, previous_owner=self.owner, prior_attachment=old)
            self.matches[k] = dict(check_concept=False, matches=[dict(same_url=True, prior_raw=old,
                prior_sha256=j["prior_sha256"], prior_url=url, canonical_url=url,
                source_baselines={self.owner:ss.digest(self.base)})])
            self.links[k] = dict(owners={},packet={})
        self.deps = dict(a=[],b=[])
        self.chapters = {k:"## "+ss.chapter_title(j)+"\n\n[["+j["raw_path"][:-3]+"|Evidence]]"
                         for k,j in self.jobs.items()}

    def plan(self):
        return ss.reserve(self.manifest, self.routes, self.jobs, self.matches, self.links,
                          self.base, "topic", self.data.__getitem__, self.deps)

    def test_pool_and_guards(self):
        p = self.plan()
        def offer(**kwargs):
            options = dict(completed=set(),reserved={"a"},hold=False,expanded=False,
                           urgent=False,active=7,limit=8)
            options.update(kwargs)
            return ss.ready(p,p,"b",**options)
        self.assertTrue(offer())
        self.assertTrue(offer(active=9,limit=10))
        for key in ("hold","expanded","urgent"):
            self.assertFalse(offer(**{key:True}))
        self.assertFalse(offer(active=8))
        self.assertFalse(offer(active=10,limit=10))
        self.assertFalse(offer(completed={"b"}))
        self.assertFalse(offer(reserved={"b"}))

    def test_raw_cross_reference_and_manual_dependencies(self):
        j = self.jobs["a"]
        self.data[j["raw_path"]] += self.jobs["b"]["canonical_url"]
        j["raw_sha256"] = ss.digest(self.data[j["raw_path"]])
        p = self.plan()
        self.assertEqual(p.requires("b"),("a",))
        args = dict(hold=False,expanded=False,urgent=False,active=1,limit=10,reserved=set())
        self.assertFalse(ss.ready(p,p,"b",completed=set(),**args))
        self.assertTrue(ss.ready(p,p,"b",completed={"a"},**args))
        self.assertFalse(ss.ready(p,replace(p,version="other"),"b",completed={"a"},**args))
        self.deps["a"] = ["b"]
        self.assertRaises(ValueError,self.plan)
        del self.deps["a"]
        self.assertRaises(ValueError,self.plan)

    def test_drift_and_expansion(self):
        for collection, key, value in [(self.data,"b","changed"), (self.manifest,"audit_job_ids",["b"]),
                (self.routes["b"],"chosen_owner","elsewhere"),(self.jobs["b"],"title","a"),
                (self.links["a"],"owners",{"link":"hash"}),(self.matches["a"],"check_concept",True),
                (self.data,self.jobs["a"]["prior_raw"],"wrong"),(self.jobs["a"],"possible_parents",["b"])]:
            old, collection[key] = collection[key], value
            self.assertRaises(ValueError,self.plan)
            collection[key] = old

    def test_assembly_pins_and_order(self):
        p = self.plan()
        parts = dict(reversed(list(self.chapters.items())))
        pins = {k:ss.fingerprint([p.version,self.jobs[k],t]) for k,t in parts.items()}
        def combine():
            return ss.assemble(p,self.plan(),self.base,self.jobs,parts,pins)
        page = combine()
        self.assertLess(page.index(" · B"),page.index(" · A"))
        self.assertIn("Keep me.",page)
        for j in self.jobs.values():
            self.assertTrue(ss.attached(page,j["raw_path"]))
            self.assertTrue(ss.attached(page,j["prior_raw"]))
        self.assertRaises(ValueError,ss.render,page,self.jobs["a"],parts["a"])
        self.assertRaises(ValueError,ss.render,self.base,self.jobs["a"],parts["a"]+"\n## Edit history")
        parts["a"] += " Changed."
        self.assertRaises(ValueError,combine)
        del parts["a"]
        self.assertRaises(ValueError,combine)

    def test_heading_aliases(self):
        self.assertEqual(ss.collisions("## Ｆoo BAR  ##",{"a":"Foo  bar","b":"foo BAR","c":"Foo"}),
                         {"a":[1,"b"],"b":[1,"a"]})

    def test_preserve_placeholder_decisions(self):
        hits = ss.placeholder_hits("prefill information\nFILL IN\n[TODO]\nTBD\nFIXME\n<placeholder>")
        self.assertEqual([v["inside_word"] for v in hits],[True,False,False,False,False,False])
        self.assertEqual(hits[0]["column"],4)
        self.assertRaises(ValueError,ss.retry_check,[],{},prior_hits=hits)
        self.assertRaises(ValueError,ss.retry_check,[],{},prior_hits=hits,guide={"instruction":"change"})
        ss.retry_check([],{},prior_hits=hits,guide=dict(findings=hits,instruction="Paraphrase the prose."))

    def test_report_decisions(self):
        report = dict(required_changes=["Supply the setup passages."],shared_update_decisions=[
            dict(verdict="rejected",reason="Choose a distinct heading.")])
        self.assertEqual(ss.retry_holds(report),["evidence","placement"])
        keys = {(ss.fingerprint(report),reason):ss.digest(reason) for reason in ss.retry_holds(report)}
        self.assertRaises(ValueError,ss.retry_check,[report],{})
        ss.retry_check([report],keys)
        report["required_changes"].append("Correct the date.")
        self.assertRaises(ValueError,ss.retry_check,[report],keys)
        self.assertEqual(ss.retry_holds(dict(required_changes=["Correct the date."])),[])


if __name__ == "__main__":
    unittest.main()

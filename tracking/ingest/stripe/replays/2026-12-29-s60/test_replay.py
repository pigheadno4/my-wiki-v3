"""Corruption and scheduling tests on in-memory copies of the retained S60 evidence."""
from copy import deepcopy
from unittest import TestCase, main
from unittest.mock import patch

from verify import verify, catalog, source_returns, handoffs, guides
from timing import traces, recovery, play


class ReplayTests(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c,cls.t,cls.deps,cls.q,_,_=verify()
        cls.events=traces(cls.c)

    def test_worker_answer_cannot_be_substituted(self):
        item=self.c.archive["S0053"]["source/1/worker/answer.json"]
        with patch.dict(item,answers=list(reversed(item["answers"]))):
            with self.assertRaises(ValueError):
                handoffs(self.c,guides(self.c))

    def test_omitted_source_return_is_rejected(self):
        item=self.c.archive["S3174"]["source/2/reviewer/answer.json"]
        with patch.dict(item,required_changes=[]):
            with self.assertRaises(ValueError):
                source_returns(self.c)

    def test_merge_return_digest_checked_before_submission(self):
        item=self.c.archive["S2529"]["merge/3/reviewer/answer.json"]
        with patch.dict(item,required_changes=["different report"]):
            with self.assertRaises(ValueError):
                play(self.c,self.events,self.t,self.deps,self.q["reopened"],60)

    def test_changed_catalog_row_fails(self):
        original=self.c.pages["wiki/stripe-index.md"]
        with patch.dict(self.c.pages,{"wiki/stripe-index.md":original+"\n"}):
            with self.assertRaises(ValueError):
                catalog(self.c,self.deps,self.q)

    def test_timeout_must_reap_and_use_same_identity(self):
        row=self.c.archive["S3174"]["source/2/reviewer/transport1.json"]
        for field in ("reaped","group_gone"):
            with patch.dict(row["recovery"],{field:False}):
                with self.assertRaises(ValueError):
                    recovery(self.c,self.events)
        with patch.dict(row,prompt="wrong"):
            with self.assertRaises(ValueError):
                recovery(self.c,self.events)

    def test_early_retry_rejected(self):
        state=deepcopy(self.events)
        first,second=[state["S3174","source",2,"reviewer",n]for n in (1,2)]
        second["dispatch"]["clock"]=first["release"]["clock"]
        with self.assertRaises(ValueError):
            recovery(self.c,state)

    def test_no_retiming_unverified_sources_or_lost_calls(self):
        ref=play(self.c,self.events,self.t,self.deps,self.q["reopened"])
        alt=play(self.c,self.events,self.t,self.deps,self.q["reopened"],60)
        self.assertEqual(ref["call_seconds"],alt["call_seconds"])
        self.assertEqual(ref["transports"],alt["transports"])
        self.assertEqual(alt["corrections_shifted"],15)
        held=[w for w in alt["timeline"] if w["source_dependent"]]
        self.assertEqual({w["group"] for w in held},{"S1013","S3167","S3190"})
        self.assertTrue(all(w["head_start"]==0 for w in held))
        self.assertLessEqual(alt["peak_after_fallback"],8)

    def test_additional_dependency_invalidates_the_plan(self):
        deps=deepcopy(self.deps)
        deps["S2529",2].add(self.c.jobs["S3174"]["source_target"])
        with self.assertRaises(ValueError):
            play(self.c,self.events,self.t,deps,self.q["reopened"],60)


if __name__=="__main__":
    main()


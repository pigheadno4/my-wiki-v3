"""Coordinator tests use a synthetic campaign, never a local campaign queue."""
from dataclasses import replace
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.adyen_evidence import EvidenceIndex, digest, numbered
from scripts.adyen_approval import Review, record
from scripts.adyen_crosscheck import CrossChecks, repeated_redirect, variant_covered, caption_date


def fixture(owner, day="2026-10-01", body="test"):
    url = "https://docs.adyen.com/checkout/" + owner
    raw = f"<!-- Source URL: {url}.md -->\n<!-- Fetched: {day} -->\n" + body
    path = f"raw/adyen/docs/checkout/{owner}/{day}.md"
    return dict(job_id=owner, raw_path=path, raw_sha256=digest(raw), url=url + ".md",
                canonical_url=url, source_target="source-" + owner, questions=["a", "b"],
                dependencies=["shared"], route_pins=[]), raw


class PacketTests(unittest.TestCase):
    def setUp(self):
        self.jobs, self.raw, self.pieces = {}, {}, []
        for k in ["create", "update"]:
            j, text = fixture(k)
            old, before = fixture(k, "2026-09-01")
            j.update(previous_path=old["raw_path"], previous_sha256=old["raw_sha256"])
            self.jobs[k], self.raw[k] = j, dict(raw=text, previous=before)
            self.pieces.extend([old["raw_path"] + "\n" + numbered(before), j["raw_path"] + "\n" + numbered(text)])
        self.index = EvidenceIndex(self.jobs, self.raw, {})
        self.order = self.index.source("order", "create", "controls", related=["update"])

    def test_all_four_and_order(self):
        a, b, c, d = self.pieces
        msg = "\n".join(self.pieces)
        self.assertEqual(self.order.verify(msg).prompt_sha256, digest(msg))
        for bad in ((a, b, a, b), (a, b, c), (a, b, c, d, d), (a, b, d, c), (a, b, c, d[:-1]),
                    (a, b, c, d.replace("raw/adyen", "raw/braintree")), (a, b, c, d + "\n9\textra")):
            with self.subTest(parts=len(bad)), self.assertRaises(ValueError):
                self.order.verify("\n".join(bad))

    def test_duplicate_owner_contract(self):
        with self.assertRaises(ValueError):
            self.index.source("order", "create", "scope", related=["create"])

    def test_mislabeled_earlier_capture(self):
        with self.assertRaises(ValueError):
            self.order.verify("Complete current capture " + "\n".join(self.pieces))

    def test_chapter_and_placement_are_separate(self):
        self.jobs["create"]["source_sha256"] = digest("old")
        idx = EvidenceIndex(self.jobs, self.raw, {"create": "old"})
        order = idx.source("order", "create", "scope", required=[("placement", "proof")])
        msg = "\n".join(self.pieces[:2])
        for partial in (msg + "\nproof", msg + "\n1\told"):
            with self.assertRaises(ValueError):
                order.verify(partial)
        order.verify("proof\n1\told\n" + msg)

    def test_shared_excerpt_only_for_multiple_revisions(self):
        with self.assertRaises(ValueError):
            self.index.combined("topic", "scope", ["create"], [], "excerpt", required=())
        subset = self.index.combined("topic", "scope", ["create", "update"], [], "excerpt",
                                     required=[("context", "before")])
        subset.verify("before\nexcerpt")
        with self.assertRaises(ValueError):
            subset.verify("before\ntruncated")

    def test_operation_and_digest(self):
        self.raw["create"]["raw"] = self.raw["update"]["raw"]
        with self.assertRaises(ValueError):
            EvidenceIndex(self.jobs, self.raw, {})
        self.jobs["create"]["raw_sha256"] = digest(self.raw["create"]["raw"])
        with self.assertRaises(ValueError):
            EvidenceIndex(self.jobs, self.raw, {})


class ClaimTests(unittest.TestCase):
    def test_compare_one_object_at_a_time(self):
        for other in ('"nested":{"returnUrl":"b"}', '"returnUrl":"a"'):
            self.assertFalse(repeated_redirect('```\n{"returnUrl":"a",' + other + '}\n```'))
        self.assertTrue(repeated_redirect('```\n{"returnUrl":"a","returnUrl":"b"}\n```'))

    def test_membership_and_date(self):
        self.assertTrue(variant_covered("web drop-in", "both Component and Drop-in on Android and Web"))
        self.assertFalse(variant_covered("ios drop-in", "both Component and Drop-in on Android and Web"))
        self.assertTrue(caption_date("The April 11 Webhooks concept caption refers to this."))
        self.assertFalse(caption_date("The Webhooks concept caption refers to this."))

    def test_sibling_warning_in_existing_review_only(self):
        jobs, raw = {}, {}
        for k in ["web-drop-in", "ios-drop-in"]:
            j, t = fixture(k, body='```\n{"returnUrl":"a","returnUrl":"b"}\n```')
            jobs[k], raw[k] = j, {"raw": t}
        checker = CrossChecks(EvidenceIndex(jobs, raw, {}))
        draft = dict(overview="", details="Both choices return to returnUrl.", change="", caption="",
                     answers=["one", "two"])
        hints = checker.review("ios-drop-in", draft)
        self.assertEqual([h["rule"] for h in hints], ["duplicate_url"])
        corrected = dict(draft, change="Two different returnUrl values in one request.")
        self.assertEqual(checker.review("ios-drop-in", corrected), [])
        self.assertEqual(checker.peer_checks("ios-drop-in", "web-drop-in", hints, corrected), hints)


def save(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj))
    return digest(path.read_bytes())


class RecordingTests(unittest.TestCase):
    def setUp(self):
        work = TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)
        self.folder = f = self.root / "attempts/example/1"
        self.dest = self.root / "decisions"
        self.job, text = fixture("example")
        idx = EvidenceIndex({"example": self.job}, {"example": {"raw": text}}, {})
        packet = idx.source("attempts/example/1/reviewer", "example", "controls").verify(
            self.job["raw_path"] + "\n" + numbered(text))
        ids = [{"update_id": "route", "target_path": "shared"}]
        worker = save(f / "worker/answer.json", {"answers": ["1", "2"]})
        (f / "candidate.md").write_text("page")
        rec = save(f / "receipt.json", dict(job_id="example", attempt=1, status="candidate_ready",
                   raw_path=self.job["raw_path"], raw_sha256=digest(text), source_page="page",
                   suggestions={"concepts": ids}))
        identity = dict(owner="[[source-example]]", canonical_url=self.job["canonical_url"], raw=[self.job["raw_path"]])
        answers = save(f / "answers.json", [dict(identity, question=q, answer=a)
                                           for q, a in (("a", "1"), ("b", "2"))])
        links = save(f / "caption-context.json", [])
        save(f / "verified-links.json", ids)
        save(f / "review-input.json", dict(job_id="example", attempt=1, role="reviewer", review_scope="full",
             receipt_sha256=rec, answers_sha256=answers, candidate_sha256=digest("page"), caption_proof=links,
             raw_sha256=digest(text), verified_links=ids, precheck=dict(draft=worker, mechanical=[])))
        self.response = dict(job_id="example", attempt=1, review_scope="full", reason="checked",
                             verdict="approved", required_changes=[], retry_review_scope=None,
                             shared_update_decisions=["route"])
        for kind in ["worker", "reviewer"]:
            checksum = worker if kind == "worker" else save(f / kind / "answer.json", self.response)
            save(f / kind / "call.json", dict(phase="source", job="example", kind=kind, reaped=True,
                 exit_code=0, order="attempts/example/1/" + kind, session_sha256=digest(kind),
                 prompt_sha256=packet.prompt_sha256, answer_sha256=checksum))
        self.ticket = Review.bind(f, packet)

    def finish(self, **kwargs):
        return record(self.root, self.job, self.ticket, active=kwargs.pop("active", self.ticket),
                      destination=self.dest, **kwargs)

    def test_record_at_most_once(self):
        row, fresh = self.finish()
        self.assertTrue(fresh)
        self.assertEqual(self.finish(), (row, False))
        save(self.dest / "example.json", dict(row, receipt_sha256="stale"))
        with self.assertRaises(ValueError):
            self.finish()

    def test_no_record_on_hold_or_withdrawal(self):
        for opts in (dict(held=True), dict(active=None), dict(active=replace(self.ticket, request="drift"))):
            with self.assertRaises(ValueError):
                self.finish(**opts)
        self.assertFalse(self.dest.exists())

    def test_changed_draft(self):
        (self.folder / "candidate.md").write_text("other")
        with self.assertRaises(ValueError):
            self.finish()

    def test_wrong_owner_cannot_inherit_approval(self):
        self.job["source_target"] = "sibling"
        with self.assertRaises(ValueError):
            self.finish()

    def test_invalid_session_reap_and_packet(self):
        path = self.folder / "reviewer/call.json"
        data = json.loads(path.read_bytes())
        for changes in (dict(reaped=False), dict(session_sha256=digest("worker")), dict(prompt_sha256="stale")):
            save(path, dict(data, **changes))
            with self.assertRaises(ValueError):
                self.finish()
        self.assertFalse(self.dest.exists())

    def test_return_and_partial_approval(self):
        path = self.folder / "reviewer/call.json"
        data = json.loads(path.read_bytes())
        for changes in (dict(shared_update_decisions=[]), dict(review_scope="targeted"),
                        dict(required_changes=["fix"]), dict(verdict="changes_requested", required_changes=["fix"])):
            data["answer_sha256"] = save(path.parent / "answer.json", dict(self.response, **changes))
            save(path, data)
            if "verdict" in changes:
                self.assertEqual(self.finish(), (None, False))
            else:
                with self.assertRaises(ValueError):
                    self.finish()
        self.assertFalse(self.dest.exists())


if __name__ == "__main__":
    unittest.main()

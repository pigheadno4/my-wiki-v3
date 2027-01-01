from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from first_read import can_finish_first_read, verified_overview


class FirstReadTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name) / "S01"
        self.date = "2026-11-07"
        self.url = "https://docs.stripe.com/transfers"
        self.name = "raw/stripe-transfers-2026-11-07.md"
        self.path = self.base / self.name
        self.path.parent.mkdir(parents=True)
        self.body = (f"<!-- Source URL: {self.url} -->\n<!-- Fetched: {self.date} -->\n"
                     "\n# Transfers\n\nFirst paragraph.\n\n## Details\n\nLast paragraph.\n")
        self.path.write_text(self.body)
        self.pin = dict(group=self.base.name, raw_path=self.name, canonical_url=self.url,
                        raw_sha256=sha256(self.body.encode()).hexdigest())

    def match(self, **kw):
        args = dict(base=self.base, heading="Transfers", question="Who initiates the transfer?",
                    captures=[self.pin], date=self.date)
        return verified_overview(**{**args, **kw})

    def test_read_includes_entire_matching_snapshot(self):
        self.assertEqual(self.match(heading="transfers"), {self.name: self.body})

    def test_unrelated_questions_do_not_trigger_read(self):
        self.assertFalse(self.match(question="What is the transfer fee?"))
        self.assertFalse(self.match(heading="Payouts"))

    def test_unverified_or_duplicate_capture_never_qualifies(self):
        self.assertFalse(self.match(date="2026-11-06"))
        self.assertFalse(self.match(captures=[]))
        self.assertFalse(self.match(captures=[self.pin, self.pin]))
        for field, value in (("group", "S03"), ("raw_path", "raw/deleted.md"),
                             ("canonical_url", self.url + "?mode=test"), ("raw_sha256", "0" * 64)):
            with self.subTest(field=field):
                self.assertFalse(self.match(captures=[{**self.pin, field: value}]))
        self.path.write_text(self.body + "Edited")
        self.assertFalse(self.match())

    def test_same_title_different_variant_is_ambiguous(self):
        (self.path.parent / "variant-2026-11-07.md").write_text(self.body)
        self.assertFalse(self.match())

    def test_identity_is_checked_even_when_bytes_are_pinned(self):
        for text in (self.body.replace(self.url, self.url + "/another-page"),
                     self.body.replace(self.date, "2025-02-03")):
            self.path.write_text(text)
            pin = {**self.pin, "raw_sha256": sha256(text.encode()).hexdigest()}
            self.assertFalse(self.match(captures=[pin]))

    def test_an_answer_requires_raw_evidence_and_all_citations_located(self):
        ref = {"path": self.name, "quote": "Last paragraph."}
        summary = {"path": "wiki/sources/example.md", "quote": "First paragraph."}
        result = dict(answer="Example", need_raw=False, located=[ref], citations=[ref])
        self.assertTrue(can_finish_first_read(result, self.match()))
        for update in ({"need_raw": True}, {"answer": ""}, {"located": []},
                       {"citations": [ref, summary]}, {"located": [summary], "citations": [summary]},
                       {"located": [{**ref, "quote": "Missing"}]}):
            with self.subTest(update=update):
                self.assertFalse(can_finish_first_read({**result, **update}, self.match()))


if __name__ == "__main__":
    unittest.main()

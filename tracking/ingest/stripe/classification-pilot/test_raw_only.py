"""Offline regression checks for the frozen REST exception."""
import json
from pathlib import Path
import tempfile
import unittest

from raw_only import audit, entry, scope


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
MANIFEST = HERE / "manifest.proposed.json"


class RawOnlyTests(unittest.TestCase):
    def setUp(self):
        self.refs = scope(MANIFEST)
        self.scratch = tempfile.TemporaryDirectory()
        self.addCleanup(self.scratch.cleanup)
        self.run = Path(self.scratch.name)
        index = {}
        for key, item in self.refs.items():
            root = self.run / item["group"]
            path = root / item["raw_path"]
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes((REPO / item["raw_path"]).read_bytes())
            (root / "pins.json").write_text("{}")
            (root / "wiki").mkdir(exist_ok=True)
            work = self.run / "tasks" / key
            work.mkdir(parents=True)
            index[key] = entry(root, item)
            (work / "triage.json").write_text(json.dumps(index[key]))
        (self.run / "api-index.json").write_text(json.dumps(index))
        self.events = self.run / "events.jsonl"
        self.events.write_text("")

    def test_scope_and_flags(self):
        self.assertEqual(audit(self.run, self.refs)["references"], 10)
        index = json.loads((self.run / "api-index.json").read_bytes())
        self.assertIn("api-payment-intents-object", index)
        self.assertTrue(all(x["mode"] == "raw_only" and not x["needs_summary"]
                            and "target" not in x for x in index.values()))
        self.assertEqual({x["review_flag"] for x in index.values()}, {None, "delete", "capture"})

    def test_manifest_drift(self):
        path = self.run / "manifest.json"
        path.write_bytes(MANIFEST.read_bytes() + b"\n")
        with self.assertRaisesRegex(ValueError, "manifest drift"):
            scope(path)

    def test_capture_or_variant_drift(self):
        row = next(iter(self.refs.values()))
        with self.assertRaisesRegex(ValueError, "identity"):
            entry(REPO, dict(row, canonical_url=row["canonical_url"] + "?platform=app"))
        with self.assertRaisesRegex(ValueError, "hash"):
            entry(REPO, dict(row, raw_sha256="0" * 64))

    def test_model_queue_and_draft_guard(self):
        job = "api-payment-intents-capture"
        for event in ({"op": "dispatch", "job": job}, {"op": "source_order", "jobs": [job]}):
            self.events.write_text(json.dumps(event))
            with self.assertRaisesRegex(ValueError, "Unexpected"):
                audit(self.run, self.refs)
        self.events.write_text("")
        (self.run / "tasks" / job / "approved.json").write_text("{}")
        with self.assertRaisesRegex(ValueError, "candidate"):
            audit(self.run, self.refs)

    def test_missing_index_or_wiki_write(self):
        page = self.run / "S10/wiki/unexpected.md"
        page.write_text("# Unexpected")
        with self.assertRaisesRegex(ValueError, "Wiki changed"):
            audit(self.run, self.refs)
        (self.run / "api-index.json").write_text("{}")
        with self.assertRaisesRegex(ValueError, "Incomplete raw index"):
            audit(self.run, self.refs)


if __name__ == "__main__":
    unittest.main()

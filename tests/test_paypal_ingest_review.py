import json
import unittest
from copy import deepcopy

from scripts.paypal_ingest_review import PartnerPassage, completed_answer, digest, review_key, reusable


class PartnerTests(unittest.TestCase):
    def setUp(self):
        self.pages = {"own": "A", "peer": "## Flow\none\ntwo\n"}
        self.scope = PartnerPassage("own", "peer", "two", "second", "Different integration")
        self.order = dict(target="own", direct=[1], jobs=[1, 2], baseline=None, staged=digest("A"),
                          feedback=[], sources={"s": digest("src")}, full_source_review=True,
                          receipts={"job": digest("ok")}, scans="scan", support_sha256="support",
                          related={"raw": digest("evidence")}, merged_files={"own": digest("A")},
                          rules={"profile": "v1"}, rows_sha256="rows", delta_sha256="delta")

    def key(self, text, *, scopes=None, policy="rule", **changes):
        pages = dict(self.pages, peer=text)
        order = dict(self.order, concepts={n: digest(t) for n, t in pages.items()})
        order.update(changes)
        return review_key(order, pages, scopes=[self.scope] if scopes is None else scopes, policy=policy)

    def test_exact_pair_only(self):
        a = self.pages["peer"]
        b = a.replace("two", "second")
        self.assertEqual(self.key(a), self.key(b))
        self.assertNotEqual(self.key(a, scopes=[]), self.key(b, scopes=[]))
        self.assertNotEqual(self.key(a), self.key(b.replace("one", "changed")))
        self.assertNotEqual(self.key(a), self.key(b.replace("Flow", "Different")))
        for bad in ["", "two", a + "two\n", a + "second\n", a.replace("two", "two words")]:
            with self.assertRaises(ValueError):
                self.key(bad)

    def test_scoped_verdict_only(self):
        key = self.key(self.pages["peer"])
        data = dict(verdict="approved", pending=False, ownership_verified=True)
        self.assertTrue(reusable(key, key, **data))
        for changes in [dict(verdict="changes_requested"), dict(pending=True),
                        dict(ownership_verified=False)]:
            self.assertFalse(reusable(key, key, **dict(data, **changes)))
        self.assertFalse(reusable(None, None, **data))
        self.assertFalse(reusable(key, digest("other"), **data))

    def test_material_inputs(self):
        a = self.pages["peer"]
        key = self.key(a)
        for changes in [dict(sources={"s": "changed"}), dict(feedback=["open"]),
                        dict(receipts={}), dict(related={}), dict(policy="different"),
                        dict(rows_sha256="changed"), dict(baseline="other"), dict(jobs=[2, 1])]:
            self.assertNotEqual(key, self.key(a, **changes))
        for changes in [dict(concepts={"own": digest("A")}), dict(staged="b"),
                        dict(merged_files={"own": digest("A"), "peer": digest(a)}),
                        dict(scopes=[self.scope, self.scope]), dict(full_source_review=False),
                        dict(scopes=[PartnerPassage("other", "peer", "two", "x", "test")]),
                        dict(scopes=[PartnerPassage("own", "peer", "## Flow", "## New", "test")])]:
            with self.assertRaises(ValueError):
                self.key(a, **changes)


class StartupTests(unittest.TestCase):
    def setUp(self):
        self.warning = ("Codex could not update marketplace `claude-mem-local`: git clone marketplace source "
                        "timed out after 30s: Cloning into '/Users/redacted/.codex/.tmp/marketplaces/"
                        ".staging/marketplace-macos-redacted/checkout'...\nfatal: early EOF")
        self.records = [
            dict(type="thread.started", thread_id="ticket"), dict(type="turn.started"),
            dict(type="item.completed", item=dict(type="error", message=self.warning)),
            dict(type="item.completed", item=dict(type="agent_message", phase="final_answer",
                                                  text=json.dumps(dict(verdict="changes_requested")))),
            dict(type="turn.completed", usage=dict(input_tokens=2))]
        self.config = dict(expected_prompt=digest("p"), actual_prompt=digest("p"),
                           expected_session=digest("ticket"), exit_code=0, reaped=True, blocked=False,
                           validate=lambda x: x == {"verdict": "changes_requested"})

    def test_only_exact_diagnostics(self):
        result, warning = completed_answer(self.records, **self.config)
        self.assertEqual(warning, "marketplace_clone")
        self.assertEqual(result["verdict"], "changes_requested")
        self.assertEqual(completed_answer(self.records[:2]+self.records[3:], **self.config),
                         (result, None))
        for msg in [self.warning + "\nrate limited", "quota", "timeout", "unexpected tool",
                    self.warning.replace("claude-mem-local", "unknown"), "connection failed"]:
            records = deepcopy(self.records)
            records[2]["item"]["message"] = msg
            with self.assertRaises(ValueError):
                completed_answer(records, **self.config)

    def test_incomplete_or_unsafe(self):
        r = self.records
        for bad in [r[:-1], r[:3]+r[-1:], r[:4]+r[3:], r[:3]+r[2:], r[:2]+r[3:4]+r[2:3]+r[4:],
                    r[:-1]+[dict(type="turn.failed")], r+[dict(type="error")]]:
            with self.assertRaises(ValueError):
                completed_answer(bad, **self.config)
        for fields in [dict(type="command_execution"), dict(type="mcp_tool_call"),
                       dict(phase="commentary"), dict(text="{"), dict(text="[]"),
                       dict(text='{"verdict":0,"verdict":"changes_requested"}')]:
            records = deepcopy(r)
            records[3]["item"].update(fields)
            with self.assertRaises(ValueError):
                completed_answer(records, **self.config)
        for bad in [dict(exit_code=2), dict(reaped=False), dict(blocked=True),
                    dict(actual_prompt="drift"), dict(expected_session="other"),
                    dict(validate=lambda a: False)]:
            with self.assertRaises(ValueError):
                completed_answer(r, **dict(self.config, **bad))


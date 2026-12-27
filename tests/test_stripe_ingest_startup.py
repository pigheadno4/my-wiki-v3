"""Offline examples for the two Stripe preflight checks."""

import sys
import tempfile
import unittest
from pathlib import Path

from scripts import stripe_ingest_preflight as checks


class StartupTests(unittest.TestCase):
    def run_server(self, code, timeout=3):
        with tempfile.TemporaryDirectory() as cwd:
            return checks.handshake([sys.executable, "-c", code], Path(cwd), timeout)

    def test_only_initialize_and_exit(self):
        result = self.run_server("""
import sys, json
request = json.loads(sys.stdin.readline())
assert request['method'] == 'initialize' and 'prompt' not in request['params']
print(json.dumps(dict(id=request['id'], result=dict(userAgent='test'))), flush=True)
assert sys.stdin.read() == ''
""")
        self.assertTrue(result["ready"], result)

    def test_successful_exit_alone_cannot_admit_workers(self):
        for line in ('{}', 'bad json', '{"id":1,"error":"no"}',
                     '{"id":2,"result":{"userAgent":"test"}}'):
            with self.subTest(line=line):
                result = self.run_server(f"input();print({line!r})")
                self.assertFalse(result["ready"])

    def test_signal_even_with_reply_and_zero_exit(self):
        result = self.run_server("""
import sys
input()
print('attempt to write a readonly database',file=sys.stderr)
print('{"id":1,"result":{"userAgent":"test"}}')
""")
        self.assertEqual(result["failure"], "local_permissions")

    def test_deadline_and_missing_launcher(self):
        self.assertEqual(self.run_server("import time; time.sleep(5)", .15)["failure"], "timeout")
        self.assertFalse(checks.handshake(["/no/such/launcher"], Path.cwd())["ready"])

    def test_duplicate_owner_includes_aliases_preserves_headings(self):
        content = b"""- [[source-stripe-taxes#Setup]]
- [[source-stripe-taxes]] - current
- [[source-stripe-elsewhere]] - see [[source-stripe-taxes]]
- [[wiki/sources/source-stripe-taxes.md|Old title]]
- [[source-stripe-elsewhere]]
"""
        scan = checks.scan_index(content)
        routes = {"entries": [{"target": "wiki/sources/source-stripe-taxes.md",
                               "approved_disposition": "raw_reference"}]}
        self.assertEqual(checks.conflicts(scan, routes, content), {"source-stripe-taxes": [2, 4]})
        routes["entries"][0]["target"] = "wiki/sources/source-stripe-other.md"
        self.assertEqual(checks.conflicts(scan, routes, content), {})
        with self.assertRaisesRegex(ValueError, "changed"):
            checks.conflicts(scan, routes, content + b"\n")

    def test_invalid_scope(self):
        with self.assertRaises(ValueError):
            checks.scan_index(b"# empty")
        content = b"- [[source-stripe-source]]"
        for entries in ([], [{"target": "new"}], [{"target": "other/source-stripe-z.md"}]):
            with self.assertRaises(ValueError):
                checks.conflicts(checks.scan_index(content), {"entries": entries}, content)

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import fetch_stripe as stripe


class StripeCollectionTests(unittest.TestCase):
    def test_latest_prior_uses_numeric_same_day_revision(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'raw').mkdir()
            for suffix in ['', '-r2', '-r10']:
                (root / 'raw' / ('stripe-a-2026-11-07' + suffix + '.md')).write_text(
                    '<!-- Source URL: https://docs.stripe.com/a -->\n<!-- Fetched: 2026-11-07 -->\n\n# A\nRevision ' + suffix)
            with patch.object(stripe, 'ROOT', root):
                index, missing = stripe.prior_index()
            self.assertEqual(index['https://docs.stripe.com/a'].name, 'stripe-a-2026-11-07-r10.md')
            self.assertEqual(missing, [])

    def test_union_skips_instruction_header_and_retains_memberships(self):
        llms = '[SDK](https://npmjs.com/x)\n## Docs\n[A](/payments/a.md)\n[B](/billing/b)'
        records = stripe.reconcile(llms, ['https://docs.stripe.com/payments/a',
                                         'https://docs.stripe.com/connect/c'])
        selected = {r['canonical_url']: r for r in records if r['selected']}
        self.assertEqual(set(selected), {'https://docs.stripe.com/payments/a',
                                        'https://docs.stripe.com/billing/b',
                                        'https://docs.stripe.com/connect/c'})
        self.assertEqual(selected['https://docs.stripe.com/payments/a']['memberships'],
                         ['llms', 'sitemap'])

    def test_queries_are_retained_for_review_and_locales_assets_excluded(self):
        records = stripe.reconcile('## Docs\n[A](/a?unknown=web#x)\n',
                                  ['https://docs.stripe.com/fr/a',
                                   'https://docs.stripe.com/a?locale=ja-JP',
                                   'https://docs.stripe.com/a.png'])
        reasons = {r['canonical_url']: r['exclusion_reason'] for r in records}
        self.assertEqual(reasons['https://docs.stripe.com/a?unknown=web'],
                         'query-identity-needs-review')
        self.assertEqual(reasons['https://docs.stripe.com/a?locale=ja-JP'], 'non-English')
        self.assertEqual(reasons['https://docs.stripe.com/fr/a'], 'non-English')
        self.assertEqual(reasons['https://docs.stripe.com/a.png'], 'asset-or-non-document')

    def test_llms_trailing_punctuation_is_not_a_document_identity(self):
        records = stripe.reconcile('## Docs\n[T](https://docs.stripe.com/treasury/connect.md))', [])
        self.assertEqual(records[0]['canonical_url'], 'https://docs.stripe.com/treasury/connect')

    def test_platform_and_ui_variants_remain_distinct_selected_targets(self):
        records = stripe.reconcile('## Docs\n[A](/a?platform=ios)\n[B](/a?platform=android)', [])
        self.assertEqual(len(records), 2)
        self.assertTrue(all(r['selected'] for r in records))
        self.assertEqual({r['fetch_url'] for r in records},
                         {'https://docs.stripe.com/a.md?platform=ios', 'https://docs.stripe.com/a.md?platform=android'})

    def test_localized_markdown_is_rejected_even_when_title_is_English(self):
        body = ('# Stripe Directory\n\nタスクに適した外部プロバイダーを見つけて利用します。' * 5).encode()
        self.assertEqual(stripe.validate_body(body, 'https://docs.stripe.com/a.md',
                                             'https://docs.stripe.com/a.md', 'text/plain'), 'non-English-body')

    def test_sitemap_index_is_distinguished_from_urlset_and_malformed_fails(self):
        kind, urls = stripe.parse_xml('<sitemapindex><sitemap><loc>https://docs.stripe.com/s1.xml</loc></sitemap></sitemapindex>')
        self.assertEqual((kind, urls), ('index', ['https://docs.stripe.com/s1.xml']))
        with self.assertRaises(ValueError):
            stripe.parse_xml('<html><body>Error</body></html>')

    def test_markdown_rejects_shells_error_pages_and_unrelated_redirects(self):
        for body, final in [(b'<html><h1>Not found</h1></html>', 'https://docs.stripe.com/a.md'),
                            (b'# Page not found\nTry another page.', 'https://docs.stripe.com/a.md'),
                            (b'# Good\nA real documentation body.', 'https://docs.stripe.com/other.md')]:
            self.assertIsNotNone(stripe.validate_body(body, 'https://docs.stripe.com/a.md', final, 'text/plain'))
        self.assertIsNone(stripe.validate_body(b'# Good\nUseful docs and a complete paragraph.\n',
                                             'https://docs.stripe.com/a.md',
                                             'https://docs.stripe.com/a.md', 'text/markdown'))

    def test_markdown_with_HTML_code_example_is_not_an_HTML_shell(self):
        body = b'# Checkout\n\nUse this form:\n\n```html\n<html><head><title>Checkout</title></head><body>Example</body></html>\n```\n'
        self.assertIsNone(stripe.validate_body(body, 'https://docs.stripe.com/a.md',
                                             'https://docs.stripe.com/a.md', 'text/markdown'))

    def test_cli_reference_starting_at_heading_two_is_valid_markdown(self):
        body = b'## tools search\n\nSearch supported operations by keyword.\n\n**Command:** `stripe tools search`\n'
        self.assertIsNone(stripe.validate_body(body, 'https://docs.stripe.com/cli/tools/search.md',
                                             'https://docs.stripe.com/cli/tools/search.md', 'text/markdown'))

    def test_documentation_about_errors_and_CAPTCHA_is_not_an_error_response(self):
        body = b'# Error handling\n\nLearn to handle payment errors.\n\n## Error\n\nUse CAPTCHA to prevent automated attacks.\n'
        self.assertIsNone(stripe.validate_body(body, 'https://docs.stripe.com/error-handling.md',
                                             'https://docs.stripe.com/error-handling.md', 'text/markdown'))

    def test_same_day_changed_capture_is_immutable_and_unchanged_does_not_write(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            old = root / 'stripe-a-2026-11-07.md'
            old.write_text('<!-- Source URL: https://docs.stripe.com/a -->\n<!-- Fetched: 2026-11-07 -->\n\n# Old\nOld text.\n')
            prior = old.read_bytes()
            status, target = stripe.accept_raw(root, 'https://docs.stripe.com/a', b'# New\nNew text.\n', '2026-11-07', old)
            self.assertEqual(status, 'changed')
            self.assertNotEqual(target, old)
            self.assertEqual(old.read_bytes(), prior)
            count = len(list(root.iterdir()))
            status, same = stripe.accept_raw(root, 'https://docs.stripe.com/a', b'# New\nNew text.\n', '2026-11-08', target)
            self.assertEqual(status, 'unchanged')
            self.assertEqual(same, target)
            self.assertEqual(len(list(root.iterdir())), count)

    def test_slug_collision_cannot_overwrite_another_identity(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _, a = stripe.accept_raw(root, 'https://docs.stripe.com/a_b', b'# A\nDocs A.\n', '2026-11-07', None)
            _, b = stripe.accept_raw(root, 'https://docs.stripe.com/a-b', b'# B\nDocs B.\n', '2026-11-07', None)
            self.assertNotEqual(a, b)
            self.assertIn('Docs A.', a.read_text())


if __name__ == '__main__':
    unittest.main()

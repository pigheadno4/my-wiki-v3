import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import fetch_braintree as b


NONCE = b.BASE + 'docs/reference/request/payment-method-nonce/create'
PAYPAL = b.BASE + 'docs/guides/paypal/overview'


def picker_page(parent, groups):
    items = []
    for group, suffixes in groups:
        items.append(f'<li class="sdk-picker__menu-title">{group}</li>')
        for suffix in suffixes:
            path = (parent + '/' + suffix + '/').removeprefix(b.HOST)
            items.append(f'<li class="sdk-picker__item"><a href="{path}"><span>SDK</span></a></li>')
    return '<ul class="sdk-picker__list">' + ''.join(items) + '</ul>'


def markdown(url):
    slug = b.canonical(url).removeprefix(b.BASE)
    body = f'---\nslug: /{slug}/\n---\n# Example\n\n' + 'Implementation guidance. ' * 8
    return dict(status=200, url=url, content_type='text/markdown', body=body)


def missing(url):
    return dict(status=404, url=url, content_type='text/markdown', body='No document found.')


class BraintreeTests(unittest.TestCase):
    def test_full_run_checks_known_sdk_menu_when_parent_is_gone(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            child = NONCE + '/node'
            b.save_raw(root, child, markdown(b.md_url(child))['body'], '2026-09-16')
            def fetch(url):
                if url in (NONCE + '/', b.md_url(NONCE)):
                    return missing(url)
                if url == child + '/':
                    return dict(status=200, url=url, content_type='text/html',
                                body=picker_page(NONCE, [('Current', ['node', 'java', 'ruby'])]))
                return markdown(url)

            events = []
            r = b.collect_target(root, NONCE, '2026-12-26', fetch, events.append, {}, all_variants=True)
            self.assertEqual([v['url'] for v in r['variants']], [child, NONCE + '/java', NONCE + '/ruby'])
            self.assertEqual(r['picker']['sdk_pages'][0]['fetch_url'], child + '/')
            self.assertEqual(r['picker']['status'], 404)
            self.assertEqual(events[1]['state'], 'unchanged')

    def test_unlisted_redirect_requires_confirmed_canonical_and_never_guesses_siblings(self):
        for canonical in (NONCE + '/ruby', NONCE + '/php', PAYPAL):
            with self.subTest(canonical=canonical), tempfile.TemporaryDirectory() as tmp:
                def fetch(url):
                    if url == b.md_url(NONCE):
                        return missing(url)
                    if url == NONCE + '/':
                        return dict(status=200, url=NONCE + '/ruby/', content_type='text/html',
                                    body=f'<link rel="canonical" href="{canonical}/">')
                    return markdown(url)

                events = []
                r = b.collect_target(Path(tmp), NONCE, '2026-12-26', fetch,
                                     events.append, {}, all_variants=True)
                expected = [NONCE + '/ruby'] if canonical == NONCE + '/ruby' else []
                self.assertEqual([v['url'] for v in r['variants']], expected)
                self.assertEqual(len(events), 1 + len(expected))
                self.assertEqual(r['picker']['options'], {})

    def test_archived_sdk_is_revalidated_and_cannot_supply_a_different_page(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for sdk in ('node', 'ios/v7'):
                c = NONCE + '/' + sdk
                b.save_raw(root, c, markdown(b.md_url(c))['body'], '2026-09-16')
            def fetch(url):
                if url == b.md_url(NONCE):
                    return missing(url)
                if url == NONCE + '/':
                    return dict(status=200, url=NONCE + '/ruby/', content_type='text/html',
                                body=f'<link rel="canonical" href="{NONCE}/ruby/">')
                if url == NONCE + '/node/':
                    return dict(status=200, url=url, content_type='text/html', body='<h1>Client</h1>')
                if url == NONCE + '/ios/v7/':
                    return dict(status=200, url=PAYPAL + '/', content_type='text/html',
                                body=picker_page(NONCE, [('Other', ['java'])]))
                return markdown(url)

            r = b.collect_target(root, NONCE, '2026-12-26', fetch, lambda e: None, {}, all_variants=True)
            self.assertEqual({v['url'] for v in r['variants']}, {NONCE + '/node', NONCE + '/ruby'})

    def test_short_sdk_availability_notice_requires_slug_and_substantive_text(self):
        url = b.md_url(NONCE + '/node')
        prefix = '---\nslug: /' + b.canonical(url).removeprefix(b.BASE) + '/\n---\n'
        notice = '# Proxy Servers\n\n**AVAILABILITY**\nProxy configuration is not available in the Node SDK.'
        response = dict(markdown(url), body=prefix + notice)
        self.assertEqual(b.validate(response, url), prefix + notice)
        for bad in [notice, prefix + '# Proxy Servers\n**AVAILABILITY**\n-\n-',
                    prefix + '# Result\n##### Returned within the following response objects:\n-\n-']:
            with self.assertRaises(ValueError):
                b.validate(dict(response, body=bad), url)

    def test_full_collection_keeps_direct_markdown_and_every_listed_sdk(self):
        for parent in (PAYPAL, b.BASE + 'docs/start/hello-server',
                       b.BASE + 'docs/deprecated/transparent-redirect/create-cc'):
            with self.subTest(parent=parent), tempfile.TemporaryDirectory() as tmp:
                def fetch(url):
                    if url == parent + '/':
                        return dict(status=200, url=url, content_type='text/html',
                                    body=picker_page(parent, [('Current', ['ruby', 'node'])]))
                    return markdown(url)

                events = []
                result = b.collect_target(Path(tmp), parent, '2026-12-26', fetch,
                                          events.append, {}, all_variants=True)
                self.assertEqual(result['state'], 'collected')
                self.assertEqual([v['url'] for v in result['variants']],
                                 [parent, parent + '/node', parent + '/ruby'])
                self.assertEqual([e['stage'] for e in events], [1, 2, 3])

    def test_full_collection_never_guesses_from_a_valid_base_or_new_section(self):
        for parent, status, direct in [(NONCE, 200, True), (NONCE, 404, True),
                                       (b.BASE + 'docs/start/hello-server', 404, False)]:
            with self.subTest(parent=parent, status=status), tempfile.TemporaryDirectory() as tmp:
                calls = []
                def fetch(url):
                    calls.append(url)
                    if url == parent + '/':
                        return dict(status=status, url=url, content_type='text/html', body='<h1>Guide</h1>')
                    return markdown(url) if direct else missing(url)

                result = b.collect_target(Path(tmp), parent, '2026-12-26', fetch,
                                          lambda e: None, {}, all_variants=True)
                self.assertEqual(calls, [b.md_url(parent), parent + '/'])
                self.assertEqual(result['state'], 'collected' if direct else 'failed')
                self.assertEqual('error' in result['picker'], status == 404)

    def test_full_collection_skips_qualified_and_non_sdk_sections(self):
        for url in [NONCE + '/ruby', PAYPAL + '/ios/v6', b.BASE + 'articles/overview',
                    b.BASE + 'graphql/guides', b.BASE + 'in-person/overview']:
            with self.subTest(url=url), tempfile.TemporaryDirectory() as tmp:
                calls = []
                def fetch(request):
                    calls.append(request)
                    return markdown(request)

                b.collect_target(Path(tmp), url, '2026-12-26', fetch, lambda e: None, {}, all_variants=True)
                self.assertEqual(calls, [b.md_url(url)])

    def test_server_picker_collects_siblings_even_after_node_succeeds(self):
        languages = ['java', 'dotnet', 'node', 'php', 'python', 'ruby']
        html = picker_page(NONCE, [('Current Braintree Languages', languages)])
        calls, events, cache = [], [], {}

        def fetch(url):
            calls.append(url)
            if url == b.md_url(NONCE):
                return missing(url)
            if url == NONCE + '/':
                return dict(status=200, url=NONCE + '/ruby/', content_type='text/html', body=html)
            return markdown(url)

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            result = b.collect_target(root, NONCE, '2026-12-26', fetch, events.append, cache)
            self.assertEqual(result['state'], 'recovered')
            self.assertEqual({v['url'] for v in result['variants']}, {NONCE + '/' + lang for lang in languages})
            self.assertEqual([e['stage'] for e in events], [1, 2, 3, 3, 3, 3, 3])
            self.assertEqual(events[1]['candidate'], NONCE + '/node')
            self.assertEqual(len(list(root.rglob('*.md'))), 6)
            self.assertFalse(list(root.rglob('create-*.md')))
            again = b.collect_target(root, NONCE + '/java', '2026-12-26', fetch, events.append, cache)
            self.assertEqual(again['state'], 'collected')
            self.assertTrue(events[-1]['cached'])
            self.assertEqual(len(calls), 8)

    def test_overview_picker_preserves_release_groups_and_partial_failure(self):
        groups = [('Current Braintree SDKs', ['ios/v7', 'android/v5', 'javascript/v3']),
                  ('Pre-release versions', ['javascript/v4']),
                  ('Previous Versions', ['ios/v6', 'android/v4', 'javascript/v2'])]

        def fetch(url):
            if url == PAYPAL + '/':
                return dict(status=200, url=PAYPAL + '/javascript/v3/', content_type='text/html',
                            body=picker_page(PAYPAL, groups))
            if url.rstrip('/') in (b.md_url(PAYPAL), b.md_url(PAYPAL + '/ios/v6')):
                return missing(url)
            return markdown(url)

        with tempfile.TemporaryDirectory() as tmp:
            events = []
            result = b.collect_target(Path(tmp), PAYPAL, '2026-12-26', fetch, events.append, {})
            variants = {v['url']: v for v in result['variants']}
            self.assertEqual(result['state'], 'recovered')
            self.assertEqual(len(variants), 6)
            self.assertEqual(variants[PAYPAL + '/javascript/v4']['sdk_group'], 'Pre-release versions')
            self.assertEqual(variants[PAYPAL + '/android/v4']['sdk_group'], 'Previous Versions')
            self.assertEqual(result['failed_variants'], [PAYPAL + '/ios/v6'])
            self.assertEqual([e['stage'] for e in events], [1] + [3] * 7)
            self.assertTrue(variants[PAYPAL + '/javascript/v2']['raw_path'].endswith(
                'guides/paypal/overview/javascript/v2-2026-12-26.md'))

    def test_picker_uses_only_safe_same_page_options_and_handles_new_versions(self):
        other = b.BASE + 'docs/guides/other/overview'
        html = (f'<a href="{PAYPAL}/ios/v6/">outside</a>'
                + picker_page(other, [('Current', ['android/v5'])])
                + picker_page(PAYPAL, [('Current', ['ios/v9', 'ios/v9', 'phthon',
                                                      'android/v5/extra', 'javascript/v4?q=1',
                                                      'java/../ruby', 'node'])]))
        html = html.replace('/braintree/docs/guides/paypal/overview/node/',
                            'https://example.org/braintree/docs/guides/paypal/overview/node/')
        options = b.picker_options(PAYPAL, html)
        self.assertEqual(options, {PAYPAL + '/ios/v9': 'Current'})

    def test_no_expansion_for_successful_or_already_qualified_targets(self):
        for parent in [PAYPAL, NONCE + '/ruby', PAYPAL + '/ios/v7', b.BASE + 'graphql/reference']:
            with self.subTest(parent=parent), tempfile.TemporaryDirectory() as tmp:
                calls = []
                def fetch(url):
                    calls.append(url)
                    return markdown(url) if parent == PAYPAL else missing(url)
                result = b.collect_target(Path(tmp), parent, '2026-12-26', fetch, lambda e: None, {})
                # A missing qualified export may check its own HTML, never other SDKs.
                html = [parent + '/'] if parent.endswith(('/ruby', '/ios/v7')) else []
                self.assertEqual(calls, [b.md_url(parent)] + html)
                self.assertIsNone(result['picker'])

    def test_unrelated_picker_redirect_cannot_supply_an_overview(self):
        def fetch(url):
            if url == b.md_url(PAYPAL):
                return missing(url)
            return dict(status=200, url=NONCE + '/ruby/', content_type='text/html',
                        body=picker_page(PAYPAL, [('Current', ['ios/v7'])]))
        with tempfile.TemporaryDirectory() as tmp:
            events = []
            result = b.collect_target(Path(tmp), PAYPAL, '2026-12-26', fetch, events.append, {})
            self.assertEqual(result['state'], 'failed')
            self.assertEqual(len(events), 1)
            self.assertIn('redirect', result['picker']['error'])

    def test_unavailable_picker_does_not_trigger_guesses_on_rate_limit_or_wrong_page(self):
        for status, final in [(429, NONCE), (404, PAYPAL), (200, NONCE)]:
            with self.subTest(status=status), tempfile.TemporaryDirectory() as tmp:
                calls = []

                def fetch(url):
                    calls.append(url)
                    if url == b.md_url(NONCE):
                        return missing(url)
                    return dict(status=status, url=final, content_type='text/html',
                                body='<a href="' + NONCE + '/node/">Related link</a>')

                result = b.collect_target(Path(tmp), NONCE, '2026-12-26', fetch, lambda e: None, {})
                self.assertEqual(result['state'], 'failed')
                self.assertIn('error', result['picker'])
                self.assertEqual(calls, [b.md_url(NONCE), NONCE + '/'])

    def test_sdk_fallback_rejects_the_default_language_at_another_language_url(self):
        def fetch(url):
            if url == NONCE + '/':
                return dict(status=200, url=NONCE + '/ruby/', content_type='text/html',
                            body=picker_page(NONCE, [('Current', ['java', 'ruby'])]))
            if url == b.md_url(NONCE):
                return missing(url)
            return dict(markdown(b.md_url(NONCE + '/ruby')), url=url)

        with tempfile.TemporaryDirectory() as tmp:
            events = []
            result = b.collect_target(Path(tmp), NONCE, '2026-12-26', fetch, events.append, {})
            self.assertEqual([v['url'] for v in result['variants']], [NONCE + '/ruby'])
            self.assertEqual(result['failed_variants'], [NONCE + '/java'])
            self.assertIn('body slug', events[1]['error'])
            self.assertFalse(list(Path(tmp).rglob('java-*.md')))

    def test_folded_sdk_slug_must_still_match_the_requested_page(self):
        url = b.md_url(PAYPAL + '/javascript/v4')
        response = markdown(url)
        response['body'] = response['body'].replace('slug: /', 'slug: >-\n  /')
        self.assertEqual(b.validate(response, url), response['body'])
        with self.assertRaises(ValueError):
            b.validate(dict(response, body=response['body'].replace('/v4/', '/v3/')), url)

    def test_inventory_keeps_in_person_docs_without_sdk_fallbacks(self):
        url = b.HOST + '/braintree/in-person/about/technical-overview'
        self.assertEqual(b.canonical(url + '/'), url)
        self.assertEqual(b.fallbacks(url, 2), [])

    def test_inventory_unions_sources_and_deduplicates_fragments(self):
        rows = b.inventory('- [A](/braintree/docs/start/overview#one)\n- [B](/braintree/docs/start/overview#two)',
                           '<urlset><url><loc>https://developer.paypal.com/braintree/docs/start/overview</loc></url><url><loc>https://developer.paypal.com/braintree/articles/control-panel/overview</loc></url></urlset>')
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[1]['sources'], ['llms', 'sitemap'])

    def test_route_candidates_do_not_mutate_explicit_sdk_or_articles(self):
        base = b.HOST + '/braintree/docs/guides/credit-cards/client-side'
        self.assertEqual(b.fallbacks(base, 2), [base + '/node'])
        self.assertEqual(b.fallbacks(base, 3), [base + '/ios/v7', base + '/javascript/v3', base + '/android/v5'])
        self.assertEqual(b.fallbacks(base + '/ios/v7', 2), [])
        self.assertEqual(b.fallbacks(b.HOST + '/braintree/articles/control-panel/overview', 2), [])
        self.assertEqual(b.md_url(base), b.HOST + '/braintree/md/docs/guides/credit-cards/client-side')

    def test_scope_rejects_external_query_traversal_and_placeholders(self):
        for url in ['https://example.com/braintree/docs/a', '/braintree/docs/../a',
                    '/braintree/docs/%2e%2e/a', '/braintree/docs/$', '/braintree/docs/a?version=2']:
            with self.subTest(url=url), self.assertRaises(ValueError):
                b.canonical(url)

    def test_validation_rejects_html_title_only_and_wrong_slug(self):
        url = b.HOST + '/braintree/docs/start/overview'
        for body in ['<!doctype html><html>error</html>', '# Overview',
                     '---\nslug: /docs/wrong/\n---\n# Title\n' + 'Useful details. ' * 20]:
            with self.subTest(body=body), self.assertRaises(ValueError):
                b.validate({'status': 200, 'url': b.md_url(url), 'content_type': 'text/markdown', 'body': body}, url)

    def test_versions_keep_bytes_and_unchanged_creates_no_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            u = b.HOST + '/braintree/docs/reference/request/transaction/sale/node'
            first = b.save_raw(root, u, '# Sale\n\nOriginal\r\n', '2026-09-16')
            data = (root / first['raw_path']).read_bytes()
            same = b.save_raw(root, u, '# Sale\n\nOriginal\r\n', '2026-09-16')
            self.assertEqual(same['state'], 'unchanged')
            changed = b.save_raw(root, u, '# Sale\n\nUpdated\n', '2026-09-16')
            self.assertTrue(changed['raw_path'].endswith('node-2026-09-16-r2.md'))
            self.assertEqual((root / first['raw_path']).read_bytes(), data)

    def test_recovery_keeps_three_variants_and_failure_receipts(self):
        parent = b.HOST + '/braintree/docs/guides/credit-cards/client-side'
        def fetch(url):
            good = any(url.endswith(s) for s in ('/ios/v7', '/javascript/v3', '/android/v5'))
            return {'status': 200 if good else 404, 'url': url, 'content_type': 'text/markdown',
                    'body': '# Guide\n\n' + 'Implementation guidance. ' * 15 if good else 'No document found.'}
        with tempfile.TemporaryDirectory() as tmp:
            events = []
            result = b.collect_target(Path(tmp), parent, '2026-09-16', fetch, events.append, {})
            self.assertEqual(result['state'], 'recovered')
            self.assertEqual(len(result['variants']), 3)
            self.assertEqual([x['stage'] for x in events], [1, 2, 3, 3, 3])
            self.assertEqual(sum(x['state'] == 'failed' for x in events), 2)
            self.assertEqual(len(list((Path(tmp) / 'raw/braintree').rglob('*.md'))), 3)


if __name__ == '__main__':
    unittest.main()

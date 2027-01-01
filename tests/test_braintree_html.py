import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import fetch_braintree as b

PARENT = b.BASE + 'docs/reference/response/address'
NODE = PARENT + '/node'
START = b.BASE + 'docs/start/tutorial-hosted-fields-node'
FIELDS = """
<div class="api-table-row">
  <div class="api-field"><code>customerId</code><span class="type">String</span></div>
  <div class="api-definition">Identifier of the customer associated with this address.</div>
</div>
<table><tr><th>Code</th><th>Meaning</th></tr><tr><td>A</td><td>Example</td></tr></table>
"""
TABS = """
<div class="styles_tab_container">
  <ol><li class="styles_tab_list_item styles_tab_list_active">Callback</li>
      <li class="styles_tab_list_item">Promise</li></ol>
  <pre><code class="language-javascript">first();<br/>next();</code></pre>
</div>
"""
GROUPS = [[{'label': 'Callback', 'lang': 'javascript', 'code': 'first();\nnext();'},
           {'label': 'Promise', 'lang': 'javascript', 'code': 'await first();'}]]


def exported(url, status=404, body='No document found'):
    return {'status': status, 'url': b.md_url(url), 'content_type': 'text/markdown', 'body': body}


def article(url, content=FIELDS, *, active='Node.js', slug=None, identity=None):
    picker = ''
    if active:
        picker = f"""<div class="page-header__picker"><ul class="sdk-picker__list">
        <li><a href="{url}/"><span class="sdk-picker__link is-active">{active}</span></a></li>
        </ul></div>"""
    doc = {'content': {'slug': '/' + (slug or url).removeprefix(b.BASE) + '/'}}
    context = {'state': {'loaderData': {'routes/braintree/docs/$': doc}}}
    html = f"""<link rel="canonical" href="{identity or url}/">
        <article><div class="main-article-content"><section>
        <h1>Address</h1>{picker}{content}</section>
        <nav class="right-nav-container">Navigation</nav></div></article>
        <script>window.__remixContext = {json.dumps(context)};</script>"""
    return {'status': 200, 'url': url + '/', 'content_type': 'text/html', 'body': html}


class HTMLFallbackTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def collect(self, url, md, html, **kwargs):
        calls, events = [], []

        def fetch(u):
            calls.append(u)
            return md if '/braintree/md/' in u else html

        result = b.collect_target(self.root, url, '2026-12-26', fetch, events.append, {},
                                  all_variants=True, **kwargs)
        return result, events, calls

    def test_official_export_wins_and_network_or_identity_failures_do_not_fall_back(self):
        valid = exported(NODE, 200, '# Address\n\n' + 'Published documentation. ' * 8)
        for md in (valid, exported(NODE, 429), exported(NODE, 503),
                   dict(valid, url=b.md_url(PARENT + '/ruby')),
                   dict(valid, body='---\nslug: /docs/wrong/\n---\n' + valid['body']),
                   dict(valid, body='# Access denied'), dict(valid, content_type='text/html')):
            with self.subTest(md=md):
                result, _, calls = self.collect(NODE, md, article(NODE))
                self.assertEqual(calls, [b.md_url(NODE)])
                self.assertEqual(result['state'], 'collected' if md is valid else 'failed')

    def test_missing_or_empty_export_preserves_fields_tables_provenance_and_reuses_bytes(self):
        for state, md in [('new', exported(NODE)), ('unchanged', exported(NODE, 200, '# Address'))]:
            result, events, calls = self.collect(NODE, md, article(NODE))
            self.assertEqual(result['state'], 'collected')
            self.assertEqual(calls, [b.md_url(NODE), NODE + '/'])
            event = events[0]
            self.assertEqual(event['state'], state)
            self.assertEqual(event['source_format'], 'html')
            self.assertEqual(event['html']['field_rows'], 1)
            self.assertEqual(event['html']['tables'], 1)
            self.assertIn('markdown_error', event)
            body = (self.root / event['raw_path']).read_text()
            for term in ['HTML fallback', '`customerId`', 'String', '| A | Example |']:
                self.assertIn(term, body)
            for term in ['Navigation', '<script>', 'sdk-picker', 'preview']:
                self.assertNotIn(term, body)
        self.assertEqual(len(list(self.root.rglob('*.md'))), 1)

    def test_html_identity_or_empty_content_rejection(self):
        for response in (article(NODE, ''), article(NODE, active='Java'), article(NODE, active=''),
                         article(NODE, slug=START), article(NODE, identity=START),
                         dict(article(NODE), status=404), dict(article(NODE), url=START),
                         dict(article(NODE), content_type='text/plain'),
                         dict(article(NODE), body='<html>Access denied</html>')):
            with self.subTest(html=response):
                result, _, _ = self.collect(NODE, exported(NODE), response)
                self.assertEqual(result['state'], 'failed')
        self.assertFalse(list(self.root.rglob('*.md')))

    def test_unqualified_page_reuses_menu_request_and_keeps_alternate_code(self):
        html = article(START, FIELDS + TABS, active='')
        result, events, calls = self.collect(START, exported(START), html, tab_reader=lambda _: GROUPS)
        self.assertEqual(result['state'], 'collected')
        self.assertEqual(calls, [b.md_url(START), START + '/'])
        self.assertEqual(events[0]['html']['alternate_blocks'], 1)
        body = (self.root / events[0]['raw_path']).read_text()
        self.assertIn('first();\nnext();', body)
        self.assertIn('await first();', body)

    def test_field_without_a_type_does_not_gain_a_separator(self):
        html = article(NODE, FIELDS.replace('>String</span>', '> </span>'))
        _, events, _ = self.collect(NODE, exported(NODE), html)
        text = (self.root / events[0]['raw_path']).read_text()
        self.assertIn('#### `customerId`\n\n', text)

    def test_incomplete_or_mismatched_tabs_reject_the_entire_document(self):
        for tabs in [[], [GROUPS[0][:1]], [[dict(GROUPS[0][0], code='wrong'), GROUPS[0][1]]]]:
            result, _, _ = self.collect(NODE, exported(NODE), article(NODE, FIELDS + TABS),
                                        tab_reader=lambda _: tabs)
            self.assertEqual(result['state'], 'failed')
        self.assertFalse(list(self.root.rglob('*.md')))

    def test_no_default_language_under_parent_and_never_fetch_html_for_guesses(self):
        child = article(NODE)
        def fetch(url):
            if '/md/' in url:
                return exported(b.canonical(url))
            return child

        events = []
        result = b.collect_target(self.root, PARENT, '2026-12-26', fetch, events.append, {},
                                  all_variants=True)
        self.assertEqual(result['state'], 'recovered')
        self.assertEqual([v['url'] for v in result['variants']], [NODE])
        unknown = b.BASE + 'docs/reference/response/unknown'
        result, _, calls = self.collect(unknown, exported(unknown), dict(child, status=404, url=unknown + '/'))
        self.assertEqual(result['state'], 'failed')
        self.assertEqual([x for x in calls if '/md/' not in x], [unknown + '/'])

    def test_markdown_only_keeps_original_failure(self):
        result, _, calls = self.collect(NODE, exported(NODE), article(NODE), html_fallback=False)
        self.assertEqual(result['state'], 'failed')
        self.assertEqual(calls, [b.md_url(NODE)])

    def test_fx_directory_spelling_is_portable_and_keeps_published_url_case(self):
        for slug in ('fxaaS/overview', 'fxaas/reference', 'fxaas/integration/node'):
            url = b.BASE + 'docs/guides/' + slug
            saved = b.save_raw(self.root, url, '# FX\n\nContent', '2026-12-26')
            self.assertIn('/guides/fxaaS/', saved['raw_path'])
            self.assertIn(url, (self.root / saved['raw_path']).read_text())
            same = b.save_raw(self.root, url, '# FX\n\nContent', '2026-12-26')
            self.assertEqual(same['state'], 'unchanged')
        with self.assertRaises(ValueError):
            b.save_raw(self.root, b.BASE + 'docs/guides/fxaas/overview', 'other', '2026-12-26')


if __name__ == '__main__':
    unittest.main()

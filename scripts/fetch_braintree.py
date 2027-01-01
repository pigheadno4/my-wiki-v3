#!/usr/bin/env python3
"""Braintree documentation only: discover, then explicit smoke/full collection.

Serial, single-writer collector. Never ingests or overwrites accepted raw.
"""
import argparse
import datetime as dt
import hashlib
import json
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote

import braintree_html
from collection_versions import DATED_RE, classify_candidate, latest_prior, next_target

ROOT = Path(__file__).resolve().parents[1]
HOST = 'https://developer.paypal.com'
BASE = HOST + '/braintree/'
SMOKE = [BASE + p for p in (
    'articles/control-panel/overview', 'docs/start/overview',
    'docs/reference/request/payment-method-nonce/create',
    'docs/guides/paypal/overview', 'graphql/guides')]
SERVER_SDK = r'(?:node|java|dotnet|php|python|ruby)'
CLIENT_SDK = r'(?:ios|javascript|android)'
SDK_SUFFIX = re.compile(rf'(?:{SERVER_SDK}|{CLIENT_SDK}/v[1-9]\d*)')


def canonical(url):
    if any(x in ('.', '..') for x in unquote(urlsplit(url).path).split('/')):
        raise ValueError('unsafe path: ' + url)
    p = urlsplit(urljoin(HOST, url))
    path = unquote(p.path).rstrip('/')
    if (p.scheme != 'https' or p.netloc != 'developer.paypal.com' or p.query
            or not path.startswith('/braintree/')
            or any(x in ('.', '..', '$') for x in path.split('/'))
            or not re.fullmatch(r'/[A-Za-z0-9_./-]+', path)):
        raise ValueError('out-of-scope or ambiguous URL: ' + url)
    path = path.replace('/braintree/md/', '/braintree/', 1)
    return HOST + path


def md_url(url):
    return canonical(url).replace('/braintree/', '/braintree/md/', 1)


def inventory(llms, sitemap):
    links = re.findall(r'^\s*-\s+\[[^\]]+\]\(([^)\s]+)\)', llms, re.M)
    tree = ET.fromstring(sitemap)
    if tree.tag.split('}')[-1] != 'urlset':
        raise ValueError('expected Braintree urlset; inspect changed discovery shape')
    locations = [e.text.strip() for e in tree.iter() if e.tag.split('}')[-1] == 'loc' and e.text]
    if not links or not locations:
        raise ValueError('empty discovery input')
    rows = {}
    for source, values in [('llms', links), ('sitemap', locations)]:
        for original in values:
            try:
                key = canonical(original)
                selected, reason = True, None
            except ValueError as exc:
                key, selected, reason = urljoin(HOST, original), False, str(exc)
            row = rows.setdefault(key, {'url': key, 'selected': selected, 'reason': reason, 'sources': [], 'original_urls': []})
            if source not in row['sources']:
                row['sources'].append(source)
            if original not in row['original_urls']:
                row['original_urls'].append(original)
    return [rows[k] for k in sorted(rows)]


def fetch(url):
    with tempfile.TemporaryDirectory() as tmp:
        dest = Path(tmp) / 'body'
        proc = subprocess.run(['curl', '-sS', '-L', '--max-redirs', '3', '--proto', '=https',
                               '--proto-redir', '=https', '--max-time', '35', '-o', str(dest),
                               '-w', '%{http_code}\n%{content_type}\n%{url_effective}', url],
                              capture_output=True, text=True, timeout=40)
        if proc.returncode:
            raise RuntimeError('curl error ' + str(proc.returncode) + ': ' + proc.stderr.strip()[:300])
        status, content_type, final = proc.stdout.split('\n', 2)
        return {'status': int(status), 'content_type': content_type.split(';')[0],
                'url': final, 'body': dest.read_bytes().decode('utf-8')}


class MissingMarkdown(ValueError):
    """An exact export is missing or empty. Other failures must not trigger HTML recovery."""


def validate(response, url):
    body = response['body']
    if response['status'] == 404 and response['url'].rstrip('/') == md_url(url):
        raise MissingMarkdown('HTTP 404')
    if response['status'] != 200:
        raise ValueError('HTTP ' + str(response['status']))
    if response['url'].rstrip('/') != md_url(url):
        raise ValueError('unexpected redirect identity')
    if response['content_type'] not in ('text/plain', 'text/markdown', 'text/x-markdown'):
        raise ValueError('not Markdown/plain-text')
    content = re.sub(r'\A---\r?\n.*?\r?\n---\r?\n', '', body, count=1, flags=re.S).strip()
    lines = [line for line in content.splitlines() if line.strip()]
    # Long SDK paths may be folded onto the next line in YAML front matter.
    slug = re.search(r'^slug:[ \t]*(?:[>|][-+]?\r?\n[ \t]+)?[\x27\x22]?([^\s\x27\x22]+)', body, re.M)
    if slug and canonical('/braintree/' + slug.group(1).lstrip('/')) != canonical(url):
        raise ValueError('body slug does not match candidate identity')
    # An SDK-specific availability notice can be the entire reference page.
    notice = (slug and len(lines) == 3 and lines[0].startswith('# ')
              and lines[1] == '**AVAILABILITY**' and len(lines[2]) >= 25
              and re.search(r'\bavailable\b.*\bSDK\b', lines[2], re.I))
    if (content.lower().startswith(('<html', '<!doctype'))
            or re.search(r'\A(?:#+\s*)?(?:access denied|forbidden|too many requests|captcha)', content, re.I)):
        raise ValueError('HTML or access error in Markdown response')
    if ((len(content) < 100 and not notice) or len(lines) < 2
            or re.search(r'\A(?:#+\s*)?(?:no document found|404\b|page not found)', content, re.I)):
        raise MissingMarkdown('empty, title-only, or error body')
    return body


def sdk_parent(url, *, all_variants=False):
    path = urlsplit(url).path
    prefixes = ('/braintree/docs/guides/', '/braintree/docs/reference/')
    if all_variants:
        prefixes += ('/braintree/docs/start/', '/braintree/docs/deprecated/')
    return (path.startswith(prefixes)
            and not re.search(rf'/(?:{SERVER_SDK}|{CLIENT_SDK}|v\d+)(?:/|$)', path))


def sdk_child(parent, url):
    return url.startswith(parent + '/') and SDK_SUFFIX.fullmatch(url[len(parent) + 1:]) is not None


class SDKPicker(HTMLParser):
    """Read only Braintree's SDK menu, never page navigation or code examples."""

    def __init__(self, parent):
        super().__init__()
        self.parent = parent
        self.options = {}
        self.canonicals = set()
        self.has_menu = False
        self.depth = 0
        self.in_title = False
        self.group = ''

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = (attrs.get('class') or '').split()
        if tag == 'link' and attrs.get('rel') == 'canonical' and attrs.get('href'):
            self.canonicals.add(attrs['href'].rstrip('/'))
        if tag == 'ul' and (self.depth or 'sdk-picker__list' in classes):
            self.has_menu = True
            self.depth += 1
        if not self.depth:
            return
        if tag == 'li':
            self.in_title = 'sdk-picker__menu-title' in classes
            if self.in_title:
                self.group = ''
        if tag == 'a' and attrs.get('href'):
            try:
                candidate = canonical(attrs['href'])
            except ValueError:
                return
            if sdk_child(self.parent, candidate):
                self.options.setdefault(candidate, ' '.join(self.group.split()))

    def handle_data(self, data):
        if self.in_title:
            self.group += data

    def handle_endtag(self, tag):
        if tag == 'li':
            self.in_title = False
        if tag == 'ul' and self.depth:
            self.depth -= 1
            if not self.depth:
                self.in_title = False
                self.group = ''


def parse_page(parent, html):
    parser = SDKPicker(parent)
    parser.feed(html)
    parser.close()
    return parser


def picker_options(parent, html):
    return parse_page(parent, html).options


def discover_picker(parent, getter, *, direct=False, sdk_url=None):
    """Discover SDK paths independently from any article conversion."""
    if sdk_url and not sdk_child(parent, sdk_url):
        raise ValueError('SDK page outside parent')
    info = {'fetch_url': (sdk_url or parent) + '/', 'attempt': 1, 'options': {}}
    try:
        response = getter(info['fetch_url'])
        info.update(status=response['status'], final_url=response['url'],
                    content_type=response['content_type'],
                    sha256=hashlib.sha256(response['body'].encode('utf-8')).hexdigest())
        final = response['url'].rstrip('/')
        if ((sdk_url and final != sdk_url) or (final != parent and not sdk_child(parent, final))):
            raise ValueError('unexpected SDK menu redirect')
        if response['status'] == 404 and not direct and not sdk_url and sdk_parent(parent):
            info['use_historical_probes'] = True
        if response['status'] != 200 or response['content_type'] != 'text/html':
            raise ValueError('SDK menu unavailable')
        page = parse_page(parent, response['body'])
        info['options'] = page.options
        if not page.has_menu and sdk_child(parent, final) and page.canonicals == {final}:
            info['canonical_sdk'] = final
        if not info['options'] and (not direct or page.has_menu):
            raise ValueError('no matching SDK links in menu')
    except (ValueError, RuntimeError, OSError, subprocess.TimeoutExpired) as exc:
        info['error'] = str(exc)[:500]
    return info


def storage_slug(url):
    """PayPal uses fxaaS for the overview and fxaas for the rest of the same directory."""
    slug = canonical(url).removeprefix(BASE)
    if slug.startswith('docs/guides/fxaas/'):
        return slug.replace('docs/guides/fxaas/', 'docs/guides/fxaaS/', 1)
    return slug


def prior_sdk_pages(root, parent):
    """Only exact, previously collected SDK routes for this unqualified parent."""
    raw = root / 'raw/braintree'
    folder = raw / storage_slug(parent)
    routes = {DATED_RE.sub('', path.relative_to(folder).as_posix())
              for pattern in ('*.md', '*/v*.md') for path in folder.glob(pattern)}
    for suffix in sorted(routes):
        if not SDK_SUFFIX.fullmatch(suffix):
            continue
        url = parent + '/' + suffix
        prior = latest_prior(raw, Path(storage_slug(url) + '.md'))
        with prior.open(encoding='utf-8') as stream:
            if stream.readline().strip() == '<!-- Source URL: ' + url + ' -->':
                yield url, prior.relative_to(root).as_posix()


def recover_sdk_menu(root, parent, picker, getter):
    """A missing parent can still have a live menu on a previously verified SDK page."""
    options, confirmed = {}, {}
    if picker.get('canonical_sdk'):
        confirmed[picker['canonical_sdk']] = 'canonical_redirect'
    for child, path in prior_sdk_pages(root, parent):
        if child in confirmed:
            continue
        page = discover_picker(parent, getter, sdk_url=child, direct=True)
        page['prior_raw_path'] = path
        picker.setdefault('sdk_pages', []).append(page)
        options.update(page['options'])
        if 'error' not in page:
            confirmed[child] = 'prior_sdk_page'
    if not options and confirmed:
        picker['confirmed_variants'] = confirmed
        return dict.fromkeys(confirmed)
    return options


def fallbacks(url, stage, options=None):
    if not sdk_parent(url, all_variants=options is not None):
        return []
    if options is not None:
        node = url + '/node'
        if stage == 2:
            return [node] if node in options else []
        return [child for child in options if child != node]
    # Historical probes when no picker is available. Never guess overview variants.
    if url.endswith('/overview'):
        return []
    suffixes = ['/node'] if stage == 2 else ['/ios/v7', '/javascript/v3', '/android/v5']
    return [url + suffix for suffix in suffixes]


def save_raw(root, url, body, date, *, discovery='llms.txt,sitemap.xml'):
    raw = root / 'raw/braintree'
    relative = Path(storage_slug(url) + '.md')
    prior = latest_prior(raw, relative)
    candidate = (f'<!-- Source URL: {url} -->\n<!-- Fetched: {date} -->\n'
                 f'<!-- Discovery: {discovery} -->\n\n' + body)
    previous = prior.read_bytes().decode('utf-8') if prior else None
    if previous is not None and not previous.startswith(f'<!-- Source URL: {url} -->\n'):
        raise ValueError('raw path belongs to a different source URL')
    state = classify_candidate(previous, candidate)
    if state == 'unchanged':
        target = prior
    else:
        target = next_target(raw, relative, date)
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open('xb') as output:
            output.write(candidate.encode('utf-8'))
    return {'state': state, 'raw_path': target.relative_to(root).as_posix(),
            'sha256': hashlib.sha256(target.read_bytes()).hexdigest()}


def recover_html(candidate, getter, event, tab_reader):
    info = event['html'] = {'fetch_url': candidate + '/', 'attempt': 1}
    response = getter(info['fetch_url'])
    info.update(status=response['status'], content_type=response['content_type'],
                final_url=response['url'], sha256=braintree_html.digest(response['body']))
    if info['status'] != 200 or info['content_type'] != 'text/html':
        raise ValueError('HTML article unavailable')
    if info['final_url'].rstrip('/') != candidate:
        raise ValueError('unexpected HTML redirect identity')
    suffix = re.search(r'/(' + SDK_SUFFIX.pattern + r')$', candidate)
    sdk = suffix[1] if suffix else None
    page = parse_page(candidate[:suffix.start()] if suffix else candidate, response['body'])
    if page.canonicals != {candidate} or (sdk and candidate not in page.options):
        raise ValueError('HTML canonical or SDK menu mismatch')
    body, facts = braintree_html.extract(response['body'], candidate, candidate.removeprefix(BASE),
                                         sdk, tab_reader=tab_reader)
    info.update(facts)
    return body


def collect_target(root, parent, date, getter, emit, cache, *, all_variants=False,
                   html_fallback=True, tab_reader=None):
    successes, failed_variants = [], []
    picker, options = None, None
    # A missing export may need both an article check and a menu lookup. Share that request.
    html_pages = {}

    def get_html(url):
        if url not in html_pages:
            try:
                html_pages[url] = getter(url)
            except (RuntimeError, OSError, subprocess.TimeoutExpired) as exc:
                html_pages[url] = exc
        response = html_pages[url]
        if isinstance(response, Exception):
            raise response
        return response

    for stage in (1, 2, 3):
        candidates = [parent] if stage == 1 else fallbacks(parent, stage, options)
        for candidate in candidates:
            fetch_url = md_url(candidate) + ('/' if options else '')
            event = {'target': parent, 'candidate': candidate, 'fetch_url': fetch_url, 'stage': stage}
            if candidate in cache:
                event.update(cache[candidate], cached=True)
            else:
                event['attempt'] = 1
                try:
                    response = getter(fetch_url)
                    event.update(status=response['status'], content_type=response['content_type'],
                                 final_url=response['url'], fetch_url=response.get('request', fetch_url))
                    try:
                        body = validate(response, candidate)
                        event['source_format'] = 'markdown'
                        saved = save_raw(root, candidate, body, date)
                    except MissingMarkdown as exc:
                        # Never manufacture HTML candidates from historical probes.
                        if not (html_fallback and candidate.startswith(BASE + 'docs/')
                                and (stage == 1 or options)):
                            raise
                        event['markdown_error'] = str(exc)
                        body = recover_html(candidate, get_html, event, tab_reader)
                        event['source_format'] = 'html'
                        saved = save_raw(root, candidate, body, date,
                                         discovery='Braintree HTML fallback (converted to Markdown)')
                    event.update(saved)
                except Exception as exc:
                    event.update(state='failed', error=str(exc)[:500])
                cache[candidate] = {k: v for k, v in event.items() if k not in ('target', 'candidate', 'stage')}
            if options:
                if options[candidate] is not None:
                    event['sdk_group'] = options[candidate]
                else:
                    event['sdk_source'] = picker['confirmed_variants'][candidate]
            emit(event)
            if event['state'] != 'failed':
                variant = {'url': candidate, 'raw_path': event['raw_path'], 'state': event['state']}
                for key in ('sdk_group', 'sdk_source', 'source_format'):
                    if key in event:
                        variant[key] = event[key]
                successes.append(variant)
            elif stage > 1:
                failed_variants.append(candidate)
        if stage == 1:
            if ((successes and not all_variants) or not sdk_parent(parent, all_variants=all_variants)
                    or event.get('status') not in (200, 404)):
                break
            picker = discover_picker(parent, get_html, direct=bool(successes))
            options = picker['options'] or None
            if (all_variants and not options and not successes
                    and (picker.get('use_historical_probes') or picker.get('canonical_sdk'))):
                options = recover_sdk_menu(root, parent, picker, get_html) or None
            if not options and (successes or not picker.get('use_historical_probes')):
                break
        elif successes and not options:
            break  # Node alone is sufficient only for the historical fallback probes.
    state = 'failed'
    if successes:
        state = 'collected' if successes[0]['url'] == parent else 'recovered'
    return {'target': parent, 'state': state, 'variants': successes,
            'failed_variants': failed_variants, 'picker': picker}


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('discover')
    collect = sub.add_parser('collect')
    collect.add_argument('--inventory', type=Path, required=True)
    collect.add_argument('--no-html-fallback', action='store_true',
                         help='keep SDK menu discovery but accept only official Markdown')
    mode = collect.add_mutually_exclusive_group(required=True)
    mode.add_argument('--smoke', action='store_true')
    mode.add_argument('--all', action='store_true', help='requires separate full-collection approval')
    args = parser.parse_args()
    stamp = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H%M%S%fZ')
    tracking = ROOT / 'tracking/collections/braintree'
    if args.command == 'discover':
        responses = {name: fetch(BASE + filename) for name, filename in [('llms', 'llms.txt'), ('sitemap', 'sitemap.xml')]}
        for name, response in responses.items():
            expected = BASE + ('llms.txt' if name == 'llms' else 'sitemap.xml')
            if response['status'] != 200 or response['url'] != expected or response['body'].lstrip().lower().startswith(('<html', '<!doctype')):
                raise ValueError('invalid discovery response: ' + name)
        rows = inventory(responses['llms']['body'], responses['sitemap']['body'])
        snap = ROOT / 'raw/braintree/_discovery' / stamp
        out = tracking / 'inventories' / stamp
        snap.mkdir(parents=True, exist_ok=False)
        out.mkdir(parents=True, exist_ok=False)
        facts = {}
        for name, response in responses.items():
            filename = 'llms.txt' if name == 'llms' else 'sitemap.xml'
            data = response['body'].encode('utf-8')
            (snap / filename).write_bytes(data)
            facts[name] = {'path': (snap / filename).relative_to(ROOT).as_posix(), 'sha256': hashlib.sha256(data).hexdigest()}
        write_json(out / 'inventory.json', rows)
        facts['inventory_sha256'] = hashlib.sha256((out / 'inventory.json').read_bytes()).hexdigest()
        facts['selected'] = sum(r['selected'] for r in rows)
        facts['excluded'] = len(rows) - facts['selected']
        facts['coverage'] = {key: sum(r['sources'] == sources for r in rows) for key, sources in [('both', ['llms', 'sitemap']), ('llms_only', ['llms']), ('sitemap_only', ['sitemap'])]}
        write_json(out / 'manifest.json', facts)
        print(json.dumps(facts), flush=True)
        print('INVENTORY=' + str(out / 'inventory.json'), flush=True)
        return
    path = args.inventory.resolve()
    facts = json.loads(path.with_name('manifest.json').read_text())
    if hashlib.sha256(path.read_bytes()).hexdigest() != facts['inventory_sha256']:
        raise ValueError('inventory hash mismatch')
    for name in ('llms', 'sitemap'):
        if hashlib.sha256((ROOT / facts[name]['path']).read_bytes()).hexdigest() != facts[name]['sha256']:
            raise ValueError('discovery snapshot hash mismatch')
    selected = {r['url'] for r in json.loads(path.read_text()) if r['selected']}
    if args.smoke and not set(SMOKE) <= selected:
        raise ValueError('smoke targets absent from this inventory; review changed catalog')
    targets = SMOKE if args.smoke else sorted(selected)
    run = tracking / 'runs' / stamp
    run.mkdir(parents=True, exist_ok=False)
    write_json(run / 'manifest.json', {'inventory': str(path.relative_to(ROOT)), 'sha256': facts['inventory_sha256'],
                                      'targets': targets, 'mode': 'smoke' if args.smoke else 'all',
                                      'html_fallback': not args.no_html_fallback,
                                      'variant_scope': 'all SDK menus' if args.all else 'recovery only'})
    def emit(event):
        with (run / 'attempts.jsonl').open('a') as output:
            output.write(json.dumps(event) + '\n')
    cache, results = {}, []
    for url in targets:
        result = collect_target(ROOT, url, dt.date.today().isoformat(), fetch, emit, cache,
                                all_variants=args.all, html_fallback=not args.no_html_fallback)
        results.append(result)
        with (run / 'results.jsonl').open('a') as output:
            output.write(json.dumps(result) + '\n')
        print(json.dumps(result), flush=True)
    summary = {'targets': len(targets), 'direct': sum(r['state'] == 'collected' for r in results),
               'recovered': sum(r['state'] == 'recovered' for r in results),
               'failed': [r['target'] for r in results if r['state'] == 'failed'],
               'failed_variants': [u for r in results for u in r['failed_variants']],
               'picker_errors': [r['target'] for r in results if r['picker'] and 'error' in r['picker']],
               'html_recovered': sorted(url for url, e in cache.items()
                                        if e.get('source_format') == 'html' and e['state'] != 'failed'),
               'distinct_raw_paths': len({v['raw_path'] for r in results for v in r['variants']})}
    write_json(run / 'summary.json', summary)
    print('RUN=' + str(run), flush=True)
    print(json.dumps(summary), flush=True)
    print('STOP: collection only; no ingestion. Review failures and coverage before approval.')


if __name__ == '__main__':
    main()

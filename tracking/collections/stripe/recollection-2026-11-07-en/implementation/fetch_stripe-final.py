#!/usr/bin/env python3
"""Stripe-only llms/sitemap union collector. Never ingests or overwrites raw."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
import datetime as dt
import difflib
import hashlib
import json
from pathlib import Path
import re
import threading
import time
import urllib.error
import urllib.request
from urllib.parse import parse_qsl, urljoin, urlsplit, urlunsplit
import xml.etree.ElementTree as ET
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
HOST = 'docs.stripe.com'
LOCALES = {'fr', 'de', 'es', 'it', 'ja', 'ko', 'pt', 'zh', 'ru', 'id', 'th', 'vi', 'nl', 'sv', 'tr'}
VARIANT_KEYS = {'platform', 'payment-ui', 'ui', 'api-integration', 'mobile-ui'}
LOCK = threading.Lock()
NEXT_REQUEST = 0.0


def sha(body):
    return hashlib.sha256(body).hexdigest()


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + '.tmp')
    temporary.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n')
    temporary.replace(path)


def canonical(url):
    p = urlsplit(urljoin('https://' + HOST + '/', url.strip()))
    path = p.path.removesuffix('.md').rstrip('/') or '/'
    return urlunsplit((p.scheme.lower(), p.netloc.lower(), path, p.query, ''))


def disposition(url):
    p = urlsplit(url)
    if p.scheme != 'https' or p.netloc != HOST:
        return 'external-or-insecure'
    first = p.path.strip('/').split('/')[0].lower()
    query = parse_qsl(p.query, keep_blank_values=True)
    if first in LOCALES or (re.fullmatch(r'[a-z]{2}-[a-z]{2}', first) and not first.startswith('en-')):
        return 'non-English'
    if any(k.lower() in {'locale', 'lang', 'language'} and not v.lower().startswith('en')
           for k, v in query):
        return 'non-English'
    if p.query and not all(k in VARIANT_KEYS and v for k, v in query):
        return 'query-identity-needs-review'
    if re.search(r'\.[A-Za-z0-9]{1,8}$', p.path) or p.path.startswith(('/_next/', '/assets/', '/images/')):
        return 'asset-or-non-document'
    return None


def reconcile(llms_text, sitemap_urls):
    # Ignore Stripe's instruction preamble; only the authored Docs link list is discovery.
    match = re.search(r'^##\s+Docs\s*$', llms_text, re.M | re.I)
    if not match:
        raise ValueError('llms discovery lacks the Docs heading')
    links = re.findall(r'\[[^\]]*\]\(([^\s)]+)\)', llms_text[match.end():])
    records = {}
    for membership, values in [('llms', links), ('sitemap', sitemap_urls)]:
        for original in values:
            url = canonical(original)
            record = records.setdefault(url, {'canonical_url': url, 'original_urls': [], 'memberships': []})
            if original not in record['original_urls']:
                record['original_urls'].append(original)
            if membership not in record['memberships']:
                record['memberships'].append(membership)
    for url, record in records.items():
        reason = disposition(url)
        p = urlsplit(url)
        record.update(selected=reason is None, exclusion_reason=reason,
                      fetch_url=urlunsplit((p.scheme, p.netloc, p.path.rstrip('/') + '.md', p.query, '')),
                      section=p.path.strip('/').split('/')[0] or 'root')
    return [records[u] for u in sorted(records)]


def parse_xml(text):
    try:
        root = ET.fromstring(text)
    except ET.ParseError as exc:
        raise ValueError('Invalid sitemap XML') from exc
    tag = root.tag.split('}')[-1]
    if tag not in {'sitemapindex', 'urlset'}:
        raise ValueError('Not a sitemap index or URL set')
    urls = [e.text.strip() for child in root for e in child
            if e.tag.split('}')[-1] == 'loc' and e.text]
    if not urls:
        raise ValueError('Empty sitemap')
    return ('index' if tag == 'sitemapindex' else 'pages'), urls


def validate_body(body, requested, final, content_type):
    if canonical(requested) != canonical(final):
        return 'unrelated-redirect'
    try:
        text = body.decode('utf-8')
    except UnicodeDecodeError:
        return 'not-utf8'
    prefix = re.sub(r'\A(?:\s*<!--.*?-->)*\s*', '', text[:4000], flags=re.S)
    if 'html' in content_type.lower() or re.match(r'<(?:!doctype\s+html|html|head|body)\b', prefix, re.I):
        return 'HTML-shell'
    if len(text.strip()) < 20 or not re.search(r'^#{1,6}\s+\S', text, re.M):
        return 'empty-or-not-document-markdown'
    title = re.search(r'^#{1,6}\s+(.+)', text, re.M).group(1).strip().lower()
    if re.fullmatch(r'(?:404(?:\s.*)?|page not found|not found|access denied|error|just a moment[.!…]*)', title):
        return 'error-document'
    if title.rstrip('.!') in {'verify you are human', 'attention required', 'security verification'}:
        return 'challenge-document'
    # English docs can contain Japanese examples; reject a predominantly localized introduction.
    intro = text[:2000]
    kana = len(re.findall(r'[\u3040-\u30ff]', intro))
    if kana > 20 and kana > len(re.findall(r'[A-Za-z]', intro)) * 0.15:
        return 'non-English-body'
    return None


def comparable(text):
    return re.sub(r'\A(?:\s*<!--\s*(?:Source URL|Source|Fetched|Discovery):[^\n]*-->\s*)+', '', text).strip()


def accept_raw(raw_root, url, body, date, prior):
    text = body.decode('utf-8')
    status = 'new' if prior is None else ('unchanged' if comparable(prior.read_text()) == text.strip() else 'changed')
    if status == 'unchanged':
        return status, prior
    slug = re.sub(r'[^a-z0-9]+', '-', urlsplit(url).path.lower()).strip('-') or 'index'
    stem = 'stripe-' + slug
    if urlsplit(url).query:
        stem += '-variant-' + sha(urlsplit(url).query.encode())[:10]
    target = raw_root / (stem + '-' + date + '.md')
    revision = 2
    while target.exists():
        target = raw_root / (stem + '-' + date + '-r' + str(revision) + '.md')
        revision += 1
    raw_root.mkdir(parents=True, exist_ok=True)
    header = f'<!-- Source URL: {url} -->\n<!-- Fetched: {date} -->\n<!-- Discovery: reconciled llms.txt,sitemap.xml -->\n\n'.encode()
    with target.open('xb') as handle:
        handle.write(header + body)
    return status, target


class StripeRedirects(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        p = urlsplit(newurl)
        if p.scheme != 'https' or p.netloc != HOST:
            raise ValueError('Redirect outside Stripe documentation host')
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch(url, folder):
    global NEXT_REQUEST
    folder.mkdir(parents=True, exist_ok=True)
    attempts = []
    for number in range(1, 4):
        with LOCK:
            wait = max(0, NEXT_REQUEST - time.monotonic())
            NEXT_REQUEST = max(NEXT_REQUEST, time.monotonic()) + 0.25
        if wait:
            time.sleep(wait)
        start = dt.datetime.now(dt.timezone.utc).isoformat()
        status, final, headers, body, error = None, url, {}, b'', None
        try:
            opener = urllib.request.build_opener(StripeRedirects())
            request = urllib.request.Request(url, headers={'User-Agent': 'wiki-stripe-collector/1.0',
                                                         'Accept-Language': 'en-US,en;q=0.9',
                                                         'Accept': 'text/markdown,text/plain,application/xml;q=0.9,*/*;q=0.1'})
            try:
                response = opener.open(request, timeout=40)
            except urllib.error.HTTPError as exc:
                response = exc
            with response:
                status, final = response.status, response.geturl()
                headers = {k.lower(): v for k, v in response.headers.items()
                           if k.lower() not in {'set-cookie', 'set-cookie2', 'authorization', 'cookie'}}
                body = response.read()
        except Exception as exc:
            error = type(exc).__name__ + ': ' + str(exc)
        body_path = folder / f'attempt-{number}.body'
        with body_path.open('xb') as handle:
            handle.write(body)
        record = {'attempt': number, 'requested_url': url, 'final_url': final, 'http_status': status,
                  'request_accept_language': 'en-US,en;q=0.9',
                  'started_at': start, 'completed_at': dt.datetime.now(dt.timezone.utc).isoformat(),
                  'safe_headers': headers, 'body_path': str(body_path.relative_to(ROOT)),
                  'body_sha256': sha(body), 'body_bytes': len(body), 'error': error}
        attempts.append(record)
        write_json(folder / 'response.json', {'attempts': attempts})
        if status == 200 or (status is not None and status not in {408, 425, 429, 500, 502, 503, 504}):
            break
        if number < 3:
            delay = headers.get('retry-after', '')
            time.sleep(min(60, max(number * 2, int(delay) if delay.isdigit() else 0)))
    return attempts[-1], body


def discover(run):
    run.mkdir(parents=True, exist_ok=False)
    write_json(run / 'authorization.json', {'user_request': 'please follow the rules in local wiki to re-collect the stripe raw pages',
               'scope': 'English canonical Stripe documentation union; smoke validation before bulk; collection only',
               'ingestion_authorized': False, 'publication_authorized': False})
    baseline = {str(p.relative_to(ROOT)): sha(p.read_bytes()) for p in (ROOT / 'raw').glob('stripe-*.md')}
    write_json(run / 'baseline-raw-hashes.json', baseline)
    inputs, sitemap_urls, visited = {}, [], set()
    try:
        for name, url in [('llms', 'https://docs.stripe.com/llms.txt'), ('sitemap', 'https://docs.stripe.com/sitemap.xml')]:
            response, body = fetch(url, run / 'discovery' / name)
            if response['http_status'] != 200:
                raise ValueError(name + ' discovery failed')
            inputs[name] = body.decode('utf-8')
        pending = [('https://docs.stripe.com/sitemap.xml', inputs['sitemap'])]
        while pending:
            url, text = pending.pop(0)
            if url in visited:
                continue
            visited.add(url)
            kind, urls = parse_xml(text)
            if kind == 'pages':
                sitemap_urls.extend(urls)
            else:
                for child in urls:
                    p = urlsplit(child)
                    if p.scheme != 'https' or p.netloc != HOST or p.query:
                        raise ValueError('Out-of-scope child sitemap: ' + child)
                    if child in visited:
                        continue
                    response, body = fetch(child, run / 'discovery' / ('sitemap-' + sha(child.encode())[:16]))
                    if response['http_status'] != 200:
                        raise ValueError('Child sitemap failed: ' + child)
                    pending.append((child, body.decode('utf-8')))
        records = reconcile(inputs['llms'], sitemap_urls)
        groups = Counter('+'.join(r['memberships']) for r in records if r['selected'])
        write_json(run / 'inventory.json', {'discovery_complete': True, 'sitemap_inputs': sorted(visited),
                   'selected': sum(r['selected'] for r in records), 'groups': dict(groups),
                   'excluded': dict(Counter(r['exclusion_reason'] for r in records if not r['selected'])), 'records': records})
        print(json.dumps({'selected': sum(r['selected'] for r in records), 'groups': groups,
                          'excluded': dict(Counter(r['exclusion_reason'] for r in records if not r['selected']))}), flush=True)
    except Exception as exc:
        write_json(run / 'discovery-failure.json', {'status': 'INCOMPLETE', 'error': str(exc)})
        raise


def prior_index():
    versions = defaultdict(list)
    missing = []
    for path in (ROOT / 'raw').glob('stripe-*.md'):
        text = path.read_text()
        m = re.search(r'<!--\s*Source(?: URL)?:\s*(https://docs\.stripe\.com/.*?)\s*-->', text)
        if m:
            dates = re.findall(r'<!-- Fetched:\s*(\d{4}-\d{2}-\d{2})', text[:1000])
            revision = re.search(r'-r(\d+)\.md$', path.name)
            versions[canonical(m[1])].append((dates[0] if dates else '',
                                             int(revision[1]) if revision else 1, path.name, path))
        else:
            missing.append(str(path.relative_to(ROOT)))
    return {u: sorted(items)[-1][-1] for u, items in versions.items()}, missing


def collect(run, sample=False):
    inventory = json.loads((run / 'inventory.json').read_text())
    if not inventory['discovery_complete']:
        raise ValueError('Incomplete discovery cannot collect')
    priors, missing = prior_index()
    write_json(run / 'legacy-identity-review.json', {'raw_without_URL_header': missing})
    selected = [r for r in inventory['records'] if r['selected']]
    if sample:
        buckets = defaultdict(list)
        for record in selected:
            buckets['+'.join(record['memberships'])].append(record)
        selected = []
        for group in sorted(buckets):
            values = buckets[group]
            existing = [r for r in values if r['canonical_url'] in priors]
            selected.extend((existing[:1] or values[:1]))
            selected.extend([r for r in values if r not in selected][:1])
        write_json(run / 'sample-selection.json', {'records': selected, 'existing_groups': sorted(buckets)})
    elif not (run / 'sample-validation.json').exists() or json.loads((run / 'sample-validation.json').read_text())['status'] != 'PASS':
        raise ValueError('Passing smoke validation required before bulk')
    date = dt.datetime.now(ZoneInfo('Asia/Shanghai')).date().isoformat()

    def one(record):
        url = record['canonical_url']
        folder = run / 'pages' / sha(url.encode())[:24]
        outcome = folder / 'outcome.json'
        if outcome.exists():
            return json.loads(outcome.read_text())
        response, body = fetch(record['fetch_url'], folder)
        error = ('HTTP-' + str(response['http_status'])) if response['http_status'] != 200 else validate_body(body, record['fetch_url'], response['final_url'], response['safe_headers'].get('content-type', ''))
        result = {'canonical_url': url, 'fetch_url': record['fetch_url'], 'memberships': record['memberships'],
                  'response_path': str((folder / 'response.json').relative_to(ROOT)), 'error': error,
                  'status': 'failed', 'prior_raw': str(priors[url].relative_to(ROOT)) if url in priors else None}
        if not error:
            # Workers only fetch; serialize raw acceptance to avoid path/slug collisions.
            with LOCK:
                status, target = accept_raw(ROOT / 'raw', url, body, date, priors.get(url))
            result.update(status=status, raw_path=str(target.relative_to(ROOT)), raw_sha256=sha(target.read_bytes()))
            if status == 'changed':
                diff = ''.join(difflib.unified_diff(comparable(priors[url].read_text()).splitlines(True),
                              body.decode().strip().splitlines(True), fromfile=result['prior_raw'], tofile=result['raw_path']))
                (folder / 'content.diff').write_text(diff)
                result['diff_path'] = str((folder / 'content.diff').relative_to(ROOT))
        write_json(outcome, result)
        return result

    results = []
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = {pool.submit(one, r): r for r in selected}
        for future in as_completed(futures):
            results.append(future.result())
            if len(results) % 25 == 0 or sample:
                print(json.dumps({'completed': len(results), 'selected': len(selected), 'counts': dict(Counter(r['status'] for r in results))}), flush=True)
    results.sort(key=lambda r: r['canonical_url'])
    write_json(run / ('sample-results.json' if sample else 'page-results.json'), results)
    counts = Counter(r['status'] for r in results)
    assert len(results) == len(selected) and len({r['canonical_url'] for r in results}) == len(selected)
    summary = {'status': 'COMPLETE_WITH_FAILURES' if counts['failed'] else 'COMPLETE', 'selected': len(selected),
               'counts': dict(counts), 'ingestion_executed': False, 'remaining_unattempted': 0}
    write_json(run / ('sample-summary.json' if sample else 'summary.json'), summary)
    baseline = json.loads((run / 'baseline-raw-hashes.json').read_text())
    assert all(sha((ROOT / p).read_bytes()) == h for p, h in baseline.items())
    print(json.dumps(summary), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage', choices=['discover', 'sample', 'collect'])
    parser.add_argument('--run', required=True)
    args = parser.parse_args()
    run = (ROOT / args.run).resolve()
    if not run.is_relative_to(ROOT / 'tracking/collections/stripe'):
        parser.error('Run must be beneath tracking/collections/stripe')
    if args.stage == 'discover':
        discover(run)
    else:
        collect(run, sample=args.stage == 'sample')


if __name__ == '__main__':
    main()

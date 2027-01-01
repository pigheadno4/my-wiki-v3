"""Read-only reconciliation of B47 against its installed wiki checkpoint."""
from pathlib import Path
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict

CAMPAIGN = Path(__file__).resolve().parent
ROOT = CAMPAIGN.parents[3]
sys.path.insert(0, str(ROOT / 'scripts'))
from ingest_pilot.validator import validate_worker_result
from ingest_pilot.coordinator import _validate_review_result
from validate_wiki import parse_frontmatter, split_frontmatter


def read(p):
    return json.loads(p.read_bytes())


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def check(ok, message):
    if not ok:
        raise ValueError(str(message))


def source_header(text):
    return parse_frontmatter(split_frontmatter(text)[0] or '')


def slot_usage():
    events = [json.loads(row) for row in (CAMPAIGN/'events.jsonl').read_text().splitlines()]
    active, sessions, pins = {}, set(), {}
    totals = Counter()
    peak = after_peak = retries = failed = 0
    ceiling = 10
    for event in events:
        op = event['op']
        if op == 'fallback':
            ceiling = 8
        if op not in {'dispatch', 'result', 'release'}:
            continue
        key = event['order']
        folder = CAMPAIGN / key
        if op == 'dispatch':
            check(key not in active and len(active) < ceiling, event)
            active[key] = event['transport']
            peak = max(peak, len(active))
            if ceiling == 8:
                after_peak = max(after_peak, len(active))
            ticket = read(folder / ('transport-%s.json' % active[key]))
            check(ticket['prompt_sha256'] == event['prompt_sha256'] and ticket['end'] >= ticket['start'], key)
            if active[key] == 2:
                check(ceiling == 8 and pins[key] == ticket['prompt_sha256'], key)
                retries += 1
            pins[key] = ticket['prompt_sha256']
            failed += int(bool(ticket.get('failed')))
            totals[event['phase']] += 1
        elif op == 'result':
            sid = event['session_sha256']
            check(key in active and sid and sid not in sessions, key)
            sessions.add(sid)
            check(digest(folder/'answer.json') == event['answer_sha256'], key)
        else:
            check(active.pop(key) == event['transport'], key)
    check(not active and len(sessions) + failed == sum(totals.values()), 'unreconciled slots')
    return dict(peak=peak, reduced_peak=after_peak, final_limit=ceiling,
                retries=retries, failed_transports=failed, calls=dict(totals),
                independent_sessions=len(sessions), admission_violations=0)


def verify():
    b = CAMPAIGN
    auth = read(b/'authorization.json')
    for key in ('manifest','baselines'):
        check(digest(b/(key+'.json')) == auth[key+'_sha256'], key)
    for n, expected in auth['controls'].items():
        check(digest(ROOT/n) == expected, n)
    manifest = read(b/'manifest.json')
    jobs = manifest['jobs']
    status = read(b/'jobs.json')
    approved = status['approved']
    check(len(jobs) == len(approved) == 45 and not any(status[k] for k in
          ('held', 'waiting', 'ready', 'in_flight')), 'coverage')
    check(read(b/'campaign.json')['state'] == 'complete', 'campaign')
    validation = read(b/'validation.json')
    check(validation['global_before'] == validation['global_after'] and
          validation['tests_before'] == validation['tests_after'] and
          'no issues' in validation['scoped_validation'], 'validation baseline')
    check('[[braintree-index]]' in (ROOT/'wiki/index.md').read_text(), 'root route')
    for audit_input in (b/'history-review').glob('**/input.json'):
        order = read(audit_input)
        original = b/'attempts'/order['job']/'attempt-3'
        folder = audit_input.parent
        check(order['original_receipt_sha256'] == digest(original/'receipt.json') and
              order['original_review_sha256'] == digest(original/'review.json') and
              order['historical_diff_sha256'] == digest(folder/'historical.diff') and
              order['final_receipt_sha256'] == digest(folder/'receipt.json'), folder)
    plan = read(b/'promotion/plan.json')
    initial_plan = read(b/'promotion/plan-initial.json')
    reviews = read(b/'merge-review/summary.json')
    merged = {}
    for r in reviews:
        order = read(ROOT/r['folder']/'input.json')
        for path, expected in order.get('merged_files', {}).items():
            check(order['full_source_review'] and expected == plan['paths'][path]['after'], path)
            merged[path] = expected
    check(set(initial_plan['paths']) == set(plan['paths']), 'scope changed')
    for path, info in plan['paths'].items():
        check(info['before'] == initial_plan['paths'][path]['before'], path)
        if info['after'] != initial_plan['paths'][path]['after']:
            check(merged[path] == info['after'], path)
    installed = read(b/'promotion/installed.json')
    check(digest(b/'promotion/plan.json') == installed['plan'], 'plan')
    check(set(plan['paths']) == set(installed['ordered']), 'files')
    for n, info in plan['paths'].items():
        check(digest(ROOT/n) == info['after'], n)
    for k in ('source_target','raw_path','canonical_url','job_id'):
        check(len(set(j[k] for j in jobs)) == 45, k)
    owners = defaultdict(list)
    for p in (ROOT/'wiki/sources').rglob('*.md'):
        head = source_header(p.read_text())
        if head.get('type') == 'source':
            for raw in head.get('raw_files',[]):
                owners['raw/'+raw].append(str(p.relative_to(ROOT)))
    catalogs = [(ROOT/p).read_text() for p in ('wiki/braintree-index.md','wiki/companies/braintree.md')]
    web = list((ROOT/'wiki/sources/braintree').glob('source-*.md'))
    github = list((ROOT/'wiki/sources/braintree/github').glob('source-*.md'))
    check(len(web) == 780 and len(github) == 17 and int(source_header(catalogs[1])['source_count']) == 797, 'counts')
    for catalog in catalogs:
        counts = Counter(re.findall(r'^- \[\[(source-braintree-[^]|#]+)\]\]', catalog, re.M))
        check(all(counts[p.stem] == 1 for p in web), 'missing or duplicate source')
    quotes = first = 0
    for j in jobs:
        ident = j['job_id']
        record = approved[ident]
        f = (ROOT/record['receipt']).parent
        for field, filename in [('receipt','receipt.json'),('review','review.json'),('candidate','candidate.md')]:
            check(record[field+'_sha256'] == digest(f/filename), ident)
        for field in ('raw','previous'):
            p = ROOT/j[field+'_path']
            check(digest(p) == j[field+'_sha256'] and j['canonical_url'] in p.read_text().splitlines()[0], p)
            check(sorted(owners[j[field+'_path']]) == sorted([j['source_target']]+j['secondary']), p)
        receipt, verdict = read(f/'receipt.json'), read(f/'review.json')
        attempt = record['attempt']
        check(1 <= attempt <= 3 and verdict['attempt'] == attempt and verdict['job_id'] == ident, ident)
        check(verdict['verdict'] == 'approved' and verdict == read(f/'reviewer/answer.json'), ident)
        validate_worker_result(ROOT, dict(j, contract_version=2, attempt=attempt), receipt)
        edits = receipt['suggestions']['concepts']
        _validate_review_result(verdict, 'full', {c['update_id'] for c in edits})
        original = b/'attempts'/ident/('attempt-'+str(attempt))
        check(read(original/'worker/call.json')['session_sha256'] != read(f/'reviewer/call.json')['session_sha256'], ident)
        check(read(original/'worker/answer.json') == read(f/'worker/answer.json'), ident)
        if record.get('inherited_correction'):
            prior = read(original/'receipt.json')
            check(prior['source_page'].split('## September 16, 2026 snapshot')[0] ==
                  receipt['source_page'].split('## September 16, 2026 snapshot')[0], ident)
            check(dict(prior, source_page=receipt['source_page']) == receipt and (f/'historical.diff').is_file(), ident)
        first += int(read(b/'attempts'/ident/'attempt-1/review.json')['verdict'] == 'approved')
        doc = (ROOT/j['source_target']).read_text()
        check(receipt['source_page'] == (f/'candidate.md').read_text() and
              digest(f/'candidate.md') == initial_plan['paths'][j['source_target']]['after'], ident)
        check(doc == receipt['source_page'] or j['source_target'] in merged, ident)
        check(source_header(doc)['raw_files'][:2] == [j['raw_path'][4:],j['previous_path'][4:]], ident)
        rawlines = (ROOT/j['raw_path']).read_text().splitlines()
        for q in receipt['quotes']:
            line = int(q['location'].split()[1])
            check(1 <= line <= len(rawlines) and q['text'] in rawlines[line-1], ident)
            quotes += 1
        for c in edits:
            prefix = '- [[' + Path(j['source_target']).stem + ']]'
            route, = [line for line in catalogs[0].splitlines() if line.startswith(prefix)]
            check(route == c['proposed_markdown'] or
                  all(p in merged for p in ('wiki/braintree-index.md','wiki/companies/braintree.md',c['target_path'])), ident)
            check(all(s.splitlines().count(route) == 1 for s in [*catalogs,(ROOT/c['target_path']).read_text()]), route)
            check('[['+Path(c['target_path']).stem+']]' in doc, ident)
    audit = read(b/'source-audit.json')
    expected = set(approved) if audit['expanded'] else set(manifest['audit_job_ids'])
    check({r['job'] for r in audit['answers']} == expected, 'sample')
    for item in audit['answers']:
        p = ROOT/item['path']/'answer.json'
        check(digest(p) == item['answer'] and read(p)['verdict'] == 'pass' and
              approved[item['job']]['receipt_sha256'] == item['receipt'], item)
    check({r['target'] for r in reviews} == set(plan['groups']), 'group coverage')
    for r in reviews:
        folder = ROOT/r['folder']
        check(digest(folder/'input.json') == r['input_sha256'] and digest(folder/'answer.json') == r['sha256'], folder)
        check(read(folder/'input.json')['staged'] == plan['paths'][r['target']]['after'], folder)
        check(read(folder/'answer.json')['verdict'] == 'approved', folder)
    groups = read(b/'queries/summary.json')
    via, detail = 0, 0
    positions = []
    for group in groups:
        f = ROOT/group['path']
        for name in ('input', 'answer'):
            check(digest(f/(name+'.json')) == group[name+'_sha256'], f)
        data = read(f/'input.json')
        answers = read(f/'answer.json')['results']
        check(group['positions'] == data['positions'] == [x['position'] for x in data['inputs']]
              == [x['position'] for x in answers], f)
        positions.extend(group['positions'])
        for item, answer in zip(data['inputs'], answers):
            j = jobs[item['position']-1]
            check(item['questions'] == j['questions'] and len(item['questions']) == 2 and
                  item['source'] == j['source_target'] and item['canonical_url'] == j['canonical_url'], f)
            check(item['provider_index'] == 'wiki/braintree-index.md' and
                  item['index_entry'] in catalogs[0].splitlines() and
                  item['index_entry'].startswith('- [['+Path(j['source_target']).stem+']]') and
                  set(item['concept_routes']) == set(j['concepts']), f)
            for concept, row in item['concept_routes'].items():
                check(row == item['index_entry'] and row in (ROOT/concept).read_text().splitlines(), f)
            for when, name, key in [('december','current','raw'),('september','previous','previous')]:
                check(item[name] == j[key+'_path'] and item[name+'_hash'] == j[key+'_sha256'], f)
                count = len((ROOT/item[name]).read_text().splitlines())
                check(all(type(i) is int and 1 <= i <= count for i in answer[when]), f)
            check({item['current'], item['previous']}.issubset(item['raw_filename_sweep']), f)
            check(Path(item['source']).stem in answer['guide'] or item['canonical_url'] in answer['guide'], f)
            check(answer['december'] and answer['guide'].strip() and answer['detail'].strip()
                  and not answer['finding'], f)
            via += int(answer['route_grade'] == 'PASS')
            detail += int(answer['detail_grade'] == 'PASS')
    check(sorted(positions) == list(range(1,46)) and via+detail == manifest['question_count'] == 90, 'queries')
    return dict(queries_passed=via+detail, routes_passed=via, details_passed=detail, sources=len(jobs), reviewed_first_pass=first, quotes=quotes, website=len(web),
                github=len(github), total=len(web)+len(github), pages=len(plan['paths']),
                audits=len(expected), merge_reviews=len(reviews), slots=slot_usage())


if __name__ == '__main__':
    print(json.dumps(verify(), indent=2))

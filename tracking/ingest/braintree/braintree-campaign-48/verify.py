"""Read-only reconciliation of B48 against its installed wiki checkpoint."""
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


def validate_campaign():
    b = CAMPAIGN
    auth = read(b/'authorization.json')
    for key in ('manifest', 'baselines'):
        check(digest(b/(key + '.json')) == auth[key+'_sha256'], key)
    for name, pin in auth['controls'].items():
        check(digest(ROOT/name) == pin, name)
    manifest = read(b/'manifest.json')
    jobs = manifest['jobs']
    check(len(jobs) == 84 and manifest['question_count'] == 168, 'shortlist')
    for field in ('canonical_url', 'source_target', 'raw_path', 'job_id', 'position'):
        check(len(set(j[field] for j in jobs)) == len(jobs), field)
    check(Counter(j['change'] for j in jobs) == dict(Recovered=40, New=44), 'collection')
    data = read(b/'classification.json')
    routes = read(b/'routes.json')
    check(routes['decisions_sha256'] == digest(b/'classification.json'), 'routing')
    check(set(data) == {j['job_id'] for j in jobs}, 'missing classifications')
    refs = {item['job_id']:item for item in routes['raw_references']}
    check(len(refs) == 4 and len(routes['factual']) == 80, 'dispositions')
    state = read(b/'jobs.json')
    approved = state['approved']
    check(set(approved) == set(routes['factual']) and
          not any(state[k] for k in ('waiting','held','ready','in_flight')), 'pending')
    catalogs = [(ROOT/p).read_text() for p in ('wiki/braintree-index.md','wiki/companies/braintree.md')]
    check('[[braintree-index]]' in (ROOT/'wiki/index.md').read_text(), 'root')
    web = list((ROOT/'wiki/sources/braintree').glob('source-*.md'))
    github = list((ROOT/'wiki/sources/braintree/github').glob('source-*.md'))
    check(len(web) == 860 and len(github) == 17 and int(source_header(catalogs[1])['source_count']) == 877, 'counts')
    for catalog in catalogs:
        counts = Counter(re.findall(r'^- \[\[(source-braintree-[^]|#]+)\]\]',catalog,re.M))
        check(all(counts[p.stem] == 1 for p in web), 'missing or repeated catalog row')
    owners = defaultdict(list)
    for p in (ROOT/'wiki/sources').rglob('*.md'):
        head = source_header(p.read_text())
        if head.get('type') == 'source':
            for raw in head.get('raw_files', []):
                owners['raw/'+raw].append(str(p.relative_to(ROOT)))
    ledger = {}
    for file in set(j['collection'] for j in jobs):
        for row in (ROOT/file).read_text().splitlines():
            record = json.loads(row)
            ledger[record['raw_path']] = record
    plan = read(b/'promotion/plan.json')
    installation = read(b/'promotion/installed.json')
    paths = plan['paths']
    check(installation['plan'] == digest(b/'promotion/plan.json') and
          set(installation['ordered']) == set(paths), 'installation')
    check(len(paths) == len(approved)+len(plan['groups'])+4, 'scope')
    ranks = [0 if p.startswith('wiki/concepts/') else 1 if p.startswith('wiki/sources/') else 2
             for p in installation['ordered']]
    check(ranks == sorted(ranks), 'promotion order')
    for path, pair in paths.items():
        check(digest(ROOT/path) == pair['after'], path)
    for n in manifest['proposed_concepts']:
        check(paths[n]['before'] is None and '[['+Path(n).stem+']]' in catalogs[0], n)
    support = read(b/'support.json')
    reviews = read(b/'merge-review/summary.json')
    check(set(plan['groups']) == set(support) == {r['target'] for r in reviews}, 'coverage')
    merged = set()
    for r in reviews:
        f = ROOT/r['folder']
        target = r['target']
        order, answer = read(f/'input.json'), read(f/'answer.json')
        check(order['target'] == target and order['direct'] == plan['groups'][target],target)
        check(digest(f/'input.json') == r['input_sha256'] and digest(f/'answer.json') == r['sha256'],target)
        check(order['staged'] == paths[target]['after'] and order['baseline'] == paths[target]['before'],target)
        check(answer['verdict'] == 'approved' and not answer['required_changes'] and order['full_source_review'], target)
        check(order['related'] == {**support[target]['files'], **read(b/'merge-review/extra.json').get(target,{})} and order['rules'] == auth['controls']
              and order['support_sha256'] == digest(b/'support.json'),target)
        check(set(order['direct']) <= set(order['jobs']) == set(support[target]['positions']),target)
        for block in ('related','sources','concepts','merged_files'):
            for p, pin in order[block].items():
                check(digest(ROOT/p) == pin, p)
        for pos in order['jobs']:
            j = jobs[pos-1]
            key = j['job_id']
            check(j['raw_path'] in order['related'] and j['source_target'] in order['sources'], key)
            check(all(approved[key][k] == v for k,v in order['receipts'][key].items()),key)
        merged.update(order['merged_files'])
    first = quotes = amended = 0
    for j in jobs:
        key = j['job_id']
        target = j['source_target']
        raw = ROOT/j['raw_path']
        rawlines = raw.read_text().splitlines()
        rec = ledger[j['raw_path']]
        check(rec['url'] == j['canonical_url'] and rec['sha256'] == j['raw_sha256'] == digest(raw) and
              rec['url'] in rawlines[0], key)
        folder = b/'triage'/key
        entry = data[key]
        check(entry == read(folder/'decision.json') and entry['route_ok'] and
              read(folder/'input.json')['job'] == j and digest(folder/'input.json') == entry['input_sha256']
              and digest(folder/'classifier/answer.json') == entry['answer_sha256'], key)
        k = entry.get('verified_line', entry['line'])
        check(0 < k <= len(rawlines) and entry['text'] in rawlines[k-1], key)
        if entry['disposition'] == 'raw_reference':
            check(key in refs and key not in approved and not (b/'attempts'/key).exists()
                  and not (ROOT/target).exists() and not owners[j['raw_path']], key)
            check(refs[key]['raw_sha256'] == digest(raw) and
                  catalogs[0].count('[['+j['raw_path'][:-3]+'|'+j['title']+']]') == 1, key)
            continue
        check(entry['disposition'] == 'source_required' and key in approved and key not in refs, key)
        check(owners[j['raw_path']] == [target] and paths[target]['before'] is None, key)
        final = (ROOT/target).read_text()
        check(source_header(final)['raw_files'] == [j['raw_path'][4:]] and
              '[['+j['raw_path'][:-3]+'|' in final and j['canonical_url'] in final, key)
        item = approved[key]
        f = (ROOT/item['receipt']).parent
        for part, file in [('candidate','candidate.md'),('receipt','receipt.json'),('review','review.json')]:
            check(digest(f/file) == item[part+'_sha256'],key)
        result, verdict = read(f/'receipt.json'), read(f/'review.json')
        validate_worker_result(ROOT, dict(j, contract_version=2, attempt=item['attempt']), result)
        edits = result['suggestions']['concepts']
        _validate_review_result(verdict, 'full', {v['update_id'] for v in edits})
        check(verdict['verdict'] == 'approved' and verdict == read(f/'reviewer/answer.json') and
              verdict['job_id'] == key and 1 <= verdict['attempt'] == item['attempt'] <= 3, key)
        check(read(f/'worker/call.json')['session_sha256'] != read(f/'reviewer/call.json')['session_sha256']
              and read(f/'review-input.json')['receipt_sha256'] == digest(f/'receipt.json'), key)
        check(result['source_page'] == (f/'candidate.md').read_text(), key)
        if final != result['source_page']:
            check(target in merged, 'unreviewed change '+target)
            amended += 1
        one = b/'attempts'/key/'attempt-1/review.json'
        first += int(one.exists() and read(one)['verdict'] == 'approved')
        for q in result['quotes']:
            number = int(q['location'].split()[1])
            check(0 < number <= len(rawlines) and q['text'] in rawlines[number-1], key)
            quotes += 1
        check({v['target_path'] for v in edits} == set(j['concepts']),key)
        for c in edits:
            p = c['target_path']
            check(j['position'] in plan['groups'][p], key)
            prefix = '- [['+Path(target).stem+']]'
            row, = [s for s in catalogs[0].splitlines() if s.startswith(prefix)]
            check(row == c['proposed_markdown'] or p in merged, key)
            check(all(text.splitlines().count(row)==1 for text in [*catalogs,(ROOT/p).read_text()]), key)
            check('[['+Path(p).stem+']]' in final, key)
    sample = read(b/'source-audit.json')
    required = set(approved) if sample['expanded'] else set(manifest['audit_job_ids'])
    check({r['job'] for r in sample['answers']} == required,'audit coverage')
    for r in sample['answers']:
        file = ROOT/r['path']/'answer.json'
        check(digest(file) == r['answer'] and read(file)['verdict'] == 'pass'
              and approved[r['job']]['receipt_sha256'] == r['receipt'], r)
    return dict(pages=len(paths),sources=len(approved),raw_only=len(refs),classified=len(jobs),
                website=len(web),github=len(github),total=len(web)+len(github),reviewed_first_pass=first,
                quotes=quotes,amended=amended,merge_groups=len(reviews),audited=len(required))


def validate_queries():
    b = CAMPAIGN
    jobs = read(b/'manifest.json')['jobs']
    data = read(b/'classification.json')
    questions, via, detail, direct = [], 0, 0, 0
    index = (ROOT/'wiki/braintree-index.md').read_text().splitlines()
    for group in read(b/'queries/summary.json'):
        f = ROOT/group['path']
        for name in ('input','answer'):
            check(digest(f/(name+'.json')) == group[name+'_sha256'], f)
        order, responses = read(f/'input.json'), read(f/'answer.json')['results']
        check(group['positions'] == order['positions'] == [q['position'] for q in order['inputs']]
              == [a['position'] for a in responses], f)
        for q, a in zip(order['inputs'], responses):
            i = q['position']
            j = jobs[i-1]
            questions.append(i)
            check(q['questions'] == j['questions'] and len(q['questions']) == 2 and
                  q['canonical_url'] == j['canonical_url'] and q['current'] == j['raw_path']
                  and q['current_hash'] == j['raw_sha256'] and j['raw_path'] in q['raw_filename_sweep'],i)
            check(q['provider_index'] == 'wiki/braintree-index.md' and index.count(q['index_entry']) == 1,i)
            check(q['disposition'] == data[j['job_id']]['disposition'], i)
            if q['disposition'] == 'source_required':
                check(q['source'] == j['source_target'] and q['source_sha256'] == digest(ROOT/q['source'])
                      and q['index_entry'].startswith('- [['+Path(q['source']).stem+']]'),i)
                check(set(q['concept_routes']) == set(j['concepts']),i)
                for concept, row in q['concept_routes'].items():
                    check(q['index_entry'] == row and row in (ROOT/concept).read_text().splitlines(),i)
            else:
                check(q['source'] is None and not q['concept_routes'] and
                      '[['+q['current'][:-3]+'|' in q['index_entry'],i)
                direct += 1
            for p, h in q['supplement'].items():
                check(digest(ROOT/p) == h,p)
            check(a['guide'].strip() and a['detail'].strip() and a['december']
                  and all(type(k) is int and 1<=k<=j['raw_lines'] for k in a['december']),i)
            via += int(a['route_grade']=='PASS')
            detail += int(a['detail_grade']=='PASS')
    check(sorted(questions) == list(range(1,85)) and via + detail == 168 and direct == 4,'query coverage')
    return dict(queries_passed=via+detail,routes_passed=via,details_passed=detail,direct_questions=direct*2)


def verify():
    v = validate_campaign()
    v.update(validate_queries(), slots=slot_usage())
    outcome = read(CAMPAIGN/'validation.json')
    check(outcome['global_before'] == outcome['global_after'] and
          outcome['tests_before'] == outcome['tests_after'] and 'no issues' in outcome['scoped_validation'],
          'validation regression')
    check(v['pages']-2 == outcome['typed'],'typed pages')
    return v


if __name__ == '__main__':
    print(json.dumps(verify(),indent=2))

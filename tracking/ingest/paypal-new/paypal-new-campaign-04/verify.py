"""Read-only reconciliation of PayPal portal P04 against its installed wiki checkpoint."""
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
    recovered = [e for e in events if e['op']=='recovered_findings']
    for e in recovered:
        folder=CAMPAIGN/e['order']
        recovery=read(folder/'recovery.json')
        check(digest(folder/'transport-2.json')==recovery['transport'] and
              e['session_sha256']==read(folder/'transport-2.json')['session_sha256'] and
              e['session_sha256'] not in sessions and digest(folder/'answer.json')==e['answer_sha256'] and
              read(folder/'answer.json')['verdict']=='changes_requested',e)
    return dict(recovered_findings_only=len(recovered), peak=peak, reduced_peak=after_peak, final_limit=ceiling,
                retries=retries, failed_transports=failed, calls=dict(totals),
                independent_sessions=len(sessions), admission_violations=0)


def validate_campaign():
    b = CAMPAIGN
    auth = read(b/'authorization.json')
    for key in ('manifest', 'baselines', 'evidence'):
        check(digest(b/(key + '.json')) == auth[key+'_sha256'], key)
    for name, pin in auth['controls'].items():
        check(digest(ROOT/name) == pin, name)
    manifest = read(b/'manifest.json')
    jobs = manifest['jobs']
    check(len(jobs) == 63 and manifest['question_count'] == 126, 'shortlist')
    for field in ('canonical_url', 'source_target', 'raw_path', 'job_id', 'position'):
        check(len(set(j[field] for j in jobs)) == len(jobs), field)
    check(Counter(j['change'] for j in jobs) == dict(New=63) and
          Counter(j['comparison_kind'] for j in jobs)=={'none':47,'related July path':16}, 'collection')
    data = read(b/'classification.json')
    routes = read(b/'routes.json')
    check(routes['decisions_sha256'] == digest(b/'classification.json'), 'routing')
    check(set(data) == {j['job_id'] for j in jobs}, 'missing classifications')
    refs = {item['job_id']:item for item in routes['raw_references']}
    check(not refs and len(routes['factual']) == len(jobs), 'dispositions')
    state = read(b/'jobs.json')
    approved = state['approved']
    check(set(approved) == set(routes['factual']) and
          not any(state[k] for k in ('waiting','held','ready','in_flight')), 'pending')
    catalogs = [(ROOT/p).read_text() for p in ('wiki/paypal-index.md','wiki/companies/paypal.md')]
    check('[[paypal-index]]' in (ROOT/'wiki/index.md').read_text(), 'root')
    web = list((ROOT/'wiki/sources/paypal').glob('source-paypal-portal-*.md'))
    expected_count = read(b/'preflight.json')['catalog_count'] + len(approved)
    prior = b.with_name('paypal-new-campaign-03')
    prior_pages = read(b.with_name('paypal-new-campaign-01')/'promotion/plan.json')['paths'] | read(b.with_name('paypal-new-campaign-02')/'promotion/plan.json')['paths'] | read(prior/'promotion/plan.json')['paths']
    archived = {str(p.relative_to(prior)): digest(p) for p in sorted(prior.rglob('*')) if p.is_file()}
    control = read(b/'control.json')
    check(hashlib.sha256((json.dumps(archived,ensure_ascii=False,indent=2)+'\n').encode()).hexdigest()==control['sha256']
          and len(archived)==control['count'] and digest(prior/'metrics.json')==control['metrics'], 'original P03')
    old_sources = {n for n in prior_pages if n.startswith('wiki/sources/')}
    check(all(digest(ROOT/n)==prior_pages[n]['after'] for n in old_sources), 'P01 through P03 sources')
    check({str(p.relative_to(ROOT)) for p in web}==old_sources|{j['source_target']for j in jobs},'portal inventory')
    check(len(web) == len(approved)+len(old_sources) and int(source_header(catalogs[1])['source_count']) == expected_count, 'counts')
    for catalog in catalogs:
        counts = Counter(re.findall(r'^- \[\[(source-paypal-portal-[^]|#]+)\]\]',catalog,re.M))
        check(all(counts[p.stem] == 1 for p in web), 'missing or repeated catalog row')
    owners = defaultdict(list)
    for p in (ROOT/'wiki/sources').rglob('*.md'):
        head = source_header(p.read_text())
        if head.get('type') == 'source':
            for raw in head.get('raw_files', []):
                owners['raw/'+raw].append(str(p.relative_to(ROOT)))
    ledger = {x['raw_path']: x for x in read(b/'evidence.json')}
    check(len(ledger) == 79, 'paired evidence')
    check(routes['amendment'] is None and routes['new_topics']==manifest['proposed_concepts'],'routing')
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
    from paypal_topic_review import TopicPlan, Passage
    from paypal_ingest_review import review_key
    check(set(plan['groups']) == {x['target'] for x in support.values()} and len(plan['groups'])==15 and set(support) == {r['target'] for r in reviews} and
          len(reviews) == 17 and sorted(i for group in support.values() for i in group['positions']) == list(range(1,64)), 'coverage')
    verified = set()
    merged = set()
    for r in reviews:
        f = ROOT/r['folder']
        target = r['target']
        order, answer = read(f/'input.json'), read(f/'answer.json')
        topic = support[target]['target']
        partition = read(b/'partitions.json')[target]
        pp = partition['plan']
        scope = TopicPlan(topic, tuple(pp['groups']), tuple(Passage(**dict(x, readers=tuple(x['readers']))) for x in pp['passages']))
        check(pp['topic'] == topic and set(pp['groups']) == {g for g,v in support.items() if v['target']==topic},target)
        check(order['scope_key']==scope.key((ROOT/topic).read_text(),target,order['dependencies']),target)
        check(order['review_key']==review_key({k:v for k,v in order.items() if k!='review_key'},
              {p:(ROOT/p).read_text() for p in order['concepts']},scopes=[],policy=auth['controls']),target)
        if answer['scope_confirmed']:
            verified.add(target)
        peers = {jobs[i-1]['source_target']:paths[jobs[i-1]['source_target']]['after'] for i in support[target]['peer_ids']}
        check(order['target'] == topic and order['group'] == target and order['direct'] == support[target]['positions'],target)
        check(digest(f/'input.json') == r['input_sha256'] and digest(f/'answer.json') == r['sha256'],target)
        check(order['staged'] == paths[topic]['after'] and order['baseline'] == (paths[topic]['before'] or hashlib.sha256(b'').hexdigest()),target)
        check(answer['verdict'] == 'approved' and not answer['required_changes'] and order['full_source_review'], target)
        check(order['related'] == {**support[target]['files'], **peers, **read(b/'promotion/corrections.json').get('related',{}).get(target,{}), **order['supplementary']} and order['rules'] == auth['controls']
              and order['support_sha256'] == digest(b/'support.json'),target)
        check(set(order['direct']) <= set(order['jobs']) == set(support[target]['positions']),target)
        for block in ('related','sources','concepts','merged_files'):
            for p, pin in order[block].items():
                check(digest(ROOT/p) == pin, p)
        for pos in order['jobs']:
            j = jobs[pos-1]
            key = j['job_id']
            check((not j['previous_path'] or j['previous_path'] in order['related']) and j['raw_path'] in order['related'] and j['source_target'] in order['sources'], key)
            check(all(approved[key][k] == v for k,v in order['receipts'][key].items()),key)
        merged.update(order['merged_files'])
    first = quotes = amended = 0
    for j in jobs:
        key = j['job_id']
        target = j['source_target']
        raw = ROOT/j['raw_path']
        rawlines = raw.read_text().splitlines()
        for field, pin in [('raw_path', 'raw_sha256'), ('previous_path', 'previous_sha256')]:
            if not j[field]:
                continue
            rec = ledger[j[field]]
            body = (ROOT/j[field]).read_text()
            check(digest(ROOT/j[field]) == rec['sha256'] == j[pin], key)
            record = rec['record']
            check(record['canonical_url'] == j['canonical_url' if field=='raw_path' else 'previous_url'] and record['new_raw'] == j[field] and
                  record['markdown_url'] in body.splitlines()[0] and
                  hashlib.sha256(body.split('\n',4)[4].encode()).hexdigest() == record['content_sha256'], key)
        folder = b/'triage'/key
        entry = data[key]
        check(entry == read(folder/'decision.json') and entry['route_ok'] and
              read(folder/'input.json')['job'] == j and digest(folder/'input.json') == entry['input_sha256']
              and digest(folder/'classifier/answer.json') == entry['answer_sha256'], key)
        k = entry.get('verified_line', entry['line'])
        check(0 < k <= len(rawlines) and entry['text'] in rawlines[k-1], key)
        check(entry['disposition'] == 'source_required' and key in approved and key not in refs, key)
        captures = [p for p in (j['raw_path'],j['previous_path']) if p]
        if j['comparison_owner']:
            check(j['position']==16 and owners[j['previous_path']]==[j['comparison_owner']] and
                  '[['+Path(j['comparison_owner']).stem+']]' in (ROOT/target).read_text() and
                  '[['+j['previous_path'][:-3]+'|' in (ROOT/target).read_text(),key)
            captures = [j['raw_path']]
        check(all(owners[p] == [target] for p in captures) and paths[target]['before'] is None, key)
        final = (ROOT/target).read_text()
        check(source_header(final)['raw_files'] == [p[4:] for p in captures] and
              all('[['+p[:-3]+'|' in final for p in captures) and j['canonical_url'] in final, key)
        check((j['comparison_kind']=='same URL') == (j['previous_url']==j['canonical_url']), key)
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
                scoped_partners=0,confirmed_scopes=len(verified),portal=len(web),company_source_count=expected_count,reviewed_first_pass=first,
                quotes=quotes,amended=amended,merge_groups=len(reviews),audited=len(required))


def validate_queries():
    b = CAMPAIGN
    jobs = read(b/'manifest.json')['jobs']
    data = read(b/'classification.json')
    questions, via, detail, direct = [], 0, 0, 0
    index = (ROOT/'wiki/paypal-index.md').read_text().splitlines()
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
                  and q['comparison']==j['previous_path'] and q['comparison_hash']==j['previous_sha256']
                  and q['current_hash'] == j['raw_sha256'] and j['raw_path'] in q['raw_filename_sweep'],i)
            check(q['provider_index'] == 'wiki/paypal-index.md' and index.count(q['index_entry']) == 1,i)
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
    check(sorted(questions) == list(range(1,64)) and direct == 0 and via == 63, 'query coverage')
    failed = [(a['position'], a['finding']) for group in read(b/'queries/summary.json')
              for a in read(ROOT/group['path']/'answer.json')['results'] if a['detail_grade']=='FAIL']
    check([k for k, _ in failed]==[56] and detail==62, 'first-pass findings')
    result = read(b/'queries/linked-56.json')
    f = ROOT / result['path']
    for p in ('input','answer'):
        check(result[p+'_sha256'] == digest(f/(p+'.json')), p)
    inp, = read(f/'input.json')['inputs']
    answer, = read(f/'answer.json')['results']
    j = jobs[55]
    expected = {jobs[i-1][k] for i in (46,51,53,54) for k in ('source_target','raw_path')}
    check(inp['position']==answer['position']==56 and inp['questions']==j['questions'] and
          inp['source']==j['source_target'] and digest(ROOT/inp['source'])==inp['source_sha256'] and
          inp['current']==j['raw_path'] and inp['current_hash']==j['raw_sha256'] and
          set(inp['supplement'])==expected, 'linked question')
    for path, pin in inp['supplement'].items():
        check(digest(ROOT/path)==pin and
              any(x['source_target']==path or x['raw_path']==path for x in jobs), path)
    check('Venmo payouts are available in the US and in US dollars only.' in
          (ROOT/jobs[50]['raw_path']).read_text().splitlines()[39], 'USD evidence')
    check(answer['detail_grade']==answer['route_grade']=='PASS' and answer['detail'] and
          all(0<k<=j['raw_lines'] for k in answer['december']), 'linked answer')
    return dict(queries_passed=via+detail+1,first_queries_passed=via+detail,
                first_details_passed=detail,routes_passed=via,details_passed=detail+1,
                rechecked_detail=56,direct_questions=direct*2)


def priority():
    """Check readiness, admission, immutable review inputs and final dispositions."""
    b = CAMPAIGN
    events = [json.loads(row) for row in (b/'events.jsonl').read_text().splitlines()]
    ready, admissions, outstanding = {}, [], {}
    reports = {}
    pins = read(b/'support.json')
    jobs = read(b/'manifest.json')['jobs']
    for row in events:
        op = row['op']
        if op in ('merge_ready','merge_admit'):
            k = row['target']
            if op == 'merge_ready':
                check(k not in ready,k)
                ready[k] = row
                continue
            rank = lambda x: (-x['byte_count'],x['first_position'],x['target'])
            check(rank(row) == min(map(rank,ready.values())), 'priority '+k)
            item = ready.pop(k)
            check(item['order']==row['order'] and item['prompt_sha256']==row['prompt_sha256'], k)
            f = b/row['order']
            inp, result = read(f/'input.json'), read(f/'call.json')
            check(result['bytes']==row['byte_count'] and result['prompt_sha256']==row['prompt_sha256'] and
                  min(inp['direct'])==row['first_position'] and inp['group']==k, k)
            check(row['time'] >= item['time'] and row['time']<=result['start'],k)
            outstanding[row['order']] = k
            admissions.append(row['order'])
        if op=='dispatch' and row['phase'].startswith('merge') and row['transport']==1:
            check(outstanding.pop(row['order']) == Path(row['order']).parts[1],row)
        if op=='merge_decision':
            folder = b/row['order']
            reports[row['order']] = read(folder/'answer.json')['required_changes']
    check(not ready and not outstanding and set(reports)==set(admissions),'unresolved admission')
    proposals = list((b/'proposals').glob('*-*-*.json'))
    check(len(proposals)==sum(len(r) for r in reports.values()),'proposal coverage')
    for p in proposals:
        meta=read(p)
        f=ROOT/meta['review']['folder']
        check(meta['request'] in read(f/'answer.json')['required_changes'] and
              meta['order_pin']==digest(f/'input.json') and meta['review']['sha256']==digest(f/'answer.json'),p)
    final = read(b/'merge-review/summary.json')
    reconciliation = read(b/'merge-review/reconciliation.json')
    check(reconciliation['final']==digest(b/'merge-review/summary.json'),'final approvals')
    resolved = {x['proposal']:x for x in reconciliation['reports']}
    check(len(resolved)==len(reconciliation['reports']) and set(resolved)=={p.name for p in proposals},'reconciliation')
    for p in proposals:
        result = resolved[p.name]
        check(result['proposal_sha256']==digest(p) and result['prepared_sha256']==digest(b/'prepared'/p.name),p)
        request = read(p)['request']
        page = request.get('target',request.get('target_path'))
        check(result['request']==request and page==result['target'] and result['after']==digest(ROOT/page),p)
        check(result['disposition'] and (result['before']!=result['after'] or result['disposition'].startswith('Evidence: ')),p)
        readers = {}
        for record in final:
            inp = read(ROOT/record['folder']/'input.json')
            if page in inp['sources'] or page in inp['concepts'] or page in inp['related']:
                readers[record['target']]=record['sha256']
            if record['target']==result['reporter']:
                check(any(request in x['required_changes'] for x in inp['feedback']),p)
        check(result['reporter'] in readers and result['cleared_by']==readers,p)
    for p in final:
        inp = read(ROOT/p['folder']/'input.json')
        check(inp['partition_sha256']==digest(b/'partitions.json') and inp['partition']==read(b/'partitions.json')[p['target']], p)
        for i in inp['jobs']:
            file = b/'conflict-scan'/f'{i:02}.json'
            rec = read(file)
            job = jobs[i-1]
            approval = read(b/'jobs.json')['approved'][job['job_id']]
            check(rec['approval']==digest((ROOT/approval['receipt']).parent/'approved.json') and
                  rec['receipt']==approval['receipt_sha256'] and rec['candidate']==approval['candidate_sha256'] and
                  rec['pins'][job['raw_path']]==job['raw_sha256'] and (rec['baseline']==inp['baseline'] or (rec['new'] and rec['target'] in read(b/'manifest.json')['proposed_concepts'])) and rec['readers']==digest(b/'partitions.json') and 'eligibility' in rec,i)
    return dict(priority_checked=len(admissions),proposals=len(proposals),groups_with_support=len(pins))



def verify_display():
    """Replay both complete versions at every admission, including fallback to separate copies."""
    from paypal_review_preparation import EvidencePairs, Capture
    b = CAMPAIGN
    records = read(b/'pairs.json')
    inventory = {u: tuple(Capture(u, j[k+'_path'], j[k+'_sha256']) for k in ('previous','raw'))
                 for u,j in records.items()}
    pairs = EvidencePairs([digest(b/'manifest.json'),digest(b/'pairs.json'),
                           read(b/'authorization.json')['controls']],inventory)
    def separate(path, body):
        numbered = '\n'.join(f'{i}\t{line}' for i,line in enumerate(body.splitlines(),1))
        return '\n'+path+'\n'+numbered+'\n'
    count = both = saved = total = 0
    events = [json.loads(s) for s in (b/'events.jsonl').read_text().splitlines()]
    for event in events:
        if event['op'] != 'merge_admit':
            continue
        data = read(b/event['order']/'input.json')
        expected = {u for u, v in inventory.items() if all(item.path in data['related'] for item in v)}
        check(len(expected) == len(data['pairs']) and expected == {p['owner'] for p in data['pairs']},event)
        for entry in data['pairs']:
            owner = entry['owner']
            a,c = inventory[owner]
            check(entry['paths']==[a.path,c.path] and a.path < c.path, owner)
            check(all(k.sha256 == data['related'][k.path] == digest(ROOT/k.path) for k in (a,c)),owner)
            x,y = (ROOT/a.path).read_text(),(ROOT/c.path).read_text()
            check(all(owner+'.md' in s.splitlines()[0] for s in (x,y)),owner)
            original = separate(a.path,x)+separate(c.path,y)
            aligned = pairs.render(a,c,x,y)
            use = aligned is not None and len(aligned.encode()) < len(original.encode())
            body = aligned if use else original
            check(use==entry['paired'] and len(original.encode())==entry['unaligned']
                  and hashlib.sha256(body.encode()).hexdigest()==entry['sha256']
                  and len(body.encode())==entry['sent'],entry)
            count += 1
            both += int(use)
            saved += entry['unaligned']-entry['sent']
            total += entry['unaligned']
    return dict(pairs_checked=count, aligned_pairs=both, separate_pairs=count-both,
                unaligned_evidence_bytes=total, saved_bytes=saved)




def verify():
    v = validate_campaign()
    v.update(validate_queries(), **priority(), slots=slot_usage(), display=verify_display())
    transport=read(CAMPAIGN/'transports.json')
    check(v['slots']['independent_sessions']==transport['validated_responses'] and
          v['slots']['failed_transports']==len(transport['failed_calls']) and
          not transport['admission_violations'] and not transport['unfinished'],'transport')
    for item in transport['failed_calls']+transport['startup_diagnostics']:
        order=CAMPAIGN/item['order']
        check(digest(order/('transport-%d.json'%item['transport'])) == item['record'],item)
        if item in transport['failed_calls']:
            check(item['transport']==1 and read(order/'call.json')['transport']==2
                  and read(order/'transport-1.json')['failed'],item)

    outcome = read(CAMPAIGN/'validation.json')
    check(outcome['global_before'] == outcome['global_after'] and
          outcome['tests_before'] == outcome['tests_after'] and 'no issues' in outcome['scoped_validation'],
          'validation regression')
    check(v['pages']-2 == outcome['typed'],'typed pages')
    return v


if __name__ == '__main__':
    print(json.dumps(verify(),indent=2))

"""Read-only B48 replay at its wiki checkpoint. See report.md for usage."""
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import time

import checks

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]


def read(path):
    return json.loads(path.read_bytes())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


def encode(value, sort=True):
    return json.dumps(value, sort_keys=sort, indent=2, ensure_ascii=False) + '\n'


def require(ok, message):
    if not ok:
        raise ValueError(str(message))


PIN = read(HERE/'manifest.json')
BASE = ROOT/PIN['source']
RULE = PIN['current_rule']
JOBS = read(BASE/'manifest.json')['jobs']
INITIAL = read(BASE/'promotion/plan-initial.json')
SUPPORT = read(BASE/'support.json')
APPROVED = read(BASE/'jobs.json')['approved']
SOURCES = [j for j in JOBS if j['job_id'] in APPROVED]
INDEX = 'wiki/braintree-index.md'
COMPANY = 'wiki/companies/braintree.md'


def freeze():
    tree = {str(f.relative_to(BASE)): digest(f) for f in BASE.rglob('*') if f.is_file()}
    require(len(tree) == PIN['control_files'] and sha(encode(tree)) == PIN['control_sha256'], 'B48 control drift')
    for path, pin in PIN['artifacts'].items():
        require(digest(ROOT/path) == pin, path)
    require(digest(ROOT/RULE) == PIN['rule_sha256'], RULE)
    controls = read(BASE/'authorization.json')['controls']
    require(controls[RULE] == PIN['previous_rule_sha256'] == digest(HERE/'control/braintree-ingest.md'), RULE)
    for path, pin in controls.items():
        if path != RULE:
            require(digest(ROOT/path) == pin, path)
    require(len(SOURCES) == 80 and len(JOBS) == 84, 'scope')


def verify_saved():
    """Run the original verifier unchanged with its exact historical rule."""
    with tempfile.TemporaryDirectory() as work:
        root = Path(work)
        for name in ('wiki', 'raw', 'scripts', 'CLAUDE.md'):
            (root/name).symlink_to(ROOT/name)
        for n in read(BASE/'authorization.json')['controls']:
            if n.startswith('rules/'):
                (root/n).parent.mkdir(parents=True, exist_ok=True)
                (root/n).symlink_to(HERE/'control/braintree-ingest.md' if n == RULE else ROOT/n)
        campaign = root/PIN['source']
        campaign.mkdir(parents=True)
        (root/'tracking/collections').symlink_to(ROOT/'tracking/collections')
        for path in BASE.iterdir():
            if path.name == 'verify.py':
                (campaign/path.name).write_bytes(path.read_bytes())
            else:
                (campaign/path.name).symlink_to(path)
        result = json.loads(subprocess.check_output([sys.executable, '-B', str(campaign/'verify.py')], cwd=root))
        require(result == read(BASE/'verification.json'), 'original verification mismatch')
        return result


def first_pass():
    """Recover source text from approved drafts and pre-review warnings only."""
    docs = {}
    for group in SUPPORT.values():
        for path, pin in group['files'].items():
            if path not in docs:
                docs[path] = (ROOT/path).read_text()
            require(sha(docs[path]) == pin, path)
    for job in JOBS:
        path = job['raw_path']
        docs[path] = (ROOT/path).read_text()
        require(sha(docs[path]) == job['raw_sha256'], path)
    warnings = read(BASE/'proposals/final.json')['files']
    reverse = read(HERE/'control/initial-lines.json')
    by_path = {j['source_target']: j for j in SOURCES}
    for name, stamp in INITIAL['paths'].items():
        if name in by_path:
            j = by_path[name]
            accepted = APPROVED[j['job_id']]
            folder = (ROOT/accepted['receipt']).parent
            text = (folder/'candidate.md').read_text()
            require(sha(text) == accepted['candidate_sha256'], name)
            for before, after in warnings.get(name, []):
                require(text.count(before) == 1, name)
                text = text.replace(before, after)
        else:
            lines = (ROOT/name).read_text().splitlines(True)
            for start, end, old_lines in reversed(reverse.get(name, [])):
                lines[start:end] = old_lines
            text = ''.join(lines)
        require(sha(text) == stamp['after'], 'initial hash '+name)
        docs[name] = text
    return docs


def captions(docs):
    rows = {}
    for j in SOURCES:
        p = j['position']
        rows[p] = '- [['+Path(j['source_target']).stem+']]'
    by_target = defaultdict(dict)
    for j in SOURCES:
        i = j['position']
        for n in [INDEX, COMPANY, *j['concepts']]:
            by_target[n][rows[i]] = i
    matches = defaultdict(list)
    for n, prefixes in by_target.items():
        for line in docs[n].splitlines():
            key = line.partition(']]')[0]+']]'
            if key in prefixes:
                matches[prefixes[key]].append((n, line))
    for j in SOURCES:
        i = j['position']
        entries = matches[i]
        want = {INDEX, COMPANY, *j['concepts']}
        require(len(entries) == len(want) and {n for n, _ in entries} == want and
                len({row for _, row in entries}) == 1, 'caption disagreement '+str(i))
        rows[i] = entries[0][1]
    return rows


def row_data(positions, rows):
    values = {}
    for i in positions:
        j = JOBS[i-1]
        values[i] = dict(url=j['canonical_url'], source=j['source_target'], raw=j['raw_path'],
                         caption=rows[i], concept=next(iter(j['concepts'])))
    return sha(encode(values, False))


def orders(docs, rows, notices, signals):
    """Hash the effective scope, preserving independent decisions for identical inputs only."""
    result = {}
    pins = {}

    def pin(path):
        if path not in pins:
            pins[path] = sha(docs[path])
        return pins[path]

    for n, locked in SUPPORT.items():
        ids = locked['positions']
        files = set(locked['files'])
        for i in ids:
            if i in notices:
                files.update(notices[i][k] for k in ('readme', 'owner'))
        selected = {}
        for key, case in signals.items():
            if case['position'] in ids:
                selected[key] = case
                files.update(case['evidence'])
        evidence = {p: pin(p) for p in sorted(files)}
        receipts = {i: APPROVED[JOBS[i-1]['job_id']] for i in ids}
        pages = {p: pin(p) for p in [n, *locked['partner_concepts'],
                                     *(JOBS[i-1]['source_target'] for i in ids)]}
        result[n] = dict(evidence=evidence, pages=pages, rows=row_data(ids, rows),
                         baseline=INITIAL['paths'][n]['before'], receipts=receipts,
                         contributors=INITIAL['groups'][n], rule=PIN['rule_sha256'],
                         questions=selected)
    return result


def detect(docs):
    rows = captions(docs)
    notices = checks.schedules(SOURCES, docs)
    signals = checks.scan(SOURCES, docs, rows)
    groups = orders(docs, rows, notices, signals)
    additional = {n: sorted(set(g['evidence']) - set(SUPPORT[n]['files'])) for n, g in groups.items()}
    report = dict(signals=signals, recurring_notices=notices,
                  supplemental={n: paths for n, paths in additional.items() if paths},
                  orders={n: sha(encode(g)) for n, g in groups.items()})
    return report, rows, groups


def after_corrections(before):
    """Apply only the saved changes, also reproducing the unrelated root log rebase."""
    docs = before.copy()
    plan = read(BASE/'promotion/plan.json')
    interim = read(BASE/'promotion/plan-before-log-update.json')
    fixes = read(BASE/'promotion/corrections.json')
    original = read(BASE/'proposals/final.json')['files']
    for i, values in fixes['captions'].items():
        for path in [INDEX, COMPANY, *JOBS[int(i)-1]['concepts']]:
            require(docs[path].count(values['old']) == 1, path)
            docs[path] = docs[path].replace(values['old'], values['new'])
    for path, pairs in fixes['files'].items():
        prefix = original.get(path, [])
        require(pairs[:len(prefix)] == prefix, path)
        for old, new in pairs[len(prefix):]:
            require(docs[path].count(old) == 1, path)
            docs[path] = docs[path].replace(old, new)
    require(INITIAL['groups'] == interim['groups'] == plan['groups'], 'group drift')
    require(set(INITIAL['paths']) == set(interim['paths']) == set(plan['paths']), 'scope drift')
    require([p for p in plan['paths'] if interim['paths'][p] != plan['paths'][p]] ==
            plan['concurrent_baselines'] == ['wiki/log.md'], 'rebase')
    for path, v in plan['paths'].items():
        require(sha(docs[path]) == interim['paths'][path]['after'], 'correction '+path)
        if path == 'wiki/log.md':
            docs[path] = (ROOT/path).read_text()
        require(sha(docs[path]) == v['after'] == digest(ROOT/path), 'installed '+path)
    return docs


def saved_decisions(stage, groups):
    initial = stage == 'initial'
    summary = read(BASE/'merge-review'/(stage+'.json'))
    result = {}
    for record in summary:
        n, folder = record['target'], ROOT/record['folder']
        order, answer = read(folder/'input.json'), read(folder/'answer.json')
        g = groups[n]
        require(digest(folder/'input.json') == record['input_sha256']
                and digest(folder/'answer.json') == record['sha256'], n)
        files = SUPPORT[n]['files'] if initial else g['evidence']
        require(order['target'] == n and order['related'] == files and
                order['baseline'] == g['baseline'] and order['direct'] == g['contributors'] and
                order['rows_sha256'] == g['rows'] and order['full_source_review'] and
                {**order['sources'], **order['concepts']} == g['pages'], n)
        require(order['rules'] == read(BASE/'authorization.json')['controls'], n)
        require(set(order['receipts']) == {r['job_id'] for r in g['receipts'].values()}, n)
        for key, pins in order['receipts'].items():
            require(all(APPROVED[key][k] == v for k, v in pins.items()), key)
        require(answer['verdict'] == record['verdict'] and
                bool(answer['required_changes']) == (answer['verdict'] == 'changes_requested'), n)
        if not initial:
            require(answer['verdict'] == 'approved', n)
        result[n] = dict(folder=str(folder.relative_to(BASE)), **answer)
    require(len(result) == len(summary) == len(SUPPORT) == 14, stage)
    return result


def queue(events, responses, groups, docs):
    """Replay complete group results in arrival order, preserving duplicate requests."""
    pending = {}
    arrived = set()
    start = events[0]['time']
    finished = next(e['time'] for e in events if e['op'] == 'merge_end')
    for event in events:
        if event['op'] != 'merge_decision' or event['phase'] != 'merge':
            continue
        n = event['job']
        response = responses[n]
        require(event['order'] == response['folder'] and event['verdict'] == response['verdict']
                and event['time'] <= finished and n not in arrived, n)
        arrived.add(n)
        for index, request in enumerate(response['required_changes']):
            matches = [(key, case) for key, case in groups[n]['questions'].items()
                       if all(p.lower() in request.lower() for p in case['evidence'])]
            require(len(matches) == 1, 'unmatched or ambiguous request '+n)
            key, case = matches[0]
            require(case['source'] in request or case['group'] in request, key)
            # Never infer a second saving for an overlapping report. Keep both texts.
            if key not in pending:
                affected = {k: sha(encode(g)) for k, g in groups.items()
                            if case['source'] in g['pages'] or set(case['claims']).intersection(g['pages'])}
                context = {p: [docs[p].splitlines()[l-1] for l in lines]
                           for p, lines in case['evidence'].items()}
                pending[key] = dict(first_s=round(event['time']-start, 4),
                                    available_lead_s=round(finished-event['time'], 4),
                                    position=case['position'], scope=sha(encode(case)),
                                    affected=affected, passages_sha256=sha(encode(context)), reports=[])
            item = pending[key]
            require(item['scope'] == sha(encode(case)) and n in item['affected'], key)
            item['reports'].append(dict(group=n, order=event['order'], change=index+1,
                                        time_s=round(event['time']-start, 4), request_sha256=sha(request)))
    require(arrived == set(groups), 'first review still open')
    return pending


def controls(before, rows, signals, notices, orders_in, after):
    """Check detection sensitivity and fail-closed dependencies independently of grades."""
    tests = []
    for key, case in signals.items():
        for path, numbers in case['evidence'].items():
            for number in numbers:
                lines = before[path].splitlines(True)
                # The Node guide repeats create/update in callbacks and promises.
                # Preserve the finding while equivalent evidence is still present.
                removed = []
                location = number
                while True:
                    require(location not in removed, (key, path, location))
                    removed.append(location)
                    lines[location-1] = '\n'
                    changed = {**before, path: ''.join(lines)}
                    missing = checks.scan(SOURCES, changed, rows)
                    if key not in missing:
                        break
                    location = missing[key]['evidence'][path][numbers.index(number)]
                # Changing any evidence must independently block every order binding it.
                invalid = [n for n, g in orders_in.items() if path in g['evidence']
                           and sha(changed[path]) != g['evidence'][path]]
                require(case['group'] in invalid, key)
                tests.append(dict(issue=key, file=path, removed_lines=removed, invalidated=invalid))
    for platform in set(v['readme'] for v in notices.values()):
        try:
            checks.schedules(SOURCES, {**before, platform: ''})
        except ValueError:
            continue
        raise ValueError('missing lifecycle notice passed '+platform)
    # Changing a single partner must invalidate all and only consumers of that input.
    for pos in [57, 65]:
        path = JOBS[pos-1]['source_target']
        changed = {**before, path: before[path]+'\n'}
        revised = orders(changed, rows, notices, signals)
        stale = {n for n in revised if orders_in[n] != revised[n]}
        require(stale == {n for n, g in SUPPORT.items() if pos in g['positions']}, path)
    final_rows = captions(after)
    require(not checks.scan(SOURCES, after, final_rows), 'approved text still triggers')
    fixed = {
        13: ['Pay Later guidance conflicts', 'Checkout with Vault'],
        15: ['Pay Later guidance conflicts', 'Vaulted Payments'],
        52: ['July 14, 2025', 'July 14, 2026', 'omits that notice', 'October 1, 2027'],
        57: ['v5 SDK does not support Drop-in UI', 'Android v4 setup'],
        64: ['paypal-app-switch-checkout', 'userAuthenticationEmail', 'email as optional'],
        65: ['September 16, 2026', 'JavaScript SDK', 'December 26', 'disagree'],
        74: ['Android v2', 'Android v3', 'disagree'],
        76: ['client-side Vault flow', 'new or existing Vault customer'],
    }
    for i, fragments in fixed.items():
        require(all(t in after[JOBS[i-1]['source_target']] for t in fragments), i)
    for i, phrase in [(39, 'chargePayPalAccount'), (57, 'excludes Drop-in UI'), (76, 'client-side Vault')]:
        require(phrase in final_rows[i] and phrase not in rows[i], i)
    for i, pair in notices.items():
        require('Contradiction in Drop-in lifecycle dates' in after[JOBS[i-1]['source_target']] and
                Path(pair['owner']).stem in after[JOBS[i-1]['source_target']], i)
    return dict(removed_passages=tests, missing_readmes_blocked=3, source_mutations=2,
                fixed_findings=0, qualified_notices=len(notices))


def benchmark(before, responses, events):
    """Warm in-memory checks only. Both routes reconstruct the same catalog and orders."""
    def run(early):
        rows = captions(before)
        notices = checks.schedules(SOURCES, before) if early else {}
        cases = checks.scan(SOURCES, before, rows) if early else {}
        groups = orders(before, rows, notices, cases)
        if early:
            queue(events, responses, groups, before)
        else:
            for n, g in groups.items():
                require(g['evidence'] == SUPPORT[n]['files'], n)
    run(False)
    run(True)
    samples = []
    for i in range(11):
        pair = {}
        for on in ([True, False] if i % 2 else [False, True]):
            start = time.perf_counter_ns()
            run(on)
            pair['updated' if on else 'baseline'] = (time.perf_counter_ns()-start)/1e6
        samples.append(pair)
    return dict(repetitions=len(samples), samples_ms=samples,
                baseline_ms=median(p['baseline'] for p in samples),
                updated_ms=median(p['updated'] for p in samples),
                increase_ms=median(p['updated']-p['baseline'] for p in samples))



def run():
    freeze()
    before = first_pass()
    result, rows, groups = detect(before)
    if sys.argv[1:] == ['--detect']:
        return result
    require(not sys.argv[1:], 'Usage: replay.py [--detect]')
    require(encode(result) == (HERE/'detection.json').read_text(), 'detection changed')
    # Only now open saved verdicts, final corrections and grades.
    events = [json.loads(s) for s in (BASE/'events.jsonl').read_text().splitlines()]
    initial = saved_decisions('initial', groups)
    work = queue(events, initial, groups, before)
    require(set(work) == set(result['signals']) and len(work) == 8, 'unmatched issues')
    require(sum(len(entry['reports']) for entry in work.values()) == 9, 'lost duplicate')
    require({n: set(v) for n, v in result['supplemental'].items()} ==
            {n: set(v) for n, v in read(BASE/'merge-review/extra.json').items()}, 'missed later evidence')
    after = after_corrections(before)
    fixed, _, final = detect(after)
    require(not fixed['signals'] and fixed['recurring_notices'] == result['recurring_notices'], 'regression')
    approved = saved_decisions('summary', final)
    changed = {n for n in groups if groups[n] != final[n]}
    requests = {n for n, v in initial.items() if v['required_changes']}
    require(changed == {n for n in groups if initial[n]['folder'] != approved[n]['folder']}, 'invalidations')
    require(requests < changed and len(requests) == 4 and len(changed) == 5, 'review scope')
    require({n for item in work.values() for n in item['affected']} == changed, 'dependency coverage')
    for n in requests:
        current = ROOT/PIN['source']/approved[n]['folder']
        original = ROOT/PIN['source']/initial[n]['folder']
        require(read(current/'input.json')['feedback'] == [read(original/'answer.json')], 'lost feedback '+n)
    try:
        queue([e for e in events if e.get('order') != work['pay-later-flow']['reports'][0]['order']],
              initial, groups, before)
    except ValueError as exc:
        require(str(exc) == 'first review still open', exc)
    else:
        raise ValueError('Incomplete first pass accepted')
    mutations = controls(before, rows, result['signals'], result['recurring_notices'], groups, after)
    verification = verify_saved()
    recorded = read(BASE/'metrics.json')
    reproduced = json.loads(subprocess.check_output([sys.executable, '-B', str(BASE/'metrics.py')], cwd=ROOT))
    require(reproduced == recorded, 'original metrics drift')
    local = benchmark(before, initial, events)
    from timing import calculate
    scenarios = calculate(events, work, recorded['B48'], max(0, local['increase_ms'])/1000)
    freeze()
    return dict(control_files=PIN['control_files'], initial_pages=len(INITIAL['paths']),
                exact_final_pages=len(INITIAL['paths']), original_verification=verification,
                merge_groups=len(groups), requested=sorted(requests), invalidated=sorted(changed),
                dependent=sorted(changed-requests), unchanged=sorted(set(groups)-changed),
                initial_signals=len(work), distinct_findings=work, mutation_tests=mutations,
                incomplete_pass_blocked=True, local=local, timing=scenarios,
                meaning='Saved B48 submissions and decisions only. Timing scenarios are estimates. '
                        'No new model outcomes, approvals or writes to the live wiki.')


if __name__ == '__main__':
    print(encode(run()), end='')

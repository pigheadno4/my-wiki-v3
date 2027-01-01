"""Read-only B47 replay. Run with Python 3.11+ and -B. JSON goes to stdout."""
from collections import Counter
import hashlib
import json
import re
from pathlib import Path
from statistics import median
import subprocess
import sys
import tempfile
import time

import checks
from timing import calculate

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
read = lambda p: json.loads(p.read_bytes())
sha = lambda text: hashlib.sha256(text.encode()).hexdigest()
file_hash = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
encode = lambda obj: json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2) + '\n'
PINS = read(HERE/'manifest.json')
BASE = ROOT/PINS['source']
RULE = PINS['current_rule']
JOBS = read(BASE/'manifest.json')['jobs']
ORIGINAL = read(BASE/'promotion/plan-initial.json')
FINAL = read(BASE/'promotion/plan.json')
APPROVED = read(BASE/'jobs.json')['approved']
INDEX = 'wiki/braintree-index.md'
COMPANY = 'wiki/companies/braintree.md'
OTHER = 'wiki/sources/braintree/source-braintree-get-started-payment-methods.md'


def freeze():
    frozen = {str(f.relative_to(BASE)): file_hash(f) for f in BASE.rglob('*') if f.is_file()}
    assert len(frozen) == PINS['control_files'] and sha(encode(frozen)) == PINS['control_sha256']
    for key in ('artifacts', 'supplemental'):
        for p, h in PINS[key].items():
            assert file_hash(ROOT/p) == h, p
    assert file_hash(ROOT/RULE) == PINS['rule_sha256']
    assert read(BASE/'campaign.json')['state'] == 'complete'


def verified_control():
    """Use the original verifier unchanged, with the exact rule it was issued under."""
    with tempfile.TemporaryDirectory() as work:
        root = Path(work)
        for name in ('wiki', 'raw', 'scripts', 'CLAUDE.md'):
            (root/name).symlink_to(ROOT/name)
        for path in read(BASE/'authorization.json')['controls']:
            if path.startswith('rules/'):
                (root/path).parent.mkdir(parents=True, exist_ok=True)
                (root/path).symlink_to(HERE/'control/braintree-ingest.md' if path == RULE else ROOT/path)
        campaign = root/PINS['source']
        campaign.mkdir(parents=True)
        for f in BASE.iterdir():
            if f.name == 'verify.py':
                (campaign/f.name).write_bytes(f.read_bytes())
            else:
                (campaign/f.name).symlink_to(f)
        result = json.loads(subprocess.check_output([sys.executable, '-B', str(campaign/'verify.py')], cwd=root))
        assert result == read(BASE/'verification.json')
        return result


def prepare():
    """Recover the 65 exact pre-merge files, plus every first draft and previous source."""
    primary = {j['source_target']: j for j in JOBS}
    before, after, first, reviews = {}, {}, {}, {}
    reverse = read(HERE/'control/initial-lines.json')
    assert ORIGINAL['groups'] == FINAL['groups']
    assert set(ORIGINAL['paths']) == set(FINAL['paths'])
    for name, node in ORIGINAL['paths'].items():
        after[name] = text = (ROOT/name).read_text()
        assert sha(text) == FINAL['paths'][name]['after']
        if name in primary:
            j = primary[name]
            folder = BASE/'attempts'/j['job_id']
            first[name] = (folder/'attempt-1/candidate.md').read_text()
            reviews[name] = read(folder/'attempt-1/review.json')
            assert reviews[name]['review_scope'] == 'full'
            for attempt in sorted(folder.glob('attempt-*')):
                original = (attempt/'candidate.md').read_text()
                assert sha(checks.restore_previous(j, original)) == j['source_before_sha256']
                assert read(attempt/'receipt.json')['source_page'] == original
                assert read(attempt/'review.json') == read(attempt/'reviewer/answer.json')
            record = APPROVED[j['job_id']]
            text = read(ROOT/record['receipt'])['source_page']
        elif name in reverse:
            lines = text.splitlines(True)
            for start, stop, old in reversed(reverse[name]):
                lines[start:stop] = old
            text = ''.join(lines)
        assert sha(text) == node['after'], name
        before[name] = text
    for j in JOBS:
        for key in ('raw', 'previous'):
            name = j[key+'_path']
            text = (ROOT/name).read_text()
            assert sha(text) == j[key+'_sha256']
            before[name] = after[name] = text
    for name in PINS['supplemental']:
        before[name] = after[name] = (ROOT/name).read_text()
    assert json.loads(before[checks.META])['notes_sha256'] == sha(before[checks.NOTES])
    return before, after, first, reviews


def inspect_history(first, docs):
    flags = {}
    for j in JOBS:
        result = checks.inherited(first[j['source_target']], docs.get(j['previous_path'], ''),
                                  docs.get(j['raw_path'], ''))
        for key, detail in result.items():
            assert key not in flags
            flags[key] = dict(position=j['position'], job=j['job_id'], **detail)
    return flags


def orders(docs, comparisons):
    """Bundle the relevant partner pages for each contributor, separately for each target."""
    catalogs = {}
    for path in (INDEX, COMPANY):
        lookup = {}
        for row in docs[path].splitlines():
            if row.startswith('- [[source-braintree-'):
                slug = row[4:].split(']]', 1)[0]
                assert slug not in lookup
                lookup[slug] = row
        catalogs[path] = lookup
    bundles = {}
    for target, positions in ORIGINAL['groups'].items():
        selected, pages = set(positions), {target}
        topics = []
        for name, issue in comparisons.items():
            if target == issue['target'] or set(positions).intersection(issue['positions']):
                topics.append(name)
                selected.update(issue['positions'])
                pages.update(issue['lines'])
                for pos in issue['positions']:
                    pages.update(JOBS[pos-1]['concepts'])
                if issue['target'] == checks.SECURE:
                    # The first order also covers the earlier 3DS overview and its owner.
                    selected.update(j['position'] for j in JOBS
                                    if '/3d-secure/overview-' in j['raw_path'])
        pins = {}
        for pos in sorted(selected):
            job = JOBS[pos-1]
            src = job['source_target']
            receipt = APPROVED[job['job_id']]
            pins[src] = [receipt['receipt_sha256'], receipt['review_sha256'], job['source_before_sha256']]
            pages.update([src, job['raw_path'], job['previous_path']])
            related_sources = list(job['secondary'])
            if '/payment-methods/secure-remote-commerce-' in job['raw_path']:
                related_sources.append(OTHER)
            for related in related_sources:
                pages.add(related)
                header = docs[related].split('---', 2)[1]
                pages.update('raw/' + name for name in re.findall(r'^  - "(braintree/.+?\.md)"', header, re.M))
            # Bind to only the affected catalog rows, not unrelated navigation.
            for p in (INDEX, COMPANY):
                row = catalogs[p][Path(src).stem]
                pins[p + '#' + Path(src).stem] = sha(row)
        for p in sorted(pages):
            pins['content/' + p] = sha(docs[p])
            if p in ORIGINAL['paths']:
                pins['baseline/' + p] = ORIGINAL['paths'][p]['before']
        pins[RULE] = PINS['rule_sha256']
        bundles[target] = dict(positions=sorted(selected), topics=sorted(topics),
                               paths=sorted(pages), digest=sha(encode(pins)))
    return bundles


def assert_inputs(expected, inputs, comparisons):
    for target, bundle in expected.items():
        for path in bundle['paths']:
            if path not in inputs or not inputs[path]:
                raise ValueError((target, path))
    changed = invalidate(expected, orders(inputs, comparisons))
    if changed:
        raise ValueError(changed)


def invalidate(before, after):
    return sorted(t for t in before if before[t]['digest'] != after[t]['digest'])


def validate_findings(hist, conflicts, before, after, first, reviews):
    # Only after detection, match the prior reviews and grade the proposed routing.
    assert set(hist) == {'3ds-scope', 'debug-scope'}
    assert len(hist['3ds-scope']['history_lines']) == 3
    pure = {v['job'] for v in hist.values()}
    assert pure == set(read(BASE/'source-holds.json'))
    routes = {}
    for j in JOBS:
        src, job = j['source_target'], j['job_id']
        r = reviews[src]
        flag = job in pure
        routes[job] = checks.route(r['required_changes'], flag)
        assert (routes[job] == 'accepted') == (r['verdict'] == 'approved')
        if flag:
            assert routes[job] == 'history' and r['verdict'] == 'changes_requested'
            final = APPROVED[job]
            assert final['inherited_correction'] and final['attempt'] == 3
            held = (BASE/'attempts'/job/'attempt-3/candidate.md').read_text()
            assert held.split(checks.HISTORY)[1] == first[src].split(checks.HISTORY)[1]
            assert held.split(checks.HISTORY)[0] != first[src].split(checks.HISTORY)[0]
            assert held.split(checks.HISTORY)[0] == before[src].split(checks.HISTORY)[0]
            assert checks.route(r['required_changes'] + ['Edit current overview'], flag) != 'history'
            assert checks.route(r['required_changes'], False) != 'history'
    assert not inspect_history(after, after)
    assert {n[:2] for n,r in routes.items() if r == 'mixed_or_uncertain'} == {'04', '18', '37'}
    assert Counter(routes.values()) == dict(accepted=34, worker=6, mixed_or_uncertain=3, history=2)
    prior = read(BASE/'merge-review/initial.json')
    assert len(prior) == 14
    assert {r['target'] for r in prior if r['verdict']=='changes_requested'} == {
        i['target'] for i in conflicts.values()}
    gold = {'src-cutoff': ('January 20', 'compatib'), 'compose-minimum': ('5.29.0', '5.33.0'),
            'ios-initializer': ('apiClient', 'authorization'), 'cryptogram': ('Visa', 'Mastercard')}
    assert set(conflicts) == set(gold)
    for item in prior:
        folder = ROOT/item['folder']
        order = read(folder/'input.json')
        assert file_hash(folder/'input.json') == item['input_sha256']
        assert file_hash(folder/'answer.json') == item['sha256']
        assert order['staged'] == sha(before[item['target']])
        findings = read(folder/'answer.json')
        assert item['verdict'] == findings['verdict']
        for key, record in conflicts.items():
            if item['target'] != record['target']:
                continue
            for term in gold[key]:
                assert term in str(findings['required_changes']), (key, term)
                assert term in after[item['target']], (key, term)
    assert conflicts['cryptogram']['eligible'] == ['Visa','Mastercard','American Express']
    for key in ('ios-initializer', 'cryptogram'):
        result = conflicts[key]
        for i in result['positions']:
            src = JOBS[i-1]['source_target']
            peer, = [JOBS[k-1]['source_target'] for k in result['positions'] if k != i]
            assert 'Contradiction' in after[src] and Path(peer).stem in after[src]
    assert 'The earlier guide limited compatibility' in after[checks.SECURE]
    assert 'component minimum alone' in after[checks.ANDROID]
    return routes


def regress(hist, conflicts, before, after, first, initial):
    # For each issue, withhold each side in memory. An incomplete packet must block.
    missing, changed = [], []
    for key, alert in hist.items():
        j = JOBS[alert['position']-1]
        p = j['source_target']
        earlier, approved = first[p].split(checks.HISTORY), before[p].split(checks.HISTORY)
        # Try only the saved history change against the first submission, never approve it.
        proposal = earlier[0] + checks.HISTORY + approved[1]
        assert proposal != before[p] and proposal != first[p]
        assert not checks.inherited(proposal, before[j['previous_path']], before[j['raw_path']])
        for field in ('previous_path','raw_path'):
            path = j[field]
            assert key not in inspect_history(first, {**before, path: ''})
            try:
                assert_inputs(initial, {**before, path: ''}, conflicts)
            except ValueError:
                pass
            else:
                raise AssertionError(path)
            missing.append([key, path])
    # The intermediate correction still left a duplicate unsupported statement.
    job = hist['3ds-scope']['job']
    interim = (BASE/'history-review'/job/'candidate.md').read_text()
    assert '3ds-scope' in inspect_history({**first, JOBS[4]['source_target']:interim}, before)
    for key, issue in conflicts.items():
        for path in issue['lines']:
            absent = {**before, path: ''}
            assert key not in checks.merge(JOBS, absent), (key, path)
            try:
                assert_inputs(initial, absent, conflicts)
            except ValueError:
                missing.append([key, path])
            else:
                raise AssertionError(path)
    for p in (checks.NOTES, checks.FRAUD, JOBS[39]['raw_path'], JOBS[29]['source_target']):
        stale = {**before, p: before[p] + '\n'}
        try:
            assert_inputs(initial, stale, conflicts)
        except ValueError as exc:
            changed.append(dict(input=p, invalidated=exc.args[0]))
        else:
            raise AssertionError(p)
    assert set(changed[0]['invalidated']) == {checks.ANDROID, checks.METHODS}
    assert set(changed[1]['invalidated']) == {checks.SECURE, checks.METHODS}
    assert set(changed[2]['invalidated']) == {checks.FORWARD, checks.PLATFORM}
    assert changed[3]['invalidated'] == [checks.IOS]
    # A genuine disagreement remains present in the dated evidence after qualification.
    assert set(checks.merge(JOBS, after)) == {'cryptogram', 'ios-initializer'}
    return dict(withheld=missing, stale_inputs=changed, changed_first_drafts_held=2,
                duplicate_survived_partial_repair=True)


def verify_coverage(conflicts, before, after):
    original = orders(before, conflicts)
    updated = orders(after, conflicts)
    assert_inputs(original, before, conflicts)
    assert_inputs(updated, after, conflicts)
    impacted = invalidate(original, updated)
    summary = read(BASE/'merge-review/summary.json')
    baseline = {v['target']: v for v in read(BASE/'merge-review/initial.json')}
    refreshed = sorted(v['target'] for v in summary if v['folder'] != baseline[v['target']]['folder'])
    assert impacted == refreshed and len(impacted) == 6
    extra = set(impacted) - {item['target'] for item in conflicts.values()}
    assert extra == {checks.METHODS, checks.PLATFORM}
    # Check actual first evidence requests independently against each proposed bundle.
    needs = {
        checks.METHODS: [checks.ANDROID, checks.NOTES, checks.SECURE, checks.FRAUD,
                         checks.OWNER, JOBS[7]['previous_path'], JOBS[2]['previous_path']],
        checks.PLATFORM: [checks.FORWARD, JOBS[39]['raw_path'], JOBS[39]['previous_path'],
                          JOBS[39]['source_target'], JOBS[0]['source_target']]}
    for group, paths in needs.items():
        assert set(paths) <= set(original[group]['paths'])
        assert set(paths) <= set(updated[group]['paths'])
    for v in summary:
        order = read(ROOT/v['folder']/'input.json')
        assert v['verdict'] == 'approved'
        packet = updated[v['target']]
        assert set(order['jobs']) <= set(packet['positions'])
        assert set(order.get('merged_files', {})) <= set(packet['paths']) | {INDEX, COMPANY}
    # Includes 14 first decisions, four required corrections and five dependency calls.
    followups = []
    for target in extra:
        for response in sorted((BASE/'merge-review'/Path(target).stem).glob('*/answer.json')):
            if read(response)['verdict'] == 'changes_requested':
                followups.append(str(response.relative_to(BASE)))
    assert len(followups) == 3
    requests = ' '.join(' '.join(read(BASE/p)['required_changes']) for p in followups)
    for term in ('5.33.0', 'dated 3DS', 'fraud-tools article', 'tokenization error captures'):
        assert term in requests, term
    details = dict(rechecked=impacted, dependent_evidence_requests=sorted(followups),
                   required_evidence=needs, initial_order_pins=original,
                   refreshed_pins={k: updated[k]['digest'] for k in impacted})
    return details, original


def benchmark(before, first):
    # Paired in-memory local work only. Excludes loading, disk checks and models.
    def sample(enriched):
        t = time.perf_counter()
        alerts = {}
        if enriched:
            inspect_history(first, before)
            alerts = checks.merge(JOBS, before)
        orders(before, alerts)
        return (time.perf_counter() - t)*1000
    sample(False)
    sample(True)
    pairs = []
    for i in range(11):
        x, y = (True, False) if i % 2 else (False, True)
        data = {x:sample(x), y:sample(y)}
        pairs.append([round(data[False], 4), round(data[True], 4)])
    return dict(pairs_ms=pairs, direct_ms=median(a for a,b in pairs),
                enriched_ms=median(b for a,b in pairs),
                paired_delta_ms=round(median(b-a for a,b in pairs),4))


def run(detection_only):
    freeze()
    before, after, first, reviews = prepare()
    hist = inspect_history(first, before)
    alerts = checks.merge(JOBS, before)
    detected = dict(history=hist, merges=alerts)
    if detection_only:
        return detected
    assert detected == read(HERE/'detection.json')
    routes = validate_findings(hist, alerts, before, after, first, reviews)
    coverage, initial = verify_coverage(alerts, before, after)
    tests = regress(hist, alerts, before, after, first, initial)
    control = verified_control()
    measurements = benchmark(before, first)
    events = [json.loads(line) for line in (BASE/'events.jsonl').read_text().splitlines()]
    model = calculate(events, {k for k,v in routes.items() if v == 'history'},
                      max(0, measurements['paired_delta_ms'])/1000)
    observed = read(BASE/'metrics.json')['B47']
    assert model['observed']['elapsed_s'] == observed['seconds']
    assert model['observed']['no_call_active_s'] == observed['windows']['overall']['no_role_active_s']
    assert round(model['observed']['through_install_s'], 3) == observed['timeline_s']['install_end']
    freeze()
    return dict(frozen=control, history_routes={k:v for k,v in routes.items() if v != 'accepted'},
                recovered_initial=len(ORIGINAL['paths']), final_exact=len(FINAL['paths']),
                order_checks=coverage, negative_tests=tests, local=measurements, scenarios=model,
                fresh_calls=0, input_sha256=file_hash(HERE/'manifest.json'),
                detector_sha256=file_hash(HERE/'detection.json'),
                scripts={f.name:file_hash(f) for f in HERE.glob('*.py')})


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Replay requires Python assertions enabled')
    if sys.argv[1:] not in ([], ['--detect']):
        raise SystemExit('usage: replay.py [--detect]')
    print(encode(run('--detect' in sys.argv)), end='')

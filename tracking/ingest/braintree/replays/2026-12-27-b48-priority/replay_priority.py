"""Read-only largest-first replay using the two frozen B48 runs. Python 3.11+."""
import heapq
import json
import shutil
import sys
import tempfile
import time
from collections import Counter
from hashlib import sha256
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
ARCHIVE = HERE.with_name('2026-12-27-b48-review')
LIVE = HERE.parents[1]/'braintree-campaign-48'
RULE = Path('rules/psp/braintree-ingest.md')
sys.path.insert(0, str(ROOT))
from scripts.braintree_merge_order import ReviewOrder, next_review, try_admit
from scripts.stripe_ingest_scheduler import CallPool


def check(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    return json.loads(path.read_bytes())


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def encode(value):
    return json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False) + '\n'


PIN = read(HERE/'manifest.json')
HISTORY = read(ARCHIVE/'results.json')
METRICS = read(LIVE/'metrics.json')['B48']
EVENTS = [json.loads(r) for r in (LIVE/'events.jsonl').read_text().splitlines()]
STAGES = ('merge', 'merge_correction')


def verify_pins():
    for key, folder in [('original', LIVE), ('prior', ARCHIVE)]:
        hashes = {str(p.relative_to(folder)): digest(p) for p in folder.rglob('*') if p.is_file()}
        check(len(hashes) == PIN[key]['count'] and sha256(encode(hashes).encode()).hexdigest()
              == PIN[key]['sha256'], key+' archive changed')
    for path, key in [(ROOT/RULE, 'rule_after'), (HERE/'control'/RULE.name, 'rule_before'),
                      (ROOT/'scripts/braintree_merge_order.py', 'selector'),
                      (ROOT/'tests/test_braintree_merge_order.py', 'test_sha256')]:
        check(digest(path) == PIN[key], path)


def checkpoint(root):
    """Run both historical checks against their own rules. Never edit a live file."""
    root = root.resolve()
    for p in ('CLAUDE.md', 'scripts', 'raw', 'tracking/collections'):
        (root/p).parent.mkdir(exist_ok=True, parents=True)
        (root/p).symlink_to(ROOT/p)
    for p in read(LIVE/'authorization.json')['controls']:
        if p.startswith('rules/'):
            (root/p).parent.mkdir(exist_ok=True, parents=True)
            (root/p).symlink_to(HERE/'control'/RULE.name if p == str(RULE) else ROOT/p)
    (root/'wiki').mkdir()
    for p in (ROOT/'wiki').iterdir():
        if p.name != 'log.md':
            (root/'wiki'/p.name).symlink_to(p)
    name = 'wiki/log.md'
    log = (ROOT/name).read_text()
    anchor = '## [2026-12-27] ingest | Braintree website B48\n'
    check(log.count(anchor) == 1, 'missing or duplicate B48 log entry')
    (root/name).write_text(log[:log.index('## [')]+log[log.index(anchor):])
    for p, hashes in read(LIVE/'promotion/plan.json')['paths'].items():
        check(digest(root/p) == hashes['after'], 'B48 checkpoint mismatch '+p)
    base = root/LIVE.relative_to(ROOT)
    base.parent.mkdir(exist_ok=True, parents=True)
    base.symlink_to(LIVE)
    previous = root/ARCHIVE.relative_to(ROOT)
    shutil.copytree(ARCHIVE, previous)
    sys.path.insert(0, str(previous))
    import replay
    check(replay.ROOT == root, 'incorrect historical layout')
    # Includes the original verifier, the 29 passage tests and saved query checks.
    prior = replay.run()
    for key in HISTORY.keys()-{'timing', 'local'}:
        check(prior[key] == HISTORY[key], 'historical checks changed '+key)
    check(prior['timing']['observed'] == HISTORY['timing']['observed'], 'historical clock')
    return replay


def at(events, op):
    return next(e['time'] for e in events if e['op'] == op)


def capture(phase):
    """Get size and identity from the pinned prompt, durations only for replay."""
    begin = at(EVENTS, phase+'_start')
    end = at(EVENTS, phase+'_end')
    calls = {}
    for event in EVENTS:
        if event.get('phase') != phase or event['op'] != 'dispatch':
            continue
        path = event['order']
        folder = LIVE/path
        meta = read(folder/'call.json')
        data = read(folder/'input.json')
        check(meta['prompt_sha256'] == event['prompt_sha256'] and
              PIN['recorded_bytes'][path] == meta['bytes'] and
              event['transport'] == 1 and meta['order'] == path, path)
        target = data['target']
        check(target not in calls and target in read(LIVE/'promotion/plan.json')['groups'], target)
        entry = ReviewOrder(target, min(data['direct']), meta['bytes'], event['prompt_sha256'])
        times = {e['op']:e['time'] for e in EVENTS if e.get('order') == path}
        check(times['dispatch'] <= times['result'] <= times['release'] <= times['merge_decision'] <= end, path)
        calls[target] = dict(order=entry, path=path, start=times['dispatch']-begin,
                             duration=times['release']-times['dispatch'],
                             decision=times['merge_decision']-times['dispatch'])
    check(len(calls) == (14 if phase == 'merge' else 5), phase)
    return calls, end-begin


def waits(calls, capacity):
    """Retain the measured gap at each rank after both a slot and the dispatcher are free."""
    last = 0.
    releases = []
    delays = []
    for record in calls.values():
        if len(releases) == capacity:
            last = max(last, heapq.heappop(releases))
        t = record['start']
        check(t >= last, 'historical capacity exceeded')
        delays.append(t-last)
        heapq.heappush(releases, t+record['duration'])
        last = t
    return delays


def replay_stage(phase, calls, elapsed, pool):
    """Reserve the real reduced pool locally. Virtual time advances at recorded releases."""
    capacity = pool.fallback
    ready = {n: c['order'] for n, c in reversed(list(calls.items()))}
    running = []
    changes = {}
    records = []
    last = 0.
    tail = elapsed - max(c['start'] + c['decision'] for c in calls.values())
    check(tail >= 0, 'negative tail')
    try:
        for rank, gap in enumerate(waits(calls, capacity), 1):
            if len(running) == capacity:
                last = max(last, running[0][0])
            last += gap
            while running and running[0][0] <= last:
                heapq.heappop(running)[2].close()
            admitted = try_admit(ready, pool, lambda x: x == calls[x.target]['order'])
            check(admitted is not None, 'lease not available')
            key, lease = admitted
            item = calls[key.target]
            heapq.heappush(running, (last+item['duration'], key.target, lease))
            changes[item['path']] = last - item['start']
            records.append(dict(rank=rank, target=key.target, bytes=key.byte_count,
                                original_rank=list(calls).index(key.target)+1,
                                original_start_s=round(item['start'], 6), priority_start_s=round(last, 6),
                                service_s=round(item['duration'], 6),
                                priority_decision_s=round(last+item['decision'], 6)))
        check(not ready and len(changes) == len(calls), 'unsettled orders')
        check([r['bytes'] for r in records] == sorted([r['bytes'] for r in records], reverse=True),
              'priority inversion')
        duration = max(c['start'] + changes[c['path']] + c['decision'] for c in calls.values()) + tail
        check(duration >= max(t for t, _, _ in running), phase+' incomplete')
        return dict(calls=records, observed_s=elapsed, priority_s=duration,
                    saved_s=elapsed-duration, preserved_launch_gaps_s=sum(waits(calls, capacity))), changes
    finally:
        for _, _, lease in running:
            lease.close()


def retime(phases, shifts):
    """Change the two passes only. Keep the entire between-pass gap for overlap modeling."""
    updated = []
    for event in EVENTS:
        row = dict(event)
        for phase in STAGES:
            start, end = at(EVENTS, phase+'_start'), at(EVENTS, phase+'_end')
            if event['time'] >= end:
                row['time'] -= phases[phase]['saved_s']
            elif start <= event['time'] < end:
                if event.get('order') in shifts:
                    row['time'] += shifts[event['order']]
                else:
                    check(event['op'] == phase+'_start', 'unexpected overlapping work')
        updated.append(row)
    updated.sort(key=lambda e: e['time'])
    for key in shifts:
        a = [e for e in EVENTS if e.get('order') == key]
        b = [e for e in updated if e.get('order') == key]
        check([r['op'] for r in a] == [r['op'] for r in b], key)
        check(all(abs((p['time']-a[0]['time'])-(q['time']-b[0]['time'])) < 1e-6
                  for p, q in zip(a, b)), 'role timing changed')
    return updated


def measure_ordering(batches):
    """Measure only coordinator selection. Compare draining ready mappings on identical inputs."""
    def drain(ranked):
        for original in batches:
            pending = original.copy()
            while pending:
                item = next_review(pending.values()) if ranked else next(iter(pending.values()))
                del pending[item.target]

    for mode in (True, False):
        drain(mode)
    pairs = []
    for i in range(11):
        row = {}
        for ranked in (bool(i % 2), not bool(i % 2)):
            start = time.perf_counter_ns()
            for _ in range(500):
                drain(ranked)
            row['ranked' if ranked else 'ordered'] = (time.perf_counter_ns()-start)/500/1e6
        pairs.append(row)
    return dict(pairs_ms=pairs, repeats=500, ordered_ms=median(x['ordered'] for x in pairs),
                ranked_ms=median(x['ranked'] for x in pairs),
                delta_ms=median(x['ranked']-x['ordered'] for x in pairs))


def audit_clock(events):
    base = events[0]['time']
    count = 0
    last = base
    limit = 10
    idle = through = 0.
    waiting = set()
    install = at(events, 'install_end')
    phases = Counter()
    for e in events:
        t = e['time']
        if not waiting:
            idle += t-last
            through += max(0, min(install, t)-last)
        if e['op'] == 'fallback':
            limit = 8
        if e['op'] == 'dispatch':
            check(len(waiting) < limit and e['order'] not in waiting, 'capacity or duplicate')
            waiting.add(e['order'])
            phases[e['phase']] += 1
            count += 1
        if e['op'] == 'release':
            waiting.remove(e['order'])
        last = t
    check(not waiting and count == 328 and phases == METRICS['slots']['calls'], 'coverage')
    return dict(seconds=last-base, through_install_s=install-base, no_role_active_s=idle,
                merge_through_install_s=install-at(events, 'merge_start'),
                pre_install_idle_s=through)


def run():
    verify_pins()
    with tempfile.TemporaryDirectory() as scratch:
        root = Path(scratch).resolve()
        old = checkpoint(root)
        from timing import calculate
        pool = CallPool(root, 10, 8)
        check(at(EVENTS, 'fallback') < at(EVENTS, 'merge_start'), 'expected reduced pool')
        pool.reduce()
        phases, shifts, sizes = {}, {}, []
        for phase in STAGES:
            calls, duration = capture(phase)
            sizes.append({k: v['order'] for k, v in calls.items()})
            phases[phase], delta = replay_stage(phase, calls, duration, pool)
            shifts.update(delta)
        check(set(shifts) == set(PIN['recorded_bytes']), 'missing merge call')
        timeline = retime(phases, shifts)
        observed = audit_clock(EVENTS)
        projected = audit_clock(timeline)
        for key in ('seconds', 'through_install_s', 'no_role_active_s', 'merge_through_install_s'):
            check(abs(observed[key]-METRICS[key]) < .002, key)
        extra = measure_ordering(sizes)
        before = old.first_pass()
        detection, rows, groups = old.detect(before)
        check(encode(detection) == (ARCHIVE/'detection.json').read_text(), 'pre-correction detection')
        ungraded = set(detection['signals'])
        decisions = old.saved_decisions('initial', groups)
        queue = old.queue(timeline, decisions, groups, before)
        check(set(queue) == ungraded == set(HISTORY['distinct_findings']) and len(queue) == 8, 'issue set')
        for key, item in queue.items():
            saved = HISTORY['distinct_findings'][key]
            for field in ('scope', 'position', 'affected', 'passages_sha256'):
                check(item[field] == saved[field], key)
            def reports(entry):
                return sorted((u['group'], u['change'], u['request_sha256']) for u in entry['reports'])
            check(reports(item) == reports(saved), key)
        require_count = sum(len(i['reports']) for i in queue.values())
        check(require_count == 9, 'duplicate or late report lost')
        corrected = old.after_corrections(before)
        findings, _, settled = old.detect(corrected)
        check(not findings['signals'], 'unresolved corrected claims')
        stale = sorted(n for n in settled if groups[n] != settled[n])
        check(stale == HISTORY['invalidated'] == sorted(sizes[1]), 'recheck targets changed')
        approvals = old.saved_decisions('summary', settled)
        check(len(approvals) == 14, 'missing saved decisions')
        # Validate the former estimate exactly before re-evaluating the arrival order.
        cost = HISTORY['timing']['measured_local_increment_s']
        check(calculate(EVENTS, HISTORY['distinct_findings'], METRICS, cost) == HISTORY['timing'],
              'earlier estimate mismatch')
        charge = max(0., extra['delta_ms'])/1000
        alt = calculate(timeline, queue, {**METRICS, **projected}, cost+charge)
        check(abs(alt['observed']['overhead_through_install_s']-projected['pre_install_idle_s']) < .001,
              'unexpected change in idle accounting')
        # The previous timing model reports advances relative to its input schedule.
        # Convert these to savings relative to both frozen baselines.
        def compare(row):
            actual = HISTORY['timing']['observed']
            prior = HISTORY['timing']['combined']
            data = {k:v for k, v in row.items() if k != 'saved_s'}
            for label, reference in [('live', actual), ('prior', prior)]:
                data['vs_'+label] = {
                    k: dict(saved_s=round(reference[k]-row[k], 4),
                            reduction_pct=round(100*(1-row[k]/reference[k]), 2))
                    for k in ('seconds','through_install_s','merge_through_install_s',
                              'no_role_s','overhead_through_install_s')}
            return data
        scenarios = dict(live=HISTORY['timing']['observed'], prior=HISTORY['timing']['combined'],
                         priority_only=compare(alt['observed']), combined=compare(alt['combined']),
                         no_overlap=compare(alt['no_new_overlap']),
                         all_movable_equal_shares=compare(alt['all_movable_equal_shares']))
        sensitivity = {}
        for key in ('no_new_overlap', 'combined', 'all_movable_equal_shares'):
            sensitivity[key] = round(HISTORY['timing'][key]['seconds']-alt[key]['seconds'], 4)
        checks = HISTORY['mutation_tests']
        verify_pins()
        return dict(phases=phases, scenarios=scenarios, additional_saving_same_assumptions_s=sensitivity,
                    local_ordering=extra, roles=METRICS['slots'], issue_arrivals=queue,
                    quality=dict(issues=len(queue), reports=require_count, after=len(findings['signals']),
                                 approvals=len(approvals), rechecked=stale, original_verification=old.verify_saved(),
                                 evidence_removals=len(checks['removed_passages']),
                                 absent_readmes=checks['missing_readmes_blocked'],
                                 modified_sources=checks['source_mutations'],
                                 notices=checks['qualified_notices'], exact_initial_files=len(old.INITIAL['paths']),
                                 exact_final_files=len(read(LIVE/'promotion/plan.json')['paths'])),
                    assumptions=dict(service='Observed B48 dispatch to release, cost fixed per prompt',
                                     order='Size of each saved complete prompt at dispatch, measured in UTF-8 bytes',
                                     capacity='Observed ten then eight, both review passes at eight',
                                     coverage='The previous replay and historical verifier ran at their pinned rules. '
                                              'The new schedule reuses the same nine reports and saved approvals.',
                                     timing='Estimates only. All gaps kept by admission rank. Single-coordinator overlap '
                                            'is recalculated from complete decisions. No new model calls or promotion.'))


if __name__ == '__main__':
    print(encode(run()), end='')

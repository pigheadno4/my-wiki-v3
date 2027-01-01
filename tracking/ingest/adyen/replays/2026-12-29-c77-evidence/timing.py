"""Measure local replay work. All timings involving changed model behaviour are scenarios."""
import argparse
from collections import Counter
from pathlib import Path
from statistics import median
from time import perf_counter_ns

from evidence import BASE, HERE, Corpus, check, dump, frozen, read, sha
from replay import Batch


def union(intervals, start, end):
    events = sorted((at, delta) for s, t in intervals.values() for at, delta in [(s, 1), (t, -1)])
    previous, active, peak = start, 0, 0
    durations = Counter()
    for at, delta in events:
        check(previous <= at <= end, 'clock order')
        durations[active] += at - previous
        previous = at
        active += delta
        peak = max(peak, active)
        check(0 <= active <= 10, 'shared job limit')
    check(active == 0, 'unfinished')
    durations[0] += end - previous
    return dict(seconds=end-start, idle=durations[0], active=end-start-durations[0],
                peak=peak, slots=sum(n * dt for n, dt in durations.items()), calls=len(intervals))


def timeline(events, charge):
    starts = {e['order']: e['clock'] for e in events if e['op'] == 'dispatch'}
    finishes = {e['order']: e['clock'] for e in events if e['op'] == 'release'}
    calls = {order: (start, finishes[order]) for order, start in starts.items()}
    start, end = min(starts.values()), next(e['clock'] for e in events if e['op'] == 'validation_end')
    original = union(calls, start, end)
    live = read(BASE / 'metrics.json')
    error = original['seconds'] - live['first_dispatch_to_validation_s']
    check(abs(error) < .001 and abs(original['idle'] - live['no_active_call_s']) < .001 and
          len(calls) == 337 and original['peak'] == 10 and live['fallback'] == 0, 'live comparison')
    # Scenario only. Replace the defective order at its scheduled time using the duration
    # of the correct review. Require both other final topics to finish first as originally.
    failed = 'attempts/adyen-3071/4/reviewer'
    repair = failed + '-replacement'
    last = 'merge-review/adyen-platforms/2'
    t, u = calls[failed]
    new_duration = finishes[repair] - starts[repair]
    approval = next(e['clock'] for e in events if e['op'] == 'approved' and
                    e['job'] == 'adyen-3071' and e['attempt'] == 4)
    lag = approval - finishes[repair]
    guard = max(e['clock'] for e in events if e['op'] == 'merge_review' and
                e['job'] != 'adyen-platforms')
    check(approval > guard and t + new_duration < u and starts[last] > approval, 'last dependency')
    affected = dict(calls)
    del affected[failed]
    affected[repair] = (t, t + new_duration)
    # Keep the approval-processing lag and independent topic calls. Only the final
    # Platforms proposal, call and installation move, with their recorded gaps.
    unlock = max(t + new_duration + lag, guard)
    gain = approval - unlock
    affected[last] = (starts[last] - gain, finishes[last] - gain)
    check(all(v[1] <= affected[last][0] for k, v in affected.items() if k != last), 'remaining dependencies')
    scenario = union(affected, start, end-gain)
    active_elsewhere = sum(max(0, min(u, b) - max(t, a)) for k, (a, b) in calls.items() if k != failed)
    without = union({k: v for k, v in calls.items() if k != failed}, start, end)
    check(abs(without['active'] - original['active']) < .001 and active_elsewhere > 0, 'review overlap')

    def serial_charge(metrics):
        x = dict(metrics)
        x['seconds'] += charge
        x['idle'] += charge
        return x

    return dict(original=original, simulation_error_s=error, incremental_checks_s=charge,
                all_calls_serial_charge=serial_charge(original),
                unmeasured_repair_scenario=dict(
                    original_review_s=u-t, replacement_review_s=new_duration,
                    original_review_exclusive_s=max(0, original['active']-without['active']),
                    approval_lag_s=lag, preparation_until_last_dispatch_s=starts[last]-approval,
                    other_topics_clear_before_approval_s=approval-guard,
                    gross_shift_s=gain, net_shift_s=gain-charge, metrics=serial_charge(scenario)))


def measure(batch):
    # All prompts and retained controls already in memory. Compare the same baseline
    # hash checks and precheck receipts with/without the added tests. Charge a full
    # fresh catalog construction, even though some reads duplicate control work.
    def paired(extended):
        begin = perf_counter_ns()
        batch.control()
        for key, text in batch.prompts.items():
            check(sha(text) == batch.c.dispatch[key]['prompt_sha256'], key)
        for k, texts in batch.c.raw.items():
            for phase, raw in texts.items():
                check(sha(raw) == batch.c.jobs[k][phase + '_sha256'], k)
        common = perf_counter_ns()
        if not extended:
            return dict(total=common-begin)
        extra = Corpus()
        catalog = perf_counter_ns()
        batch.evidence()
        evidence = perf_counter_ns()
        batch.semantic()
        done = perf_counter_ns()
        del extra
        return dict(common=common-begin, catalog=catalog-common,
                    packets=evidence-catalog, comparison=done-evidence, total=done-begin)

    paired(False)
    paired(True)
    trials = []
    for i in range(11):
        order = ['control', 'pilot'] if not i % 2 else ['pilot', 'control']
        trial = {mode: paired(mode == 'pilot') for mode in order}
        trial['difference'] = trial['pilot']['total'] - trial['control']['total']
        trials.append(trial)
    return trials


def summarize(trials):
    median_ms = lambda values: median(values) / 1_000_000
    local = {key + '_ms': median_ms([x['pilot'][key] for x in trials]) for key in trials[0]['pilot']}
    local['control_ms'] = median_ms([x['control']['total'] for x in trials])
    local['paired_ms'] = median_ms([x['difference'] for x in trials])
    local['range_ms'] = [op(x['difference'] for x in trials)/1e6 for op in (min, max)]
    graph = timeline(Corpus().events, local['paired_ms']/1000)
    return dict(trials=len(trials), local=local, timing=graph)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--calls', type=Path, help='Remeasure with the original prompt directory')
    args = parser.parse_args()
    frozen()
    if args.calls:
        trials = measure(Batch(args.calls))
        dump(HERE / 'trials-ns.json', trials)
        dump(HERE / 'timing.json', summarize(trials))
    result = summarize(read(HERE / 'trials-ns.json'))
    check(result == read(HERE / 'timing.json'), 'stored timing')
    print(result)

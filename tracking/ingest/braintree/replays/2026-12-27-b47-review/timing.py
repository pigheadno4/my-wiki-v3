"""Compress only the two observed B47 windows. Preserve overlap and the fallback."""
from collections import defaultdict


def calculate(events, routes, extra_s):
    by_op = defaultdict(list)
    spans = []
    open_calls = {}
    start = events[0]['time']
    for e in events:
        t = e['time'] - start
        by_op[e['op']].append(t)
        if e['op'] == 'dispatch':
            open_calls[e['order']] = t
        elif e['op'] == 'release':
            spans.append((open_calls.pop(e['order']), t, e['order']))
    assert not open_calls and len(spans) == 161
    at = lambda op: by_op[op][0]
    end = at('close')
    tail = at('sources_stopped')
    history = [(a, b, p) for a, b, p in spans if p.startswith('history-review/')]
    prep = min(a for a, b, p in history) - tail
    repairs = [e['time'] - start for e in events
               if e['op'] == 'repair' and e['job'] in routes]
    all_seen = max(e['time'] - start for e in events if e['op'] == 'repair'
                   and e['job'] in routes and e['attempt'] == 1)
    # Changes to the worker's December wording forbid moving approvals to attempt 1.
    # Retain every call including the failed transport and exactly one retry.
    assert len(history) == 3 and len(repairs) == 6 and all_seen + prep < max(repairs)
    advance = tail - max(repairs) + prep
    assert at('sources_end') - advance >= tail
    left, right = at('dependency_review_start'), at('dependency_review_end')
    dep = [(a, b, p) for a, b, p in spans if left <= a < right]
    assert len(dep) == 5
    longest = {}
    for a, b, p in dep:
        group = p.split('/')[1]
        longest[group] = max(longest.get(group, 0), b - a)
    assert len(longest) == 2

    def measure(calls, finish, *, complete=True):
        active = peak = reduced = 0
        last = idle = 0.
        for t, delta in sorted((t, delta) for a, b, p in calls for t, delta in ((a, 1), (b, -1))):
            assert 0 <= last <= t <= finish
            if active == 0:
                idle += t - last
            active += delta
            assert active >= 0
            if delta == 1:
                assert active <= (8 if t >= at('fallback') else 10)
                peak = max(peak, active)
                if t >= at('fallback'):
                    reduced = max(reduced, active)
            last = t
        assert active == 0
        if complete:
            assert (peak, reduced) == (10, 8)
        return idle + finish - last

    dep_idle = measure([(a-left, b-left, p) for a, b, p in dep], right-left, complete=False)
    baseline = measure(spans, end)

    def scenario(early, fraction):
        # Keep the observed gaps as preparation unless explicitly discounted.
        # Reserve the longest historical service time for each full recheck.
        hist = advance if early else 0.
        consolidate = fraction is not None
        delay = extra_s if early or consolidate else 0.
        if consolidate:
            wait = dep_idle * fraction
            saved = right - left - wait - max(longest.values())
        else:
            saved = 0.
        replay = []
        for a, b, p in spans:
            if consolidate and left <= a < right:
                continue
            shift = -hist if a >= tail else 0.
            if a >= at('merge_start'):
                shift += delay
            if a >= right:
                shift -= saved
            replay.append((a+shift, b+shift, p))
        if consolidate:
            when = left - hist + delay + wait
            replay.extend((when, when + d, g) for g, d in longest.items())
        finish = end - hist - saved + delay
        idle = measure(replay, finish)
        return dict(elapsed_s=round(finish, 3), saved_s=round(end-finish, 3),
                    elapsed_reduction_pct=round((1-finish/end)*100, 2),
                    through_install_s=round(at('install_end')-hist-saved+delay, 3),
                    source_approvals_s=round(at('sources_end')-hist, 3),
                    merge_through_install_s=round(at('install_end')-at('merge_start')-saved, 3),
                    no_call_active_s=round(idle, 3), no_call_reduction_pct=round((1-idle/baseline)*100, 2),
                    pages_per_min=round(2700/finish, 4), dispatches=len(replay),
                    dependency_calls=2 if consolidate else len(dep), peak=10, fallback=8)
    return dict(observed=scenario(False, None), history_only=scenario(True, None),
                evidence_only_retain_gaps=scenario(False, 1),
                both_retain_gaps=scenario(True, 1), both_half_gaps=scenario(True, .5),
                both_remove_gaps=scenario(True, 0),
                assumptions=dict(history_prep_s=round(prep, 3), both_findings_by_s=round(all_seen, 3),
                                 final_ordinary_reviews_by_s=round(max(repairs), 3),
                                 history_advance_s=round(advance, 3),
                                 dependency_total_s=round(right-left, 3),
                                 dependency_no_call_s=round(dep_idle, 3),
                                 per_group_s={k:round(v, 3) for k,v in longest.items()},
                                 added_local_s=round(extra_s, 6)))

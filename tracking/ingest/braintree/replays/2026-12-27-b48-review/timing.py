"""Replay the B48 lease intervals, moving only a modeled part of the gap between reviews."""
from collections import defaultdict


def calculate(events, findings, metrics, extra_seconds):
    base = events[0]['time']
    times = defaultdict(list)
    active = {}
    calls = []
    for event in events:
        when = event['time'] - base
        times[event['op']].append(when)
        if event['op'] == 'dispatch':
            active[event['order']] = when
        if event['op'] == 'release':
            calls.append((active.pop(event['order']), when))
    if active or len(calls) != sum(metrics['slots']['calls'].values()):
        raise ValueError('Unbalanced historical roles')
    first = lambda name: times[name][0]
    review_end, next_review = first('merge_end'), first('merge_correction_start')
    rebuild, = [t for t in times['prepare_start'] if review_end < t < next_review]
    if any(a < next_review and b > review_end for a, b in calls):
        raise ValueError('Overlapping role in correction gap')
    gap = rebuild - review_end
    end, installed = first('close'), first('install_end')
    limit_changed = first('fallback')
    first_reports = sorted((r['first_s'], k) for k, r in findings.items())
    # The final decision and merge_end are distinct events a millisecond apart.
    last_decision = max(t for t in times['merge_decision'] if t <= review_end)

    def overlap(share):
        # Single coordinator. Never move work before its own first report.
        # Equal shares of possible preparation time, one per distinct issue.
        task = share * gap / len(findings)
        free = 0
        moved = {}
        for arrived, key in first_reports:
            start = max(free, arrived)
            used = min(task, max(0, last_decision - start))
            free = start + used
            if used > .001:
                moved[key] = used
        return moved

    def scenario(share, charge):
        advanced = overlap(share)
        saving = sum(advanced.values()) - charge
        if saving > gap + 1e-6:
            raise ValueError('Rebuild time cannot be overlapped')
        # Move the rest of the timeline intact. This retains the validation stall,
        # original log rebase, retries, all model service times and concurrent queries.
        edges = []
        for start, stop in calls:
            advance = saving if start >= next_review else 0
            edges.extend([(start-advance, 1), (stop-advance, -1)])
        count = peak = reduced = 0
        idle = before_install_idle = last = 0.
        install = installed-saving
        total = end-saving
        for t, delta in sorted(edges+[(total, 0)]):
            if count == 0:
                idle += t-last
                before_install_idle += max(0, min(install, t)-last)
            count += delta
            if count < 0 or (delta > 0 and count > (8 if t >= limit_changed else 10)):
                raise ValueError('Admission violation')
            peak = max(peak, count)
            if t >= limit_changed:
                reduced = max(reduced, count)
            last = t
        if count or (peak, reduced) != (10, 8):
            raise ValueError('Replay did not preserve the observed limits')
        return dict(seconds=round(total, 4), saved_s=round(saving, 4),
                    through_install_s=round(install, 4), overhead_through_install_s=round(before_install_idle, 4),
                    no_role_s=round(idle, 4), merge_through_install_s=round(install-first('merge_start'), 4),
                    between_passes_s=round(next_review-review_end-saving, 4),
                    movable_share=share, overlapped_s={k:round(t, 4) for k, t in advanced.items()},
                    sources_per_minute=round(60*metrics['sources']/total, 4),
                    inputs_per_minute=round(60*metrics['raw_pages']/total, 4),
                    peak=peak, fallback_peak=reduced, calls=len(calls))

    observed = scenario(0, 0)
    for value, original in [('seconds', 'seconds'), ('through_install_s', 'through_install_s'),
                            ('no_role_s', 'no_role_active_s'), ('merge_through_install_s', 'merge_through_install_s')]:
        if abs(observed[value]-metrics[original]) > .002:
            raise ValueError('Timing mismatch '+value)
    return dict(observed=observed, first_review_window_s=round(review_end-first('merge_start'), 4),
                initial_gap_s=round(gap, 4), preserved_rebuild_s=round(next_review-rebuild, 4),
                measured_local_increment_s=extra_seconds,
                early_only=scenario(.5, 0), evidence_only=scenario(0, extra_seconds),
                combined=scenario(.5, extra_seconds),
                no_new_overlap=scenario(0, extra_seconds), all_movable_equal_shares=scenario(1, extra_seconds),
                absolute_overlap_limit_s=round(last_decision-first_reports[0][0], 4))

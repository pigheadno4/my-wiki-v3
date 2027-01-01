"""Measure transport overhead and validate the S65 recovery without replaying model calls."""
from pathlib import Path
import json
from collections import Counter

def read(p):
    return json.loads(p.read_bytes())

def measure(d):
    ev = [json.loads(row) for row in (d/'events.jsonl').read_text().splitlines()]
    meta = read(d/'recovery.json')
    split = meta['clock']
    t0 = ev[0]['clock']
    before = [v for v in ev if v['clock'] < split]
    after = [v for v in ev if v['clock'] >= split]
    assert before[-1]['op']=='release' and after[0]['op']=='dispatch'
    assert sum(v['op']=='dispatch' for v in before)==sum(v['op']=='release' for v in before)==meta['releases']
    assert len([o for o in before if o['op']=='fallback'])==9
    assert all(a['clock']<=b['clock'] for a,b in zip(ev,ev[1:]))
    t1 = ev[-1]['clock']
    active = {}
    durations = Counter()
    invalid = set()
    failed = Counter()
    reopened = []
    merged=next_merge(ev)
    first_error = next(o for o in before if o['op']=='fallback')
    paused = next(o for o in before if o['op']=='fallback' and o['transport']==2)
    prev=t0
    for o in ev:
        key=tuple(o[t] for t in ['job','phase','role','attempt','transport'])
        now=o['clock']
        durations[len(active)] += now-prev
        prev=now
        if o['op']=='dispatch':
            assert key not in active
            active[key] = now
            if now>=first_error['clock']:
                assert len(active)<=8
            if key[1]=='source' and now>=merged:
                reopened.append(now)
        elif o['op']=='fallback':
            invalid.add(key)
        elif o['op']=='release':
            dt=now-active.pop(key)
            if key in invalid:
                reason = 'pre_model' if key[:4]==('S3301','source','worker',1) else 'discarded' if now<split else 'later'
                failed[reason] += dt
    assert not active
    wait = after[0]['clock'] - before[-1]['clock']
    assert 0<wait<=durations[0]
    elapsed=t1-t0
    last_initial = max(o['clock'] for o in ev if o['op']=='release' and o['phase']=='merge' and o['attempt']==1)
    results=dict(
        methodology="Seconds. Live totals include all waits, failed submissions and retries. The zero-call recovery interval starts when the last in-flight role drained and ends with the first resumed dispatch. Excluding only this interval is a sensitivity check. Unsuccessful concurrent role times are not additive to elapsed time.",
        total=round(elapsed,3),zero_calls=round(durations[0],3),
        first_error_at=round(first_error['clock']-t0,3),second_error_at=round(paused['clock']-t0,3),
        draining_after_hold=round(before[-1]['clock']-paused['clock'],3),
        recovery_no_calls=round(wait,3),other_no_calls=round(durations[0]-wait,3),
        excluding_recovery_gap=dict(seconds=round(elapsed-wait,3),
                throughput=round(3600*len(read(d/'manifest.json')['jobs'])/(elapsed-wait),2),
                idle_percent=round(100*(durations[0]-wait)/(elapsed-wait),2)),
        unsuccessful_job_seconds={k:round(v,3) for k,v in failed.items()},
        first_review_wave=round(last_initial-merged,3),
        first_reopened_from_end_of_first_wave=round(min(reopened)-last_initial,3) if reopened else None)
    return results

def next_merge(ev):
    return next(o['clock'] for o in ev if o['op']=='dispatch' and o['phase']=='merge')

if __name__=='__main__':
    print(json.dumps(measure(Path(__file__).resolve().parent),indent=2))

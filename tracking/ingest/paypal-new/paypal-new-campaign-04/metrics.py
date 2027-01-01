"""Observed PayPal P04 elapsed and occupancy versus the original P03, using saved local events."""
from collections import Counter
from pathlib import Path
from statistics import median
import json

B = Path(__file__).resolve().parent
R = B.parents[3]
O = B.with_name('paypal-new-campaign-03')


def load(p):
    return json.loads(p.read_bytes())


def window(events, start, end):
    active = 0
    durations = Counter()
    last = events[0]['time']
    for row in events:
        t = row['time']
        secs = max(0, min(end,t) - max(start,last))
        if secs:
            durations[active] += secs
        active += (row['op']=='dispatch') - (row['op']=='release')
        assert 0 <= active <= 10
        last = t
    assert active == 0 and abs(sum(durations.values()) - (end-start)) < .01
    return dict(seconds=round(end-start,3), no_role_active_s=round(durations[0],3),
                avg_slots=round(sum(k*v for k,v in durations.items())/(end-start),3),
                slot_seconds={k:round(v,3) for k,v in sorted(durations.items())})


def report():
    events = [json.loads(l) for l in (B/'events.jsonl').read_text().splitlines()]
    ev = sorted(events,key=lambda x:x['time'])
    def rows(op):
        return [e for e in ev if e['op']==op]
    def when(op, last=False):
        return rows(op)[-1 if last else 0]['time']
    start = when('activation')
    end = when('close')
    assert end == ev[-1]['time']
    paths = [('overall','activation','close'),('classification','activation','triage_end'),
             ('source_setup','triage_end','source_start'),('sources','source_start','sources_end'),
             ('audit_and_preparation','sources_end','merge_start'),
             ('merged_page_checks_and_install','merge_start','install_end'),
             ('after_install','install_end','close'),('query','query_start','query_end'),
             ('validation','validation_start','validation_end'),('fixed_audit','audit_start','audit_end'),
             ('initial_merge','merge_start','merge_end'),('installation','install_start','install_end')]
    windows = {k:window(ev,when(a),when(b,True)) for k,a,b in paths}
    verification = load(B/'verification.json')
    old = load(O/'metrics.json')['P03']
    baseline = load(O/'verification.json')
    s,t = old['seconds'],end-start
    v,w = verification['sources'],verification['classified']
    prev = baseline['sources']
    no_role = windows['overall']['no_role_active_s']
    old_no_role = old['windows']['overall']['no_role_active_s']
    assert round(s,3) == old['windows']['overall']['seconds']
    groups = load(B/'merge-review/initial.json')
    results = rows('result')
    workers = [r for r in results if r['phase']=='source' and r['kind']=='worker']
    reviewers = [r for r in results if r['phase']=='source' and r['kind']=='reviewer']
    dispatch = {e['order']:e['time'] for e in rows('dispatch') if e['transport']==1}
    decisions = {(e['job'],e['attempt']):e['time'] for e in rows('accepted') + rows('repair')}
    def stat(seq):
        return dict(count=len(seq), median_s=round(median(seq),4),max_s=round(max(seq),4))
    to_review = [dispatch[r['order'].rsplit('/',1)[0]+'/reviewer']-r['time'] for r in workers if r['order'].rsplit('/',1)[0]+'/reviewer' in dispatch]
    to_decision = [decisions[(r['job'],int(r['order'].split('/')[-2].split('-')[1]))]-r['time']
                   for r in reviewers if (r['job'],int(r['order'].split('/')[-2].split('-')[1])) in decisions]
    jobs = load(B/'manifest.json')['jobs']
    control = old
    windows['through_install'] = window(ev,start,when('install_end'))
    if rows('merge_correction_start'):
        windows['corrections'] = window(ev,when('merge_end'),when('merge_correction_end',True))
    current = dict(seconds=round(t,3),through_install_s=round(when('install_end')-start,3),sources=v,
                   raw_only=w-v,raw_pages=w,raw_pages_per_minute=round(60*w/t,4),per_minute=round(60*v/t,4),
                   no_role_active_s=no_role,source_approvals_s=round(when('sources_end',True)-start,3),
                   current_words=sum(j['raw_words'] for j in jobs),previous_words=sum(j['previous_words'] for j in jobs),
                   initial_approval=verification['reviewed_first_pass'],questions_passed=verification['queries_passed'],
                   merge_first_findings=sum(g['verdict']!='approved' for g in groups),
                   merge_through_install_s=windows['merged_page_checks_and_install']['seconds'],
                   handoffs=dict(worker_call=stat([e['elapsed'] for e in workers]),
                                 reviewer_call=stat([e['elapsed'] for e in reviewers]),
                                 worker_result_to_review_dispatch=stat(to_review),
                                 review_result_to_decision=stat(to_decision)),
                   windows=windows, slots=verification['slots'])
    delta = dict(elapsed_pct=round(100*(t/s-1),2), source_throughput_pct=round(100*((v/t)/(prev/s)-1),2),
                 input_throughput_pct=round(100*((w/t)/(old['raw_pages']/s)-1),2),
                 no_role_active_pct=round(100*(no_role/old_no_role-1),2),
                 merge_window_pct=round(100*(current['merge_through_install_s']/control['merge_through_install_s']-1),2),
                 first_approval_pp=round(100*(current['initial_approval']/v-control['initial_approval']/prev),2))
    for record in (control,current):
        prior=record['windows']
        record['before_install_idle_s'] = (prior['through_install']['no_role_active_s'] if 'through_install' in prior
                                          else round(record['no_role_active_s']-prior['after_install']['no_role_active_s'],3))
        record['install_pages_per_minute'] = round(60*record['raw_pages']/record['through_install_s'],4)
        record['words_per_minute'] = round(60*(record['current_words']+record['previous_words'])/record['seconds'],2)
        record['idle_s_per_input'] = round(record['before_install_idle_s']/record['raw_pages'],3)
    for key in ['before_install_idle_s','install_pages_per_minute','words_per_minute','idle_s_per_input']:
        delta[key+'_pct'] = round(100*(current[key]/control[key]-1),2)
    current["reports"] = len(load(B/"merge-review/reconciliation.json")["reports"])
    current["merge_review_bytes"] = sum(a["size"] for a in load(B/"merge-review/schedule.json")["admissions"])
    current["evidence_savings_bytes"] = sum(a["unaligned"]-a["sent"] for r in rows("merge_admit")
                                            for a in load(B/r["order"]/"input.json")["pairs"])
    current["first_reports"] = sum(len(load(R/g["folder"]/"answer.json")["required_changes"]) for g in groups)
    # From the first to the last decision in each pass. Charge only the
    # elapsed intervals between consecutive barriers to reconciliation.
    passes = []
    for first,last in zip([e for e in ev if e['op'] in ('merge_start','merge_correction_start')],
                          [e for e in ev if e['op'] in ('merge_end','merge_correction_end')], strict=True):
        selected = [e for e in rows('merge_admit') if first['time'] <= e['time'] < last['time']]
        details = load(B/'merge-review'/('board-'+last['tag']+'.json'))
        span = window(ev,first['time'],last['time'])
        passes.append(dict(elapsed_s=span['seconds'], idle_s=span['no_role_active_s'],
                           slot_s=round(span['avg_slots']*span['seconds'],2),
                           admitted=len(selected), approved=last['approved'],
                           reports=len(details['proposals']),bytes=sum(e['byte_count'] for e in selected),
                           cache_hits=sum(e['cache_hits'] for e in rows('merge_ready')
                                          if first['time'] <= e['time'] < last['time']),
                           barrier_wait_s=round(first['time']-previous,3) if passes else None))
        previous=last['time']
    schedule = load(B/'merge-review/schedule.json')
    current.update(passes=passes, proposal_overlap_s=schedule['provisional_recording_during_other_reviews_s'],
                   first_approval_rate=round(100*current['initial_approval']/v,3),
                   source_retry_count=len(rows('repair')),
                   total_local_assembly_s=round(sum(e['time']-a['time']
                       for a,e in zip(rows('prepare_start'),rows('prepare_end'),strict=True)),3))
    control.update(reports=baseline['proposals'],merge_review_bytes=sum(
        a['size'] for a in load(O/'merge-review/schedule.json')['admissions']))
    for x in (current,control):
        x['input_words_per_min_to_install'] = round(60*(x['current_words']+x['previous_words'])/x['through_install_s'],3)
        x['merge_idle_s']=x['windows']['merged_page_checks_and_install']['no_role_active_s']
        x['source_s_per_guide']=round(x['windows']['sources']['seconds']/x['raw_pages'],4)
    for k in ('input_words_per_min_to_install','merge_idle_s','source_s_per_guide','merge_review_bytes','reports'):
        delta[k+'_pct']=round(100*(current[k]/control[k]-1),2)
    assert current['evidence_savings_bytes']==verification['display']['saved_bytes']

    current['local_startup_s']=round(when('triage_start')-start,3)
    current['review_reuse']=len(rows('merge_carried'))
    current['approval_groups']=len(groups)
    current['primary_topics']=len(load(B/'promotion/plan.json')['groups'])
    current['merge_gaps_s']=round(sum(p['barrier_wait_s'] or 0 for p in passes),3)
    return dict(P03=control,P04=current,change=delta,
                method='Live activation to close. No-role time includes local checks and waits. Query and validation overlap. See retrospective.md.')


if __name__ == '__main__':
    print(json.dumps(report(),indent=2))

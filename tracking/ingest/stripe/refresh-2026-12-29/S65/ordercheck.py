"""S65 evidence and scheduling checks. Run in the archived round after the live installation."""
from pathlib import Path
import hashlib,json,sys,statistics
from collections import Counter
from itertools import pairwise
here=Path(__file__).resolve().parent
def rd(path):
    return json.loads(path.read_bytes())
def digest(raw):
    return hashlib.sha256(raw).hexdigest()
def pin(obj):
    return digest((json.dumps(obj,indent=2,ensure_ascii=False)+'\n').encode())
def fingerprint(a):
    return digest(json.dumps(a,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode())
def check(v,why):
    if not v:
        raise ValueError(why)
def verify(d):
    m=rd(d/'manifest.json')
    jobs={j['id']:j for j in m['jobs']}
    routes=rd(d/'routing-decisions.json')
    owners=rd(d/'page-orders.json')
    events=[json.loads(v)for v in (d/'events.jsonl').read_text().splitlines()]
    decisions={k:rd(d/'reviews'/(k+'.json'))for k in jobs}
    orders=[v for v in decisions.values() if 'source/approved.json' in v]
    clock=[json.loads(s)for s in (d/'dependency-clock.jsonl').read_text().splitlines()]
    first=rd(d/'first-dependencies.json')
    current=rd(d/'current-plan.json')
    merged=min(v['clock']for v in events if v['phase']=='merge')
    frozen=[a for a in clock if a['complete']]
    check(frozen and frozen[0]['end']<merged and frozen[0]['version']==first['version'],'late preparation')
    times=[a['end']-a['start']for a in clock if a['end']<=merged]
    check(all(t>=0 for t in times),'clock')
    active={};busy=[];handoff={};released={}
    for v in events:
        k=v['job'],v['phase'],v['role'],v['attempt'],v['transport']
        if v['op']=='dispatch':
            active[k]=v['clock']
        if v['op']=='release':
            a=active.pop(k)
            b=v['clock']
            busy.append((a,b))
            if v['phase']=='source' and v['role']=='reviewer':
                released[v['job'],v['attempt']]=b
    check(not active,'running')
    def occupied(a,b):
        segments=sorted((max(x,a),min(y,b))for x,y in busy if x<b and y>a)
        left=a;total=0
        for x,y in segments:
            total+=max(0,y-max(left,x))
            left=max(left,y)
        return total
    facts={k for k in jobs if routes[k]['disposition']=='source_required'}
    check(len(orders)==len(facts) and set(current['data']['order'])==facts,'sources')
    check(frozen[0]['approved']==len(facts)and frozen[0]['audited']>=3,'approvals')
    identities=Counter()
    times_id=[]
    mismatches=set()
    blocked_wait=[]
    dispatch_times={(e['job'],e['attempt']):e['clock'] for e in events if e['op']=='dispatch' and
                    e['phase']=='source' and e['role']=='worker' and e['transport']==1}
    recovery=rd(d/'recovery.json')
    resumed={(v['job'],v['role']):v for v in events if v['op']=='dispatch' and
             v['phase']=='source' and v['attempt']==1 and v['transport']>1}
    resumed_checks=[]
    for owner,info in owners.items():
        group=[k for k in jobs if k in facts and jobs[k]['source_target']==owner]
        check(info['order']==group,owner)
        for a,b in pairwise(group):
            for stage in ('source/before-merge-approval.json','source/approved.json'):
                if stage not in decisions[b]:
                    continue
                approved=decisions[b][stage]
                before=[v for t,v in decisions[a].items()if t.startswith('source/') and
                        (t=='source/approved.json' or t.startswith('source/before-merge')) and
                        digest(v['receipt']['source_page'].encode())==approved['baseline']]
                check(len(before)==1,b+' predecessor')
                parent=before[0]
                prefix='source/'+str(approved['attempt'])+'/'
                check(decisions[b][prefix+'identity-worker.json']['predecessor']==pin(parent),b+' prior hash')
                end=released[a,parent['attempt']]
                first_start=min(v for (key,n),v in dispatch_times.items() if key==b and
                    decisions[b][f'source/{n}/input.json']['source_baseline']==approved['baseline'])
                check(first_start>=end,b+' overlap')
                blocked_wait.append(dict(prerequisite=a,successor=b,release_to_next=round(first_start-end,6)))
        for k in group:
            j=jobs[k]
            if j['canonical_url']!=info['url']:
                mismatches.add(k)
            for key,item in decisions[k].items():
                if not key.startswith('source/') or not key.endswith('/input.json'):
                    continue
                prefix=key.removesuffix('input.json')
                for role in ('worker','review','final'):
                    if role!='worker' and prefix+'reviewer/answer.json' not in decisions[k]:
                        continue
                    witness=decisions[k][prefix+'identity-'+role+'.json']
                    check(witness['chapter']==item['canonical_url']==j['canonical_url']
                          and witness['url']==info['url'] and witness['version']==info['version']
                          and witness['order']==pin(item) and witness['prior']==item['source_baseline'],key)
                    if role=='worker':
                        first_dispatch=dispatch_times[k,item['attempt']]
                        if witness['time']>first_dispatch:
                            # Re-admission regenerated the identity record. Require a successful
                            # preflight before the original worker AND before the identical retry.
                            key0=(k,'worker') if (k,'worker') in resumed else (k,'reviewer')
                            dispatch=resumed[key0]
                            check(item['attempt']==1 and witness['time']<=dispatch['clock'] and
                                  recovery['clock']<=witness['time'] and
                                  (k=='S3301' or k+'/source/1/'+key0[1] in recovery['discarded']),k+' unrecorded restart')
                            starts=[o for o in decisions[k][prefix+'paired.json'] if o['when']=='before worker']
                            check(starts[0]['time']<=first_dispatch and starts[0]['shared']==starts[-1]['shared']
                                  and witness['time']<=starts[-1]['time']<=dispatch['clock'] and
                                  starts[0]['worker']==next(ev['prompt'] for ev in events if ev['clock']==first_dispatch)
                                  and starts[-1]['worker']==decisions[k][prefix+'worker/call.json']['prompt'],
                                  k+' missing earlier preflight')
                            resumed_checks.append(k)
                    else:
                        receipt=decisions[k][prefix+'receipt.json']
                        check(witness['candidate']==digest(receipt['source_page'].encode()),k+' candidate')
                    times_id.append(witness['seconds'])
                    identities[role]+=1
            check(not any(key.endswith('/identity-hold.json') for key in decisions[k]),k+' identity hold')
    check(mismatches==set(rd(d/'identity-plan.json')['different_urls']),'distinct urls')
    reports=[];links=0
    for k,r in decisions.items():
        for key,v in r.items():
            if key.endswith('/reopen-order.json'):
                previous=r[key.removesuffix('reopen-order.json')+'reviewer/answer.json']
                check(v['report']==pin(previous) and previous['required_changes']==v['requests']
                      and v['invalidate']==v['recheck'][::-1], k+' dependency report')
                reports.append(dict(job=k,record=key,roots=v['roots'],recheck=v['recheck']))
    check(len(reports)==sum(1 for r in decisions.values() for key,v in r.items()
          if key.startswith('merge/') and key.endswith('/reviewer/answer.json') and v['verdict']=='changes_requested'),
          'incomplete review orders')
    for k,ls in current['data']['evidence'].items():
        for v in ls:
            cited=Path(v['path'])
            reference=decisions[v['job']]['source/approved.json']
            check(v['approval']==pin(reference) and v['sha256']==digest(cited.read_bytes())
                  and all(cited.read_text().splitlines()[int(i)-1]==s for i,s in v['lines'].items()),k+' evidence drift')
            links+=1
    sessions=[v for v in events if v['op']=='result']
    check(len(sessions)==len({v['session']for v in sessions}),'sessions')
    return dict(revalidated_after_hold=sorted(resumed_checks),active_sources=len(facts),distinct_page_urls=sorted(mismatches),identities=identities,
        summed_identity_checks_seconds=round(sum(times_id),4),previous_owner_intervals=blocked_wait,
        initial_dependency_preparations=len(times),summed_preparation_seconds=round(sum(times),4),
        preparation_while_active=round(sum(occupied(a['start'],a['end'])for a in clock if a['end']<=merged),4),
        initial_dependencies_before_merge=round(merged-frozen[0]['end'],4),approved_companions=links,
        ordered_merge_returns=reports,distinct_sessions=len(sessions))
if __name__=='__main__':
    print(json.dumps(verify(here),indent=2))

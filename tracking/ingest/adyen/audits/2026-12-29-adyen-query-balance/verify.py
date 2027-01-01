"""Reproduce the offline checks on the frozen queries, assignments, answers and grades."""
import argparse
import csv
import datetime as dt
import json
import re
import statistics
from pathlib import Path
from tempfile import TemporaryDirectory

from prepare import HERE as BASE, BASE as PREV, MAIN, prepare, read, require, sha, save as dump

REG = Path('tracking/collections/adyen/refresh-2026-12-27/accepted-files.jsonl')


def csv_rows(path):
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream))


def table(path, rows):
    with path.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys(), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def verify_inputs():
    for ledger in ('control.json', 'inputs.json', 'frozen.json'):
        for p, digest in read(BASE/ledger).items():
            require(sha(p) == digest, ('input drift', p))
    with TemporaryDirectory() as scratch:
        temp = Path(scratch)
        plan = prepare(temp)
        require(sha(temp/'schedule.json') == sha(BASE/'schedule.json'), 'plan')
        for group in plan['groups']:
            f = Path('packets')/f'set-{group}.json'
            require(sha(temp/f) == sha(BASE/f), group)
    rows = csv_rows(PREV/'coverage.csv')
    require(len(rows)==len({r['id'] for r in rows})==631, 'frozen selection')
    for row in rows:
        for filename, digest in [('source','sha256'),('raw','current_sha256'),('prior','prior_sha256')]:
            if row[filename]:
                require(sha(row[filename]) == row[digest], row[filename])


def stamp(s):
    return dt.datetime.fromisoformat(s.replace('Z','+00:00'))


def verify(out, prefix=''):
    require(sha(BASE/'extra-questions.json') == 'bff0d269013c5a157fdd2eaa5a0a8191b7ac41a46893eeb5cae737ed2fb017dc','extra prompts')
    schedule = read(BASE / "schedule.json")["groups"]
    questions = {q['id']:q for q in read(BASE/(prefix+'questions.json'))}
    selected = {int(j['id']) for j in csv_rows(PREV/'coverage.csv')}
    captures = {}
    for line in REG.read_text().splitlines():
        r = json.loads(line)
        for tag,field in [('raw','raw'),('previous','previous_raw')]:
            p = r.get(field)
            if p:
                require(p not in captures,p)
                captures[p] = (r['id'],r[tag+'_sha256'],r['url'])
    # Unchanged operations may still be authoritative, using their exact earlier dates.
    for line in REG.with_name('results.jsonl').read_text().splitlines():
        r = json.loads(line)
        if r.get('state') == 'unchanged' and r['raw'] == r['previous_raw'] and r['raw_sha256'] == r['previous_sha256']:
            captures.setdefault(r['raw'], (r['id'],r['raw_sha256'],r['url']))
    wiki = {p.stem for p in Path('wiki/sources').rglob('*.md')}
    ledger, timings, cited, actual = [], [], set(), {}
    response = {}
    dates, finished = [], []
    for batch in (('J',) if prefix else MAIN):
        path = BASE/'answers'/f'answers-{batch}.json'
        group = read(path)
        start,end = stamp(group['started']),stamp(group['ended'])
        require(start.tzinfo is not None and end.tzinfo is not None and
                start.utcoffset()==end.utcoffset()==dt.timedelta(0), (batch,'UTC'))
        require([a['id'] for a in group['answers']] == schedule[batch], (batch, 'assignment'))
        require(sha(path)==read(BASE/'first-responses.json')[path.name], (batch,'first answer bytes'))
        dates.append(start)
        finished.append(end)
        require(group['batch']==batch and start<end and len(group['answers'])==6,batch)
        timings.append(dict(batch=batch,started=group['started'],ended=group['ended'],
            seconds=(end-start).total_seconds(),sha256=sha(path)))
        for answer in group['answers']:
            key = answer['id']
            response[key] = answer
            require(key in questions and key not in actual and answer['answer'].strip(),key)
            require(set(answer['sources'])<=wiki, (key,set(answer['sources'])-wiki))
            citations = {int(v) for v in re.findall(r'\[(\d+)\]',answer['answer'])}
            require(citations and citations<=set(range(1,1+len(answer['evidence']))),(key,'markers'))
            targets = set(questions[key]['targets'])
            current, prior = set(),set()
            for n,item in enumerate(answer['evidence'],1):
                p = item['path']
                rid,digest,url = captures[p]
                text = Path(p).read_text().splitlines()
                require(sha(p)==digest and text[:2] == ['<!-- Source URL: '+url+' -->',
                    '<!-- Fetched: '+Path(p).stem+' -->'],p)
                ranges = item['lines'].replace('–','-').replace(' ','').split(',')
                for pair in ranges:
                    nums = list(map(int,pair.split('-')))
                    require(1<=len(nums)<=2 and 1<=nums[0]<=nums[-1]<=len(text),(p,pair))
                if n in citations:
                    (current if Path(p).stem=='2026-12-27' else prior).add(rid)
                    cited.add(p)
                ledger.append(dict(id=key,ref=n,in_answer=n in citations,review_id=rid,
                    selected=rid in selected,path=p,lines=item['lines'],sha256=digest,url=url))
            if questions[key]['kind']=='change' or key in ('A3','H2','G1'):
                require(targets<=prior and targets<=current,(key,'date pair'))
            actual[key] = dict(id=key,current=sorted(current),prior=sorted(prior),
                               alternatives=sorted(targets-current))
    require(actual.keys()==questions.keys(),'coverage')
    outside = sorted(set(captures[p][0] for p in cited)-selected)
    report = dict(batches=timings,start_spread_s=(max(dates)-min(dates)).total_seconds(),
        wall_seconds=(max(finished)-min(dates)).total_seconds(),
        median_batch_s=statistics.median(t['seconds'] for t in timings),
        total_reader_s=sum(t['seconds'] for t in timings),citations=len(ledger),
        cited_in_answer=sum(r['in_answer'] for r in ledger),unique_files=len(cited),
        unique_documents=len({captures[p][0] for p in cited}),linked_outside_sample=outside,
        expected_documents=sum(len(q['targets']) for q in questions.values()),
        expected_matched=sum(len(questions[k]['targets'])-len(v['alternatives']) for k,v in actual.items()),
        alternative_routes=[v for v in actual.values() if v['alternatives']])
    grades = csv_rows(BASE/(prefix+'grades.csv')) if (BASE/(prefix+'grades.csv')).exists() else []
    require(bool(grades),'Missing grades')
    if grades:
        require(len(grades)==len(questions) and {g['id'] for g in grades}==questions.keys(), 'grades')
        axes = ['accurate','complete','grounded']
        for g in grades:
            require(all(g[a] in ('0','1') for a in axes) and g['reason'], g)
        report['passes'] = {a:sum(int(g[a]) for g in grades) for a in axes}
        report['strict_failures'] = [g['id'] for g in grades if not all(int(g[a]) for a in axes)]
        report['strict']=len(grades)-len(report['strict_failures'])
        table(out/(prefix+'answer-review.csv'),[dict(id=g['id'],question=questions[g['id']]['question'],
            result='review' if g['id'] in report['strict_failures'] else 'pass',assessment=g['reason'],
            first_answer=response[g['id']]['answer'],reader_notes=response[g['id']]['gaps'],
            citations=' | '.join(f"[{i}] {e['path']} L{e['lines']}"
                for i,e in enumerate(response[g['id']]['evidence'],1))) for g in grades])
    table(out/(prefix+'citations.csv'),ledger)
    dump(out/(prefix+'benchmark.json'),report)
    return report



def interval(main, extra):
    batches = main['batches'] + extra['batches']
    events = sorted((stamp(b[key]), delta) for b in batches for key, delta in [('started', 1), ('ended', -1)])
    concurrent = peak = 0
    for _, delta in events:
        concurrent += delta
        peak = max(peak, concurrent)
    return dict(elapsed_s=(events[-1][0]-events[0][0]).total_seconds(), peak_readers=peak,
                total_reader_s=sum(b['seconds'] for b in batches))


def compare(out):
    verify_inputs()
    now = [verify(out, prefix) for prefix in ('', 'extra-')]
    control = [read(PREV/(prefix+'benchmark.json')) for prefix in ('', 'extra-')]
    packet = read(BASE/'schedule.json')
    by_id = {k: g for g, keys in packet['groups'].items() for k in keys}
    paired = []
    for prefix in ('', 'extra-'):
        old = {r['id']:r for r in csv_rows(PREV/(prefix+'grades.csv'))}
        current = csv_rows(BASE/(prefix+'grades.csv'))
        for r in current:
            k = r['id']
            previous = old[k]
            fields = ('accurate','complete','grounded')
            before = all(int(previous[a]) for a in fields)
            after = all(int(r[a]) for a in fields)
            paired.append(dict(id=k,reader=by_id[k],previous=int(before),current=int(after),
                               difference=int(after)-int(before),reason=r['reason']))
    table(out/'paired.csv', paired)
    before, after = control[0], now[0]
    actual = {b['batch']: b['seconds'] for b in after['batches']}
    table(out/'group-times.csv', [
        dict(group=k, ids=' '.join(packet['groups'][k]), estimate_s=packet['estimated_totals'][k],
             observed_s=sec, difference_s=round(sec-packet['estimated_totals'][k], 3))
        for k, sec in actual.items()])
    for report in (before,after):
        report['slowest_batch_s'] = max(b['seconds'] for b in report['batches'])
        report['fastest_batch_s'] = min(b['seconds'] for b in report['batches'])
        report['range_s'] = report['slowest_batch_s'] - report['fastest_batch_s']
    comparison = dict(control=PREV.name, main={}, extras={}, combined={},
                      improvements=[p['id'] for p in paired if p['difference']==1],
                      regressions=[p['id'] for p in paired if p['difference']==-1])
    for label, a, b in [('main', before,after), ('extras',control[1],now[1])]:
        for field in ['strict','passes','strict_failures','wall_seconds','total_reader_s','median_batch_s',
                      'start_spread_s','slowest_batch_s','fastest_batch_s','range_s','citations','cited_in_answer',
                      'expected_matched','unique_files','unique_documents']:
            if field in a:
                comparison[label][field] = [a[field],b[field]]
    comparison['combined'] = dict(previous=interval(*control),current=interval(*now))
    require(comparison['combined']['current']['peak_readers'] <= 8, 'reader cap')
    comparison['d6'] = next(p for p in paired if p['id']=='D6')
    dump(out/'comparison.json',comparison)
    print(json.dumps(comparison,indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    output = parser.parse_args().output
    output.mkdir(parents=True, exist_ok=True)
    compare(output)

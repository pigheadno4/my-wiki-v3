"""Verify offline benchmark identity, source spans and the recorded grades."""
import argparse
import datetime as dt
from audit import BASE, REG, Path, csv_rows, dump, json, load, read, re, require, sha, table, statistics


def stamp(s):
    return dt.datetime.fromisoformat(s.replace('Z','+00:00'))


def verify(out, prefix=''):
    require(sha(BASE/'extra-questions.json') == 'bff0d269013c5a157fdd2eaa5a0a8191b7ac41a46893eeb5cae737ed2fb017dc','extra prompts')
    jobs, _, _, _ = load()
    questions = {q['id']:q for q in read(BASE/(prefix+'questions.json'))}
    selected = {j['review_id'] for j in jobs.values()}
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
    for batch in ('J' if prefix else 'ABCDEFGH'):
        path = BASE/'answers'/f'answers-{batch}.json'
        group = read(path)
        start,end = stamp(group['started']),stamp(group['ended'])
        dates.append(start)
        finished.append(end)
        require(group['batch']==batch and start<end and len(group['answers'])==6,batch)
        timings.append(dict(batch=batch,started=group['started'],ended=group['ended'],
            seconds=(end-start).total_seconds(),sha256=sha(path)))
        for answer in group['answers']:
            key = answer['id']
            response[key] = answer
            require(key.startswith(batch) and key not in actual and answer['answer'].strip(),key)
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
    print({k:v for k,v in report.items() if k!='batches'})


if __name__=='__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('output',type=Path)
    opts=cli.parse_args()
    opts.output.mkdir(parents=True,exist_ok=True)
    verify(opts.output)
    verify(opts.output,'extra-')

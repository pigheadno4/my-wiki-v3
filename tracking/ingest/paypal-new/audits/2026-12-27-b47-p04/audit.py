"""Reproduce the structural checks and retrieval diagnostics from the repository root.

No changes outside this audit directory. Fresh model answers and independent
grades are separate evidence, never used to rank candidates or validate routes.
"""
from collections import Counter, defaultdict
from pathlib import Path
import csv, hashlib, json, math, re, statistics, sys, time, subprocess
from functools import lru_cache

OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[4]
assert Path.cwd()==ROOT
sys.path.insert(0,str(ROOT/'scripts'))
from validate_wiki import parse_frontmatter, split_frontmatter, WIKILINK_RE

CONTROL="52cf41ad276034e6ad50d9bcd5b7eab44903143a"
COVER=Path("tracking/ingest/paypal-new/paypal-new-campaign-04/shortlist-coverage.json")
TAGS=("B47","B48","P01","P02","P03","P04")
def read(p):
    return json.loads(Path(p).read_bytes())
@lru_cache(None)
def text(p):
    return Path(p).read_bytes().decode()
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def dump(out,value):
    (OUT/out).write_text(json.dumps(value,indent=2,ensure_ascii=False)+"\n")
def table(out,rows):
    with (OUT/out).open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
def fm(doc):
    return parse_frontmatter(split_frontmatter(doc)[0] or '')
def owner(url):
    return url.removesuffix('.md').rstrip('/')
def raw_url(raw):
    return owner(text(raw).splitlines()[0].removeprefix("<!-- Source URL: ").removesuffix(" -->"))
def cite_lines(doc,link):
    return [i for i,l in enumerate(doc.splitlines(),1) if '[['+link+']]' in l or '[['+link+'|' in l]
def link_for(item):
    return item["raw_path"][:-3] if item["direct"] else Path(item["source_target"]).stem

def manifest():
    check=read(COVER)
    alljobs=[]
    pages={}
    for tag,row in zip(TAGS,check["rounds"],strict=True):
        m=Path(row["manifest"])
        data=read(m)
        assert sha(m)==row['sha256'] and check['plan_sha256']==data['shortlist_sha256']
        assert len(data['jobs'])==row['positions']
        path=m.parent
        record=read(path/'jobs.json')
        assert all(not record[k] for k in ("waiting","in_flight","ready","held"))
        pages.update(read(path/"promotion/plan.json")['paths'])
        direct={}
        if tag!='B47':
            routes=read(path/'routes.json')
            decisions=read(path/'classification.json')
            assert sha(path/'classification.json')==routes['decisions_sha256']
            direct={x['job_id']:x for x in routes['raw_references']}
            assert set(record['approved'])==set(routes['factual'])
            assert set(decisions)==set(record['approved'])|set(direct)
        for item in data['jobs']:
            receipt=record['approved'].get(item['job_id'])
            k=item['job_id']
            assert bool(receipt)==(k not in direct)
            if tag!='B47':
                dec=decisions[k]
                assert dec['route_ok'] and dec['disposition']==('raw_reference' if k in direct else 'source_required')
                if k in direct:
                    assert all(direct[k][key]==item[key] for key in ('raw_path','raw_sha256','canonical_url'))
                    num=dec.get('verified_line',dec['line'])
                    assert num>0 and dec['text'] in text(item['raw_path']).splitlines()[num-1]
            alljobs.append(dict(item,tag=tag,id=f'{tag}-{item["position"]:02d}',
                           provider='braintree' if tag.startswith("B") else 'paypal',
                           direct=not receipt,receipt=receipt))
    assert len(alljobs)==check["unique"]==377
    for field in ('id','raw_path','canonical_url','source_target'):
        assert len({j[field] for j in alljobs})==377
    plan=OUT/'shortlist.csv'
    original=plan.read_text().replace('\n','\r\n').encode('utf-8-sig')
    assert hashlib.sha256(original).hexdigest()==check['plan_sha256']
    for entry,j in zip(csv.DictReader(plan.open()),alljobs,strict=True):
        assert TAGS[int(entry['proposed_round'])-1]==j['tag'] and int(entry['position'])==j['position']
        assert entry['canonical_url']==j['canonical_url'] and entry['sha256']==j['raw_sha256']
        for field,k in (('raw_file','raw_path'),('comparison_file','previous_path')):
            assert entry[field].removeprefix('.worktrees/paypal-new-collection/')==(j.get(k) or '')
        if j.get('previous_path'):
            assert (entry['comparison_kind']=='related July path')==(raw_url(j['previous_path'])!=j['canonical_url'])
    return alljobs,pages


def inventory(jobs,pages):
    names=defaultdict(list)
    claims=defaultdict(list)
    canonical=defaultdict(list)
    missing=[]
    inbound=Counter()
    wiki=list(Path('wiki').rglob('*.md'))
    for p in wiki:
        n=str(p)
        doc=text(n)
        names[p.stem].append(n)
        inbound.update(Path(x).name for x in set(WIKILINK_RE.findall(doc)) if Path(x).name!=p.stem)
        if n.startswith('wiki/sources/'):
            meta=fm(doc)
            if meta.get('type')=='source':
                if not meta.get('raw_files'): missing.append(n)
                for f in meta.get("raw_files",[]): claims["raw/"+f].append(n)
                if meta.get("canonical_url"):canonical[owner(meta['canonical_url'])].append(n)
    loose=sorted(str(p) for p in Path('raw').glob('*.md') if str(p) not in claims)
    loose += sorted(str(p)+'/' for p in Path('raw').glob('github-*') if p.is_dir() and not p.with_suffix('.md').exists())
    (OUT/'other-unassigned.txt').write_text(''.join(f'{i}. {n}\n' for i,n in enumerate(loose,1)))
    root=text("wiki/index.md")
    integrity={}
    for p in pages:
        if sha(p)!=pages[p]['after']:
            integrity[p]=dict(current=sha(p),campaign=pages[p]['after'])
    baseline=subprocess.check_output(['git','ls-tree','-r','-z',CONTROL,'--','wiki']).split(b'\0')
    head={s.split(b'\t')[1].decode():s.split(b'\t')[0].split()[2].decode() for s in baseline if s}
    drift=[]
    for p in pages:
        b=Path(p).read_bytes()
        if hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()!=head[p]:
            drift.append(p)
    info=dict(wiki_pages=len(wiki),inbound_missing=[n for n in pages if inbound[Path(n).stem]==0],
              top_level_unassigned=len(loose),sources_missing_raw_files=missing,
              promotion_differences=integrity,commit_differences=drift)
    catalogs={p:text(f'wiki/{p}-index.md') for p in ('braintree','paypal')}
    companies={p:text(f'wiki/companies/{p}.md') for p in catalogs}
    results=[]
    owners=[]
    for j in jobs:
        sid,p,n,f=j['id'],j['provider'],j['source_target'],j['raw_path']
        url,prev=j['canonical_url'],j.get('previous_path')
        problems=[]
        def check(ok,why):
            if not ok: problems.append(why)
        check(sha(f)==j['raw_sha256'] and raw_url(f)==url and '2026-12-26' in text(f).splitlines()[1],'raw')
        check(len(text(f).splitlines())==j['raw_lines'],'length')
        check(not prev or sha(prev)==j["previous_sha256"],'comparison')
        check('[['+p+'-index]]' in root,'root')
        slug=link_for(j)
        hits=cite_lines(catalogs[p],slug)
        check(len(hits)==1,'index')
        row=catalogs[p].splitlines()[hits[0]-1] if hits else ''
        q=0
        links=[]
        secondary=[]
        if j['direct']:
            check(not Path(n).exists() and not claims[f],'direct')
        else:
            doc=text(n)
            meta=fm(doc)
            check(names[slug]==[n] and meta.get('type')=='source','unique slug')
            check(owner(meta.get('canonical_url',''))==url,'canonical')
            check(n in claims[f] and claims[f].count(n)==1,'owner')
            secondary=[s for s in claims[f] if s!=n]
            check(sorted(secondary)==sorted(j.get('secondary',[])),'secondary')
            comp=j.get('comparison_owner')
            if comp:
                check(prev and claims[prev]==[comp] and cite_lines(doc,Path(comp).stem) and raw_url(prev)!=url,'comparison owner')
            versions=[v[4:] for v in (f,None if comp else prev) if v]
            check(meta['raw_files'][:len(versions)]==versions,'versions')
            check(all('[['+v[:-3]+'|' in doc.split('## Raw Sources')[-1] or '[['+v[:-3]+']]' in doc.split('## Raw Sources')[-1] for v in (f,prev) if v),'raw crosslink')
            check(companies[p].splitlines().count(row)==1,'company caption')
            for concept in j["concepts"]:
                c=text(concept)
                entries=[l for l in c.splitlines() if l.startswith('- [['+slug+']]')]
                check(len(entries)==1,'concept entry '+concept)
                check(entries==[row],'caption '+concept)
                check(bool(cite_lines(doc,Path(concept).stem)),'backlink '+concept)
                links.append(concept)
            rec=j["receipt"]
            receipt=read(rec["receipt"])
            dr=Path(rec["receipt"]).parent
            check(rec["receipt_sha256"]==sha(rec["receipt"]) and receipt["raw_sha256"]==sha(f),'receipt')
            check(read(dr/'review.json')['verdict']=='approved' and
                  sha(dr/'review.json')==rec["review_sha256"],'independent approval')
            worker=dr if (dr/'worker/call.json').is_file() else next(d for d in dr.parents if (d/'manifest.json').is_file())/'attempts'/rec['job_id']/('attempt-'+str(rec['attempt']))
            check(read(worker/'worker/call.json')['session_sha256']!=read(dr/'reviewer/call.json')['session_sha256'],'review independence')
            lines=text(f).splitlines()
            for entry in receipt['quotes']:
                num=int(entry['location'].split()[1])
                valid=0<num<=len(lines) and entry['text'] in lines[num-1]
                check(valid,'quote '+str(num))
                q+=int(valid)
            check(3<=q<=5,'quote count')
            check(n not in drift,'source drift')
        if prev and not j["direct"]:
            extra=[path for path in claims[prev] if path!=n]
            if extra:owners.append(dict(id=sid,prior=prev,other=extra))
        results.append(dict(id=sid,provider=p,route='direct' if j['direct']else 'source',
                            title=j['title'],canonical_url=url,current=f,sha256=sha(f),
                            previous=prev or '',previous_sha256=sha(prev) if prev else '',
                            comparison=('same URL' if raw_url(prev)==url else 'different URL') if prev else '',
                            source='' if j['direct'] else n,catalog_line=hits[0] if hits else '',
                            quotes=q,concepts='|'.join(links),other_owners='|'.join(secondary),
                            issues=' | '.join(problems)))
    info['prior_shared']=owners
    info['unexpected_canonical_owners']={j['id']:sorted(canonical[j['canonical_url']]) for j in jobs
        if canonical[j['canonical_url']]!=([] if j['direct'] else [j['source_target']])}
    info['unique_captures']=len({s for j in jobs for s in (j['raw_path'],j.get('previous_path')) if s})
    info['unexpected_catalog_paths']=[p for p in pages if p.endswith('-index.md') and
                                      ('[['+Path(p).stem+']]') not in root]
    info['source_counts']={p:fm(body)['source_count'] for p,body in companies.items()}
    info['concepts']={c:dict(in_root=bool(cite_lines(root,Path(c).stem)),
                              in_provider=[p for p in catalogs if cite_lines(catalogs[p],Path(c).stem)],
                              sources=sum(c in j["concepts"] and not j["direct"] for j in jobs))
                      for c in pages if c.startswith('wiki/concepts/')}
    table('coverage.csv',results)
    info['checks']=dict(pages=len(results),direct=sum(j['direct'] for j in jobs),quote_lines=sum(r['quotes']for r in results),
                       concept_routes=sum(len(j["concepts"]) for j in jobs if not j["direct"]),
                       issues=sum(bool(r['issues'])for r in results))
    dump('inventory.json',info)
    return results,info,names,catalogs



def words(label):
    import unicodedata
    s=unicodedata.normalize("NFKD",label.casefold()).encode('ascii','ignore').decode()
    s=re.sub(r'\bnode[. -]js\b','node',s)
    s=re.sub(r'\b3[\s-]?d[\s-]?secure\b','3ds',s)
    s=re.sub(r'\bjs\b','javascript',s)
    return [w for w in re.findall('[a-z0-9]+',s)
            if w not in 'a about an and are at by for from in into of on or the to using with your source portal developer'.split()]

def summary(a):
    return dict(median=round(statistics.median(a),4),p95=round(sorted(a)[math.ceil(.95*len(a))-1],4))

def retrieval(jobs,names,catalogs,enriched=False):
    # Index the actual provider catalog, without using manifest identifiers.
    started=time.perf_counter()
    urls=defaultdict(list)
    index={}
    stats={}
    for p,catalog in catalogs.items():
        docs={}
        company=set(re.findall(r'\[\[(source-[^|\]]+)',text('wiki/companies/'+p+'.md')))
        for s in catalog.splitlines():
            m=re.match(r'^- \[\[((?:source-|raw/)[^|\]]+)',s)
            if not m:continue
            slug=m[1]
            assert slug not in docs
            if slug.startswith('raw/'):
                raw=slug+'.md'
                url=raw_url(raw)
                captures=[raw]
            else:
                assert len(names[slug])==1
                md=fm(text(names[slug][0]))
                captures=['raw/'+f for f in md.get('raw_files',[])]
                url=owner(md.get('canonical_url',''))
            if url:urls[p,url].append((slug,captures))
            if enriched and captures and Path(captures[0]).is_file():
                # Independent heading, never the question or proposed source title.
                title=re.search(r'^#\s+([^\n]+)',text(captures[0]),re.M)
                if title: s+=' '+title[1]
            docs[slug]=Counter(words(s))
        size=len(docs)
        avg=sum(sum(doc.values()) for doc in docs.values())/size
        freq=Counter(k for d in docs.values() for k in d)
        inverted=defaultdict(list)
        for slug,d in docs.items():
            k=1.2*(.25+.75*sum(d.values())/avg)
            for term,tf in d.items():
                idf=math.log(1+(size-freq[term]+.5)/(freq[term]+.5))
                inverted[term].append((slug,idf*tf*2.2/(tf+k)))
        index[p]=inverted
        src=set(s for s in docs if s.startswith('source-'))
        stats[p]=dict(candidates=size,catalog_sources=len(src),company_sources=len(company),
                      index_only=sorted(src-company),company_only=sorted(company-src),
                      with_canonical=sum(len(v) for (prov,u),v in urls.items() if p==prov))
    build=time.perf_counter()-started
    rows=[]
    for j in jobs:
        p=j['provider']
        slug=link_for(j)
        title=re.sub('^(Braintree |PayPal developer portal · )','',j['title'])
        t=time.perf_counter_ns()
        matches=urls[p,owner(j['canonical_url'])]
        found=[(s,c) for s,captures in matches for c in captures if c.endswith('-2026-12-26.md')
               and raw_url(c)==owner(j['canonical_url'])]
        elapsed=time.perf_counter_ns()-t
        exact=(len(matches)==1 and found==[(slug,j['raw_path'])] and sha(found[0][1])==j['raw_sha256'])
        t=time.perf_counter_ns()
        scores=defaultdict(float)
        terms=list(dict.fromkeys(words(title)))
        for w in terms:
            for s,v in index[p].get(w,[]):scores[s]+=v
        ordered=sorted(scores,key=lambda k:(-scores[k],k))
        delay=time.perf_counter_ns()-t
        rank=1+ordered.index(slug) if slug in ordered else 0
        rows.append(dict(id=j['id'],provider=p,title_query=title,tokens=' '.join(terms),expected=slug,
                         exact=int(exact),url_hits=len(matches),url_us=round(elapsed/1000,3),
                         rank=rank,keyword_us=round(delay/1000,3),top5='|'.join(ordered[:5])))
    base='headings' if enriched else 'retrieval'
    table(base+'.csv',rows)
    def results(a):
        return dict(n=len(a),exact=sum(x['exact'] for x in a),
                    **{f'top{k}':sum(0<x['rank']<=k for x in a)for k in (1,3,5)},
                    mrr=round(statistics.mean(1/x['rank'] if x['rank'] else 0 for x in a),4),
                    url_us=summary([x['url_us']for x in a]),keyword_us=summary([x['keyword_us']for x in a]))
    d=dict(index_s=round(build,4),catalog=stats,overall=results(rows),
           by_round={tag:results([x for x in rows if x['id'].startswith(tag)]) for tag in TAGS},
           direct=results([x for x in rows if x['expected'].startswith('raw/')]),
           duplicate_queries=[list(k) for k,v in Counter((x['provider'],x['tokens'])for x in rows).items()if v>1])
    dump(base+'.json',d)
    return rows,d


def factual(doc):
    doc=re.sub(r'\[\[[^\]]+\]\]|https?://[^\s)]+|\d{4}-\d{2}-\d{2}|(?<=\d),(?=\d{3})','',doc)
    # Focus on explicit time, rate and money claims, excluding line references.
    doc=doc.replace('**','').replace('`','').replace('‑','-')
    amounts=set()
    for m in re.finditer(r'(?<![\w.])(\d+(?:\.\d+)?)(?:\+)?(?:[ \t-]*)(%|(?:seconds?|minutes?|hours?|days?|weeks?|months?|years?|basis points?|currencies|countries|USD|EUR|GBP)\b)',doc,re.I):
        amounts.add((float(m[1]),m[2].lower()))
    for m in re.finditer(r'([$€£])(\d+(?:\.\d+)?)',doc):
        amounts.add((float(m[2]),{'$':'usd','€':'eur','£':'gbp'}[m[1]]))
    return amounts
def values(doc):
    return set(float(v)for v in re.findall(r'\d+(?:\.\d+)?',re.sub(r'(?<=\d),(?=\d{3})','',doc)))
def keywords(doc):
    return set(re.findall(r'(?<![A-Za-z0-9_])([A-Z]{2,}(?:[._-][A-Z0-9]+)*[._][A-Z0-9]+(?:[._-][A-Z0-9]+)*)(?![a-zA-Z0-9_])',doc))
def risk(jobs):
    out=[]
    for j in jobs:
        if j['direct']:continue
        doc=text(j['source_target'])
        body=split_frontmatter(doc)[1].split('## Related\n')[0]
        raw=text(j['raw_path']).replace('\\_', '_')
        prev=text(j['previous_path']).replace('\\_', '_') if j.get('previous_path') else ''
        units=factual(body)
        nums=values(raw+'\n'+prev)
        codes=keywords(body)
        out.append(dict(id=j['id'],figures=len(units),codes=len(codes),amount_screen=' | '.join(
            f'{x:g} {u}' for x,u in sorted(units) if x not in nums),
            identifier_screen=' | '.join(k for k in sorted(codes) if k not in raw and k not in prev),
            prior_only=' | '.join(k for k in sorted(codes) if k not in raw and k in prev)))
    table('consistency.csv',out)
    return out



def benchmark(jobs):
    base=OUT/'benchmark'
    qs=dict(line.split(' ',1)for line in (OUT/'questions.txt').read_text().splitlines() if line)
    def norm(s):return ' '.join(re.findall('[a-z0-9]+',s.lower()))
    old=[norm(q)for j in jobs for q in j['questions']]
    assert len(old)==754 and len(qs)==len({norm(q)for q in qs.values()})==48
    assert not set(map(norm,qs.values())).intersection(old)
    primary={j['raw_path']:j['id'] for j in jobs}
    direct={j['id']for j in jobs if j['direct']}
    hashes={}
    raw=defaultdict(set)
    stats=[]
    details=[]
    counts=Counter()
    def check(item,role):
        a=item['id']
        refs=item['evidence']
        assert refs
        paths=set()
        for ev in refs:
            p=ev['path']
            assert p.startswith('raw/') and Path(p).is_file() and ev['lines']
            lines=text(p).splitlines()
            assert all(0<i<=k<=len(lines) for i,k in ev['lines']),(role,a,p)
            counts[role+'_ranges']+=len(ev['lines'])
            raw[role].add(p)
            hashes[p]=sha(p)
            paths.add(p)
        return sorted(primary[p]for p in paths if p in primary)
    for letter,grader in zip('ABCDEFGH','DEFABCHG',strict=True):
        f=base/(letter+'.json')
        g=base/('grade-'+letter+'.json')
        answers=read(f)
        grades=read(g)
        assert answers['finished']>answers['started'] and grader!=letter
        stats.append(dict(batch=letter,grader=grader,started=answers['started'],finished=answers['finished'],
                          seconds=round(answers['finished']-answers['started'],3),answers_sha256=sha(f),grades_sha256=sha(g)))
        assert len(answers['answers'])==len(grades)==6
        for i,(a,r) in enumerate(zip(answers['answers'],grades,strict=True),1):
            qid=letter+str(i)
            assert a['id']==r['id']==qid and r['grade'] in {'PASS','PARTIAL','FAIL'}
            assert all(p.startswith('wiki/') and Path(p).is_file() for p in a['sources'])
            hits=check(a,'answer')
            checks=check(r,'grade')
            details.append(dict(id=qid,grade=r['grade'],question=qs[qid],answer=a['answer'],
                                criteria=r['criteria'],assessment=r['reason'],wiki_issue=r.get('wiki_issue') or '',
                                primary='|'.join(hits),grade_primary='|'.join(checks),
                                raw_files=len(a['evidence']),direct='|'.join(sorted(set(hits)&direct))))
    table('answers.csv',details)
    table('batches.csv',stats)
    dump('benchmark-hashes.json',dict(sorted(hashes.items())))
    scores=dict(submitted_grades=dict(Counter(r['grade']for r in details)),old_questions=len(old),
                batch_seconds_median=round(statistics.median(row['seconds']for row in stats),3),
                batch_seconds_sum=round(sum(row['seconds']for row in stats),3),
                answer_window_s=round(max(row['finished']for row in stats)-min(row['started']for row in stats),3),
                unique_answer_primary=len(set(primary)&raw['answer']),
                unique_answer_raw=len(raw['answer']),unique_grader_raw=len(raw['grade']),
                direct=sorted(direct & {primary[p]for p in raw['answer']if p in primary}),
                hits_by_round=dict(Counter(primary[p][:3]for p in raw['answer']if p in primary)),
                no_primary=[row['id']for row in details if not row['primary']],**counts)
    dump('benchmark.json',scores)
    return scores


def con(jobs,pages):
    slugpaths={p.stem:str(p)for p in Path('wiki/sources').rglob('*.md')}
    links=defaultdict(list)
    active=defaultdict(set)
    for j in jobs:
        if j['direct']:continue
        for c in j['concepts']:
            links[c].append(j)
            active[c].add(j['source_target'])
    report=[]
    for c,items in sorted(links.items()):
        doc=text(c)
        prose='\n'.join(line for line in doc.splitlines() if not line.startswith('- [['))
        sources={slugpaths[s]for s in WIKILINK_RE.findall(doc) if s in slugpaths}
        current={j['raw_path'] for j in items}
        secondary={'raw/'+p for n in sources for p in fm(text(n)).get('raw_files',[]) if p.endswith('.md') and Path('raw/'+p).is_file()}-current
        figures=factual(prose)
        fresh=set()
        other=set()
        for pool,vals in ((current,fresh),(secondary,other)):
            for p in pool:vals.update(values(text(p)))
        report.append(dict(concept=c,routes=len(items),sources=len(sources),other_markdown=len(secondary),
                           absent='|'.join(sorted(active[c]-sources)),figures=len(figures),
                           absent_numbers=' | '.join(f'{num:g} {u}'for num,u in sorted(figures) if num not in fresh|other),
                           outside_current=' | '.join(f'{num:g} {u}' for num,u in sorted(figures) if num not in fresh and num in other)))
    table('concepts.csv',report)
    return report



def topics(jobs):
    tagged=defaultdict(list)
    for j in jobs:
        if j['direct']: continue
        assert j['concepts']
        for tag in fm(text(j['source_target']))['tags']:
            if tag!=j['provider']:tagged[j['provider'],tag].append(j)
    known={str(p):set(fm(text(str(p))).get('tags',[])) for p in Path('wiki/concepts').glob('*.md')}
    rows=[]
    for (provider,tag),members in sorted(tagged.items()):
        if len(members)<3:continue
        topics=sorted({p for j in members for p in j['concepts']})
        rows.append(dict(provider=provider,tag=tag,pages=len(members),
                         assigned_concepts='|'.join(Path(p).stem for p in topics),
                         matching_tags='|'.join(Path(p).stem for p in topics if tag in known[p]),
                         ids='|'.join(j['id']for j in members)))
    table('topics.csv',rows)
    return rows

def main():
    jobs,pages=manifest()
    cov,info,names,catalogs=inventory(jobs,pages)
    assert not info['unexpected_canonical_owners'] and not info['unexpected_catalog_paths']
    assert not info['inbound_missing'] and all(v['in_root'] or v['in_provider'] for v in info['concepts'].values())
    assert {r['id']:r['issues'] for r in cov if r['issues']}=={'P02-17':'caption wiki/concepts/paypal-subscriptions.md'}
    docs=sorted(p for p in pages if p.startswith(('wiki/sources/','wiki/concepts/','wiki/companies/')))
    assert len(docs)==419
    (OUT/'scope.txt').write_text(''.join(v+'\n' for v in docs))
    global_lines=(OUT/'validator-global.txt').read_text().splitlines()
    for scope in read(COVER)['rounds']:
        assert global_lines==read(Path(scope['manifest']).parent/'validation.json')['global_before']
    src=risk(jobs)
    concepts=con(jobs,pages)
    grouped=topics(jobs)
    assert len(src)==372 and len(concepts)==43 and not any(a['absent'] for a in concepts)
    scores=benchmark(jobs)
    base,b= retrieval(jobs,names,catalogs)
    alt,a= retrieval(jobs,names,catalogs,True)
    comparisons={}
    for k in (1,3,5):
        hit=lambda r:0<r['rank']<=k
        before={r['id']for r in base if hit(r)}
        after={r['id']for r in alt if hit(r)}
        comparisons[f'top{k}']=dict(gained=sorted(after-before),lost=sorted(before-after),
                                    either=len(after|before),neither=sorted({j['id'] for j in jobs}-after-before))
    dump('ranking-changes.json',comparisons)
    print('Coverage',info['checks'])
    print('Concepts, recurring tags',len(concepts),len(grouped))
    print('Keyword screens',sum(r['figures']for r in src),sum(r['codes']for r in src),sum(r['figures']for r in concepts))
    print('Answers',scores['submitted_grades'])
    print('Catalog',b['overall'])
    print('Adding headings',a['overall'])
    assert b['overall']['exact']==a['overall']['exact']==377

if __name__=='__main__':
    main()


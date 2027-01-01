"""Offline Adyen C71-C77 audit. At repo root run python3 -B path/to/audit.py OUTPUT."""
import argparse
import csv
import hashlib
import json
import math
import re
import statistics
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path('scripts').resolve()))
from validate_wiki import split_frontmatter, parse_frontmatter, check_file, build_link_index
from adyen_crosscheck import CrossChecks
from adyen_actors import ActorChecks
from adyen_refresh import RefreshEvidence, plain
from validate_repairs import validate
from wiki_catalog_search import Catalog

PRIOR, REVISED = validate()


BASE = Path(__file__).resolve().parent
ING = Path('tracking/ingest/adyen')
REG = Path('tracking/collections/adyen/refresh-2026-12-27/accepted-files.jsonl')
QUEUE = ING / 'refresh-2026-12-27'
INDEX = Path('wiki/adyen-index.md')
COMPANY = Path('wiki/companies/adyen.md')
ROOT = Path('wiki/index.md')
CAMPAIGNS = [ING / f'adyen-campaign-{i}' for i in range(71, 78)]
LINK = re.compile(r'\[\[([^\]#|\n]+)(?:#[^\]|\n]*)?(?:\|[^\]\n]*)?\]\]')
PIN = 'f49cb664c4ab4f00d6ac6836a10fec87906da9b28b1ddf7ebd7fa8cbc68ea925'


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def read(p):
    return json.loads(Path(p).read_bytes())


def csv_rows(p):
    with Path(p).open(newline='') as f:
        return list(csv.DictReader(f))


def dump(p, obj):
    p.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + '\n')


def table(p, rows):
    with p.open('w', newline='') as f:
        if rows:
            w = csv.DictWriter(f, fieldnames=rows[0], lineterminator='\n')
            w.writeheader()
            w.writerows(rows)


def meta(text):
    return parse_frontmatter(split_frontmatter(text)[0] or '')


def refs(text):
    return [x.strip('"\'') for x in meta(text).get('raw_files', [])]


def require(condition, item):
    if not condition:
        raise ValueError(item)


def load():
    frozen = read(CAMPAIGNS[-1] / 'shortlist-check.json')
    require(sha(QUEUE / 'shortlist.csv') == frozen['selection'], 'shortlist')
    queue = csv_rows(QUEUE / 'shortlist.csv')
    progress = read(QUEUE / 'progress.json')
    require(not csv_rows(QUEUE / 'remaining.csv') and progress['closed'] == len(queue)
            and progress['review_separately'] == [1054, 1059], 'queue status')
    registry = [json.loads(line) for line in REG.read_text().splitlines()]
    pins = {r['raw']: r for r in registry}
    require(len(pins) == len(registry), 'accepted duplicates')
    jobs, repairs, original = {}, {}, {}
    for c in CAMPAIGNS:
        require(sha(c/'manifest.json') == frozen['manifests'][c.name], c)
        for j in read(c / 'manifest.json')['jobs']:
            k = j['job_id']
            require(k not in jobs, k)
            j.setdefault('dependencies', [j['concept']])
            jobs[k] = j
        for row in csv_rows(c / 'queries.csv'):
            key = (row['job_id'], int(row['question_no']))
            require(key not in original, key)
            original[key] = row
        fixed = c / 'prior-corrections/installed.json'
        if fixed.exists():
            for k, f in read(fixed)['changes'].items():
                folder = Path(f['candidate']).parent if 'candidate' in f else fixed.parent / k
                require(sha(folder / 'candidate.md') == f['after']
                        and sha(folder / 'reviewer/answer.json') == f['review']
                        and read(folder / 'reviewer/answer.json')['verdict'] == 'approved', folder)
                if f['target'] == jobs[k]['source_target']:
                    require(sha(folder/'answers.json') == (f.get('current_pair') or f['answer_hash']), k)
                    repairs[k] = folder
                else:
                    require(f['target'] in jobs[k]['dependencies'], f)
    require(len(jobs) == len(queue) == len(frozen['owner_pins']) == 631, 'size')
    require(len({j['canonical_url'] for j in jobs.values()}) == 631, 'URL collision')
    require(len(original) == 2*len(jobs), 'archived questions')
    require(sha(BASE/'questions.json') == PIN, 'question set')
    fresh = read(BASE/'questions.json')
    norm = lambda s: ' '.join(s.lower().split())
    require(len({norm(r['question']) for r in fresh}) == 48 and
            not ({norm(r['question']) for r in fresh} & {norm(r['question']) for r in original.values()}),
            'repeated prompt')
    raw = {}
    for n, q in enumerate(queue, 1):
        key = 'adyen-' + q['review_id']
        j = jobs[key]
        require(n == j['priority'] == int(q['priority']) and all(
            str(j[x]) == q[x] for x in ('catalog', 'state', 'url', 'raw_path', 'raw_sha256',
                                        'previous_path', 'previous_sha256')), key)
        require(q['source_target'] == ('' if j['state'] == 'new' else j['source_target']), key)
        source = j['source_target']
        actual = hashlib.sha256(PRIOR[source].encode()).hexdigest() if source in PRIOR else sha(source)
        require(actual == frozen['owner_pins'][source], (key, 'original owner'))
        a = pins[j['raw_path']]
        require(a['url'] == j['url'] == j['canonical_url'] + '.md' and
                a['id'] == j['review_id'] and a['state'] == j['state'], (key, 'identity'))
        raw[key] = {}
        for role, field in [('raw','raw'), ('previous','previous_raw')]:
            path = j[role + '_path']
            require((a.get(field) or '') == path, (key, role))
            if path:
                require(sha(path) == j[role + '_sha256'] == a[role + '_sha256'], path)
                text = Path(path).read_text()
                require(text.splitlines()[:2] == [f"<!-- Source URL: {j['url']} -->",
                       f"<!-- Fetched: {Path(path).stem} -->"], (key, path))
                raw[key][role] = text
    return jobs, raw, repairs, original


def approvals(k, j, raw, repairs, original):
    c = ING / ('adyen-campaign-' + j['scope'][1:])
    d = read(c / 'decisions' / (k + '.json'))
    p = Path(d['receipt']).parent
    review = p / ('reviewer-replacement' if (p/'reviewer-replacement').exists() else 'reviewer') / 'answer.json'
    require(d['state'] == 'approved' and sha(d['receipt']) == d['receipt_sha256']
            and sha(p/'candidate.md') == d['candidate_sha256']
            and sha(review) == d['review_sha256'] and read(review)['verdict'] == 'approved'
            and sha(p/'answers.json') == d['pair_sha256'], (k, 'decision'))
    for n, a in enumerate(read(p/'answers.json'), 1):
        ctrl = original[k, n]
        require(all(ctrl[x] == a[x] for x in ('question','answer')), (k, 'control'))
    p = repairs.get(k, p)
    candidate = (p/'candidate.md').read_bytes()
    source = j['source_target']
    live = PRIOR[source].encode() if source in PRIOR else Path(source).read_bytes()
    require(candidate == live or (j['scope']=='C72' and candidate.replace(b'\n> \n',b'\n>\n') == live),
            (k, 'installed'))
    receipt = read(p/'receipt.json')
    require(receipt['raw_sha256'] == j['raw_sha256'] and receipt['raw_path'] == j['raw_path'], (k,'receipt'))
    quotes = receipt['quotes']
    lines = raw['raw'].splitlines()
    for q in quotes:
        n = int(re.fullmatch(r'line (\d+)', q['location']).group(1))
        require(n > 0 and q['text'] in lines[n-1], (k, 'quote', n))
    answers = read(p/'answers.json')
    require(len(answers) == 2 and all(a['answer'].strip() and a['question'] == j['questions'][i]
            and a['canonical_url'] == j['canonical_url'] and a['owner'] == '[['+Path(j['source_target']).stem+']]'
            and a['raw'] == [j[tag+'_path'] for tag in raw] for i,a in enumerate(answers)), (k,'QA'))
    return p, REVISED.get(source, [a['answer'] for a in answers]), len(quotes)


def inventory(out):
    found, missing, owners, urls, pages = set(), [], defaultdict(list), defaultdict(list), {}
    for p in sorted(Path('wiki/sources').rglob('*.md')):
        s = p.read_text()
        raw_files = refs(s)
        if not raw_files:
            missing.append(str(p))
        found.update(raw_files)
        if p.parent.name == 'adyen':
            pages[p.stem] = s
            urls[meta(s).get('canonical_url')].append(p.stem)
            for f in raw_files:
                owners[f].append(p.stem)
    top = list(Path('raw').glob('*.md'))
    orphans = sorted(str(p) for p in top if p.name not in found)
    legacy = sorted(str(p) for p in Path('raw').glob('github-*') if p.is_dir()
                    and not Path(str(p)+'.md').exists())
    table(out/'legacy-inventory.csv', [dict(number=n,path=p,status='outside selection')
          for n,p in enumerate(orphans+legacy,1)])
    dump(out/'inventory.json', dict(top_level=len(top),
        unreferenced=len(orphans),missing_stub=legacy, missing_raw_files=missing,
        by_prefix=dict(Counter(Path(p).stem.split('-')[0] for p in orphans)),
        disposition='Informational snapshot. Outside this selection. See legacy-inventory.csv.'))
    return pages, owners, urls


def catalog():
    rows = {}
    for line in INDEX.read_text().splitlines():
        m = re.match(r'^- \[\[(source-[^\]|]+)(?:\|[^\]]*)?\]\](.*)', line)
        if m:
            key, caption = m.groups()
            require(key not in rows, ('duplicate index',key))
            rows[key] = caption.strip(' —')
    return rows


def audit(out):
    jobs, raw, repairs, original = load()
    pages, owners, urls = inventory(out)
    catalog_rows = catalog()
    company = COMPANY.read_text()
    index = INDEX.read_text()
    root = ROOT.read_text()
    concepts = {str(p):p.read_text() for p in sorted(Path('wiki/concepts').glob('*.md'))}
    topics = sorted({v for j in jobs.values() for v in j['dependencies']})
    scoped = sorted({ROOT, INDEX, COMPANY, Path('wiki/adyen-log.md'), *map(Path, topics),
                     *map(Path, PRIOR), *(Path(j['source_target']) for j in jobs.values())})
    link_db = build_link_index()
    errors = []
    for p in scoped:
        if p in (INDEX, ROOT):
            # The two navigation indexes are intentionally outside the typed page schema.
            errors.extend(f'{p}: unresolved [[{v}]]' for v in LINK.findall(p.read_text())
                          if v.strip() not in link_db)
        else:
            check_file(p.resolve(), link_db, errors)
    (out/'validator-scoped.txt').write_text(f'{len(scoped)} files, {len(errors)} issues\n' +
        ''.join(e+'\n' for e in errors))
    checked_tags = defaultdict(set)
    concept_tags = defaultdict(set)
    for path, s in concepts.items():
        for tag in meta(s).get('tags', []):
            concept_tags[tag].add(path)
    links = {p:Counter(LINK.findall(s)) for p,s in {str(INDEX):index,str(COMPANY):company,**concepts}.items()}
    by_target = defaultdict(list)
    for path, text in {str(COMPANY):company,**{t:concepts[t] for t in topics}}.items():
        for n,line in enumerate(text.splitlines(),1):
            for stem in LINK.findall(line):
                if stem.startswith('source-adyen-'):
                    by_target[path,stem].append(line)
    catalog_count = int(meta(company)['source_count'])
    gap = sorted(k for k in pages if k not in catalog_rows)
    missing = sorted(set(catalog_rows)-{p.stem for p in Path('wiki/sources').rglob('*.md')})
    root_links = LINK.findall(root)
    concept_drift = [p for p in topics if Path(p).stem not in
                     (links[str(INDEX)] if Path(p).stem.startswith('adyen-') else root_links)]
    history = {k:pages[Path(j['source_target']).stem].partition('## Historical snapshot')[2]
               .partition('## Raw Sources')[0] for k,j in jobs.items()}
    cross = CrossChecks(SimpleNamespace(raw=raw,jobs=jobs,history=history))
    records, advisories, routes, tag_checks = [], [], [], []
    lexical, reader_flags = [], []
    for k,j in jobs.items():
        stem = Path(j['source_target']).stem
        s = pages[stem]
        m = meta(s)
        current = s.split('## Historical snapshot')[0].split('## Raw Sources')[0]
        related = LINK.findall(current.split('## Related')[-1])
        for tag in m.get('tags', []):
            checked_tags[tag].add(stem)
        raw_paths = [j[role+'_path'][4:] for role in raw[k]]
        raw_links = [x[4:]+'.md' for x in LINK.findall(s.partition('## Raw Sources')[2].split('\n## ')[0]) if x.startswith('raw/')]
        p, answers, qn = approvals(k,j,raw[k],repairs,original)
        caption = catalog_rows.get(stem,'')
        topic_names = [Path(t).stem for t in j['dependencies']]
        flags = []
        def check(cond, label):
            if not cond:
                flags.append(label)
        check(m.get('canonical_url')==j['canonical_url'] and urls[j['canonical_url']]==[stem], 'canonical')
        check(refs(s)==raw_paths==raw_links, 'raw links')
        check(all(owners[x]==[stem] for x in raw_paths), 'owner')
        check((not j['previous_path'] and not history[k]) or
              (j['previous_path'] and Path(j['previous_path']).stem in history[k]), 'history')
        check(links[str(INDEX)][stem]==1 and caption, 'provider index')
        check(stem not in root_links, 'root duplicate')
        check(links[str(COMPANY)][stem]>=1 and 'adyen' in related, 'company')
        check('2026-12-27' in caption or 'December 27' in caption, 'old index')
        back = 0
        for target in [str(COMPANY), *j['dependencies']]:
            rows = by_target[target,stem]
            reciprocal = Path(target).stem in LINK.findall(s) and bool(rows)
            current_route = Path(target).stem in LINK.findall(current)
            check(Path(target).stem != Path(j['concept']).stem or current_route, 'missing primary')
            back += bool(rows)
            check(reciprocal, 'missing route '+Path(target).stem)
            routes.append(dict(id=j['review_id'],target=target,mentions=len(rows),reciprocal=reciprocal,current_route=current_route,
                               same_caption=any(caption and caption in line for line in rows)))
        pieces = current.partition('## Overview')[2].partition('## Key takeaways')
        takeaways = pieces[-1].partition('## Related')[0]
        # Preserve the original field split. New in-line warnings before the original
        # callout belong to current guidance and must not hide the rest of the chapter.
        marker = '> [!'
        original_page = PRIOR.get(j['source_target'], current).split('## Historical snapshot')[0]
        added = max(0, current.count(marker) - original_page.count(marker))
        chunks = takeaways.split(marker, added + 1)
        detail = marker.join(chunks[:added + 1])
        change = chunks[added + 1] if len(chunks) > added + 1 else ''
        draft = dict(overview=pieces[0].strip(), details=detail.strip(), change=change.strip(),
                     caption=caption, answers=answers)
        j.setdefault('route_pins',[dict(target_path=t) for t in j['dependencies']])
        advisories.extend(cross.review(k,draft))
        pair = RefreshEvidence(raw[k]['raw'],raw[k].get('previous',''))
        checks = {field:plain(draft[field]) for field in ('overview','details','caption','change')}
        checks.update(history=plain(history[k]), current=checks['overview']+' '+checks['details'],
                      answer_1=plain(answers[0]),answer_2=plain(answers[1]),
                      concept=plain(concepts[j['concept']].split('## Sources')[0]))
        for advisory in [*pair.consistency.inspect(checks,pair), *pair.claims.inspect(checks),
                         *ActorChecks(pair).review({a:v for a,v in checks.items() if a not in ('current','history','concept')})]:
            reader_flags.append(dict(owner=k,**advisory))
        for t in j['dependencies']:
            if cross.rules[k]:
                advisories.extend(dict(**a,target=t) for a in cross.shared(k,concepts[t]))
        # Flag numeric quantities in undated current guidance for follow-up, excluding
        # citation coordinates, dates and markup. This never decides factual accuracy.
        comparison = '\n'.join(raw[k].values())
        def numbers(value):
            value = re.sub(r'\([^()\n]*(?:lines? |[Ll]\d)[^()\n]*\)', '', value)
            value = re.sub(r'(?:December 27|September 1[45]|November \d+)(?:,? 2026)?', '', value)
            value = re.sub(r'\b20\d\d-\d\d-\d\d\b|\b[Ll]ines? [\d, –\-and]+',' ',value)
            return set(re.findall(r'(?<![\w.])\d+(?:\.\d+)?(?!\w|\.\d)',re.sub(r'(?<=\d),(?=\d{3}\b)','',value)))
        suspects = sorted(numbers(draft['overview']+'\n'+detail) - numbers(comparison))
        if suspects:
            lexical.append(dict(id=j['review_id'],absent_numbers=' '.join(suspects),source=stem))
        records.append(dict(scope=j['scope'],id=j['review_id'],catalog=j['catalog'],state=j['state'],
            url=j['canonical_url'],source=j['source_target'],sha256=sha(j['source_target']),
            raw=j['raw_path'],current_sha256=j['raw_sha256'],prior=j['previous_path'],
            prior_sha256=j['previous_sha256'],approved=str(p),control_answers=len(answers),quotes=qn,
            corrected=k in repairs,reviewed_update=j['source_target'] in REVISED,
            audit_repair=j['source_target'] in PRIOR,whitespace_only=sha(p/'candidate.md')!=(
                hashlib.sha256(PRIOR[j['source_target']].encode()).hexdigest()
                if j['source_target'] in PRIOR else sha(j['source_target'])),
            concept_targets=' '.join(topic_names),backlinks=back,flags=' | '.join(flags)))
    for tag, stems in sorted(checked_tags.items()):
        if len(stems)<3 or tag=='adyen':
            continue
        exact = [p for p in concepts if Path(p).stem in (tag,'adyen-'+tag)]
        matching = sorted(concept_tags[tag])
        relevant = sorted(p for p in set(matching+exact) if Path(p).stem.startswith('adyen-')
                          or Path(p).stem==tag)
        unlinked = [stem for stem in sorted(stems) if not any(stem in links[p] for p in relevant)]
        tag_checks.append(dict(tag=tag,owners=len(stems),exact=' '.join(exact),
            tagged_topics=len(relevant),no_matching_tag_route=len(unlinked),candidates=' '.join(unlinked)))
    table(out/'coverage.csv',records)
    table(out/'routes.csv',routes)
    table(out/'topics.csv',tag_checks)
    table(out/'numeric-screen.csv',lexical)
    dump(out/'advisories.json',advisories)
    dump(out/'claim-screen.json',reader_flags)
    partial = []
    for k,j in jobs.items():
        anchors = [str(n) for n,line in enumerate(raw[k]['raw'].splitlines(),1)
                   if 'unclaimed amount after an initial capture' in line.lower()]
        if anchors:
            text = pages[Path(j['source_target']).stem].split('## Related')[0]
            partial.append(dict(id=j['review_id'],raw=j['raw_path'],lines=' '.join(anchors),
                states_initial_capture='initial capture' in text.lower(),source=j['source_target']))
    table(out/'partial-captures.csv',partial)
    counts = dict(campaigns=dict(Counter(r['scope'] for r in records)),
        owners=len(records),raw=sum(map(len,raw.values())),controls=len(original),
        corrections=len(repairs),quotes=sum(r['quotes'] for r in records),
        whitespace=sum(r['whitespace_only'] for r in records),
        mix=dict(Counter(r['catalog']+' '+r['state'] for r in records)),
        topic_count=len(topics),routes=len(routes),broken=sum(not r['reciprocal'] for r in routes),
        historical_route=sum(not r['current_route'] for r in routes),
        different_caption=sum(not r['same_caption'] for r in routes),
        provider_count=catalog_count,listed=len(catalog_rows),missing_owners=gap,missing_targets=missing,
        provider_in_root='adyen-index' in root_links,concept_index_missing=concept_drift,
        validation_issues=len(errors),flags=dict(Counter(x for r in records for x in r['flags'].split(' | ') if x)),
        scoped=len(scoped),advisories=len(advisories),claim_screen=len(reader_flags),numeric_screen=len(lexical))
    counts.update(historical_route_owners=len({r['id'] for r in routes if not r['current_route']}),
                  topics_missing_tag=sum(r['tagged_topics']==0 for r in tag_checks),topics_reviewed=len(tag_checks),
                  specific_initial_capture=len(partial))
    require(sum(counts['campaigns'].values())==631, 'coverage')
    dump(out/'coverage.json',counts)
    print(counts)


def tokens(s):
    s = re.sub(r'([a-z])([A-Z])',r'\1 \2',s)
    return [t for t in re.findall(r'[^\W_]+', s.casefold()) if t not in {
        'adyen','docs','source','2026','the','a','for','to','an','and','of','in','is','on','or','does','do','how'}]


class Search:
    """BM25 over the actual slug and catalog row, using no shortlist labels."""
    def __init__(self, rows):
        items = {k:Counter(tokens(k+' '+v)) for k,v in rows.items()}
        mean = statistics.mean(sum(f.values()) for f in items.values())
        df = Counter(t for f in items.values() for t in f)
        self.postings = defaultdict(list)
        for slug,f in items.items():
            k = 1.2*(.25+.75*sum(f.values())/mean)
            for term,n in f.items():
                w = math.log(1+(len(items)-df[term]+.5)/(df[term]+.5))
                self.postings[term].append((slug,w*n*2.2/(n+k)))

    def query(self, text):
        scores = defaultdict(float)
        for t in sorted(set(tokens(text))):
            for slug,w in self.postings.get(t,()):
                scores[slug] += w
        return sorted(((round(score,10),slug) for slug,score in scores.items()),
                      key=lambda x:(-x[0],x[1]))


def stats(values):
    s = sorted(values)
    return dict(n=len(s),median_ms=round(statistics.median(s),3),
                p95_ms=round(s[math.ceil(len(s)*.95)-1],3),max_ms=round(s[-1],3),
                total_ms=round(sum(s),3))


def metrics(rows):
    return {name:dict(n=len(group),top1=sum(r['rank']==1 for r in group),
                      unique_first=sum(r['rank']==1 and r['top_ties']==1 for r in group),
                      top5=sum(0<r['rank']<=5 for r in group),top10=sum(0<r['rank']<=10 for r in group),
                      duplicates=sum(r['same_prompt']>1 for r in group))
            for name, group in [('all',rows),('docs',[r for r in rows if r['kind']=='docs']),
                                ('api',[r for r in rows if r['kind']=='api-explorer'])]}


def retrieval(out, include_titles=False, *, live=False):
    prefix = 'live-' if live else 'title-' if include_titles else ''
    jobs,raw,_,_=load()
    start = time.perf_counter()
    if live:
        search = Catalog('adyen')
        rows = search.paths
    else:
        rows = catalog()
    if include_titles:
        # Use only wiki titles, never the held-out raw title or target ID as an indexed alias.
        for page in Path('wiki/sources').rglob('*.md'):
            if page.stem in rows:
                rows[page.stem] = meta(page.read_text()).get('title','')+' '+rows[page.stem]
    if not live:
        search = Search(rows)
    build = (time.perf_counter()-start)*1000
    prompts = {}
    for k,j in jobs.items():
        first = r'^title:\s*(.+)' if j['catalog']=='docs' else r'^# (.+)'
        prompts[k] = re.search(first,raw[k]['raw'],re.M).group(1).strip().strip('"')
    duplicates = Counter(' '.join(tokens(x)) for x in prompts.values())
    probes, tests = [], []
    for k,j in jobs.items():
        query = prompts[k]
        slug = Path(j['source_target']).stem
        start = time.perf_counter()
        if live:
            weights = search.scores(query)
            results = [(weights[slug],slug) for slug in sorted(weights,key=lambda s: (-weights[s],s))]
        else:
            results = search.query(query)
        lookup = (time.perf_counter()-start)*1000
        names = [x[1] for x in results]
        rank = names.index(slug)+1 if slug in names else 0
        start = time.perf_counter()
        require(slug in rows, slug)
        page = Path('wiki/sources/adyen',slug+'.md').read_text()
        path = 'raw/'+refs(page)[0]
        require(path == j['raw_path'] and meta(page)['canonical_url']==j['canonical_url']
                and sha(path)==j['raw_sha256'], (k,'exact route'))
        resolve = (time.perf_counter()-start)*1000
        probes.append(dict(id=j['review_id'],kind=j['catalog'],query=query,expected=slug,
            rank=rank,top_ties=sum(x[0]==results[0][0] for x in results),
            same_prompt=duplicates[' '.join(tokens(query))],first=names[0] if names else '',
            lookup_ms=round(lookup,5),resolve_ms=round(resolve,5)))
    if live:
        start = time.perf_counter()
        search = Catalog('adyen',multi=True)
        multi_build = (time.perf_counter()-start)*1000
    for q in read(BASE/'questions.json'):
        start = time.perf_counter()
        if live:
            names = search.rank_multi(q['question'])
        else:
            names = [x[1] for x in search.query(q['question'])]
        elapsed = (time.perf_counter()-start)*1000
        expected = [Path(jobs['adyen-'+str(n)]['source_target']).stem for n in q['targets']]
        ranks = [names.index(s)+1 if s in names else 0 for s in expected]
        tests.append(dict(id=q['id'],targets=' '.join(map(str,q['targets'])),ranks=' '.join(map(str,ranks)),
            any5=any(0<n<=5 for n in ranks),all5=all(0<n<=5 for n in ranks),all10=all(0<n<=10 for n in ranks),
            first=names[0],elapsed_ms=round(elapsed,5)))
    table(out/(prefix+'retrieval.csv'),probes)
    table(out/(prefix+'question-search.csv'),tests)
    report = dict(catalog=len(rows),index_build_ms=round(build,3),exact=len(probes),
        title=metrics(probes),search=stats([r['lookup_ms'] for r in probes]),
        resolve=stats([r['resolve_ms'] for r in probes]),
        questions={s:sum(r[s] for r in tests) for s in ('any5','all5','all10')},
        question_search=stats([r['elapsed_ms'] for r in tests]))
    if live:
        report['multi_build_ms'] = round(multi_build,3)
    dump(out/(prefix+'retrieval.json'),report)
    print(report)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    opt = parser.parse_args()
    opt.output.mkdir(exist_ok=True,parents=True)
    audit(opt.output)
    retrieval(opt.output)
    retrieval(opt.output, include_titles=True)
    retrieval(opt.output, live=True)

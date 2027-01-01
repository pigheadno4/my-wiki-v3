"""Re-run the decision prompts on pre-edit and installed text. Output is advisory."""
from audit import (
    BASE, PRIOR, Path, ActorChecks, RefreshEvidence, SimpleNamespace, REG, csv_rows, dump,
    json, load, plain, read, require, sys, table,
)
from adyen_crosscheck import decision_evidence, decision_questions


def replay(out):
    jobs, raw, _, _ = load()
    registry = {r['id']: r for r in map(json.loads, REG.read_text().splitlines())}
    rows = list(csv_rows(BASE/'coverage.csv'))
    for n in [465, 1879, 1925, 1991]:
        reg = registry[n]
        key = 'adyen-' + str(n)
        jobs[key] = {'canonical_url': reg['url'][:-3], 'raw_path': reg['raw']}
        raw[key] = {'raw': Path(reg['raw']).read_text()}
    # Evidence for the four linked owners was verified when reconstituting the review orders.
    ctx = SimpleNamespace(jobs=jobs, raw=raw)
    links = {k: {rule: cites} for k, rule, cites in decision_evidence(ctx)}
    checks = []
    for row in rows:
        n = int(row['id'])
        key = 'adyen-' + str(n)
        source = row['source']
        pair = raw[key]
        evidence = SimpleNamespace(lines=pair['raw'].splitlines(),
                                   previous_lines=pair.get('previous', '').splitlines())
        warnings = ActorChecks(evidence)
        if not ('refund_actor' in warnings.current or key in links or
                'unclaimed amount after an initial capture' in pair['raw'].lower()):
            continue
        current = Path(source).read_text()
        old = PRIOR.get(source, current)
        proof = BASE/'repairs'/f'{n}.json'
        control = read(Path(row['approved'])/'answers.json')
        revised = read(proof).get('revised_answers', control) if proof.exists() else control
        result = dict(id=n, source=source)
        for label, page, answers, captions in [
                ('before', old, control, PRIOR['wiki/adyen-index.md']),
                ('after', current, revised, Path('wiki/adyen-index.md').read_text())]:
            chapter = page.partition('## Overview')[2].partition('## Related')[0]
            caption = next(line for line in captions.splitlines() if '[['+Path(source).stem+']]' in line)
            fields = dict(chapter=chapter, caption=caption,
                          answer_1=answers[0]['answer'], answer_2=answers[1]['answer'])
            reports = warnings.review(fields) + list(decision_questions(key, links.get(key, {}), fields))
            if 'unclaimed amount after an initial capture' in pair['raw'].lower():
                ev = RefreshEvidence(pair['raw'], pair.get('previous', ''))
                src = {k: plain(v) for k, v in fields.items()}
                src.update(current=src['chapter'], history='', change='', details='', overview='', concept='')
                reports += [r for r in ev.claims.inspect(src) if r['rule'] == 'initial_capture']
            result[label] = ' '.join(sorted({r['rule']+'/'+r['field'] for r in reports}))
        checks.append(result)
    table(out/'decision-checks.csv', checks)
    dump(out/'linked-evidence.json', links)
    require(all(not any(s.startswith('Verify separately') for s in cites)
                for rules in links.values() for cites in rules.values()), 'unbound reference')
    print('Before', [r['id'] for r in checks if r['before']])
    print('After', [r['id'] for r in checks if r['after']])


if __name__ == '__main__':
    replay(Path(sys.argv[1]))

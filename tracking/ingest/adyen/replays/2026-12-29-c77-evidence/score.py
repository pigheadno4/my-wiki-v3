"""Score after the scan. Labels are manually matched to requests, never passed to a checker."""
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
import runpy
from statistics import median

from evidence import BASE, HERE, ROOT, check, digest, dump, frozen, read, sha
from replay import Batch

# Left = exact saved review and one-based change. Right = required issue locations.
# Topic evidence credit depends on the actual receipt in that proposal, not just the owner's ID.
# Both comparisons use the same labels. A known incomplete part caps the grade at partial.
LABELS = {
    '3071/3.1': '3071:booking:answer2',
    '3071/4.1': 'packet',
    '3193/1.1': '3193:redirect_actor:change,answer2',
    '3d-secure/1.1': '3194:redirect_actor:change,answer2',
    '3d-secure/2.1': '3193:prior_chapter:history 3194:prior_chapter:history',
    '3d-secure/3.1': '3193:request_stage:change,answer2',
    'financial-products/1.1': '330:payout_window:answer2',
    'issuing/1.5': '420:cancel_actor:details',
    'issuing/2.4': '435:sdk_name:caption',
    'online-authentication/1.1': '637:method_choice:details',
    'online-authentication/1.2': '637:liability:change,answer2',
    'online-payments/1.1': '1618:variant_scope:topic 1621:variant_scope:topic',
    'online-payments/1.2': '1618:duplicate_url:chapter 1621:duplicate_url:chapter',
    'online-payments/1.3': '861:component_version:caption',
    'platform-internal-transfers/1.1': '3152:prior_chapter:history 3152:linked_caption:history',
    'platforms/1.2': '3151:booking:details,answer1 3071:booking:answer1',
    'platforms/1.4': '3151:linked_caption:history 3152:linked_caption:history',
    'platforms/1.5': '2054:local_bank:details,answer2',
    'reporting/1.1': '2459:optional_bin:topic',
    'reporting/1.2': '2459:mid_literal:details,change',
    'terminal-api/1.4': '2720:nested:change',
    'terminal-management/1.1': '2908:asset_model:caption',
    'webhooks/1.1': '3151:booking:details,answer1',
    'webhooks/1.2': '3152:beneficiary:chapter,answer1,topic',
    'webhooks/1.3': '2922:reference_owner:answer2',
    'webhooks/2.1': '3151:caption_date:change,history 3152:caption_date:change,answer2,history',
    'webhooks/2.2': '3152:history_scope:change,answer2',
}
LIMIT = {
    '3d-secure/3.1': 'Stage ambiguity signalled, but not the exact October date and resend implication.',
    'webhooks/1.1': 'Both deduction assertions signalled. No separate signal for the omitted dated correction.',
}
NOTES = {
    '3193/1.1': 'The warning is byte-identical to the change in each verified route.',
    '3071/4.1': 'Two wrong packets for one review. Separate review, unchanged candidate and answers.',
    'platforms/1.1': 'Historical attribution was superseded. The final text distinguishes creation from update.',
    'reporting/1.3': 'Raw links were in the candidate. The order had truncated the historical section and links.',
    'webhooks/2.1': 'Date proof in both final shared packets clears the remaining source prompt.',
}
# A reopening is counted only if the signal relates to the actual reason for withdrawal.
REOPEN = {
    '3194/2': 'redirect_actor', '2908/2': 'asset_model', '330/1': 'payout_window',
    '420/1': 'cancel_actor', '3193/2': 'request_stage', '861/1': 'component_version',
    '1618/1': 'duplicate_url', '1621/1': 'duplicate_url', '435/1': 'sdk_name',
    '2720/1': 'nested', '637/1': 'liability method_choice', '2459/1': 'mid_literal',
    '2922/1': 'reference_owner', '3071/2': 'booking', '2054/2': 'local_bank',
    '3151/2': 'booking', '3152/2': 'beneficiary', '3152/3': 'history_scope',
}


def write_csv(name, rows):
    with (HERE / name).open('w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def verify_source(batch, key, where, ref):
    folder = BASE / where
    job = batch.c.jobs[key]
    record = read(ref)
    check(record['job_id'] == key and record['attempt'] == int(folder.name), ref)
    check(ROOT / record['receipt'] == folder / 'receipt.json', where)
    review = 'reviewer-replacement' if (folder / 'reviewer-replacement').exists() else 'reviewer'
    for filename, label in (('receipt.json', 'receipt_sha256'), ('candidate.md', 'candidate_sha256'),
                            ('answers.json', 'pair_sha256'), (review + '/answer.json', 'review_sha256')):
        check(digest(folder / filename) == record[label], filename)
    check(record['raw_sha256'] == job['raw_sha256'] and
          read(folder / review / 'answer.json')['verdict'] == 'approved', where)
    return record


def retention(batch, result):
    c = batch.c
    q = list(csv.DictReader((BASE / 'queries.csv').open(newline='')))
    check(len(q) == 180, 'answer count')
    audit = []
    for key, where in result['final_sources'].items():
        j = c.jobs[key]
        d = verify_source(batch, key, where, BASE / 'decisions' / (key + '.json'))
        answers = read(BASE / where / 'answers.json')
        rows = [r for r in q if r['job_id'] == key]
        for n, (row, a, text, question) in enumerate(zip(rows, answers, batch.drafts[where]['answers'],
                                                        j['questions'], strict=True), 1):
            check(row['question_no'] == str(n) and row['question'] == a['question'] == question and
                  row['answer'] == a['answer'] == text and row['url'] == a['canonical_url'] == j['canonical_url']
                  and row['source'] == a['owner'] == '[[' + Path(j['source_target']).stem + ']]' and
                  row['current'] == j['raw_path'] and row['prior'] == (j['previous_path'] or '') and
                  a['raw'] == [x for x in (row['current'], row['prior']) if x] and
                  row['review'] == d['review_sha256'], key)
            audit.append(dict(owner=key, number=n, attempt=d['attempt'], question_sha256=sha(question),
                              answer_sha256=sha(text), url=row['url'], current_sha256=j['raw_sha256'],
                              previous_sha256=j['previous_sha256'], review_sha256=row['review'],
                              receipt_sha256=d['receipt_sha256']))
    write_csv('answers.csv', audit)
    superseded = {digest(f): f for f in (BASE / 'superseded').rglob('decision.json')}
    for order, e in zip(result['reopens'], [x for x in c.events if x['op'] == 'reopen'], strict=True):
        key = e['job']
        previous = verify_source(batch, key, order['source'], superseded.pop(e['decision']))
        check(order['receipt'] == previous['receipt_sha256'], order)
    check(not superseded, 'missed reopens')
    for path, draft in batch.drafts.items():
        receipt = read(BASE / path / 'receipt.json')
        for item in receipt['suggestions']['concepts']:
            check(item in read(BASE / path / 'verified-links.json') and
                  item['warnings'] == [draft['change']], path)
    # Actual supplied evidence in the replacement and exact draft identity.
    folder = BASE / 'attempts/adyen-3071/4/reviewer-replacement'
    auth = read(folder / 'authorization.json')
    original = folder.relative_to(BASE).as_posix()
    check(auth['files'] == {cap.path: cap.raw_sha for cap in c.expected[original]}, 'replacement')
    for path, expected in auth['unchanged'].items():
        check(digest(folder.parent / path) == expected, path)
    check(digest(folder.parent / 'reviewer/answer.json') == auth['prior'], 'failed review retained')
    source = BASE / result['scans']['merge-review/adyen-reporting/1']['sources']['adyen-3184']
    segment = (source / 'candidate.md').read_text().split('## Raw Sources\n')[1]
    check(all('[[' + cap.path[:-3] + '|' in segment for cap in c.caps['adyen-3184']), 'both report links')
    return dict(answers=len(audit), unique_questions=len(set(r['question'] for r in q)),
                unique_answers=len(set(r['answer'] for r in q)), sources=len(result['final_sources']),
                topics=len(result['final_topics']), withdrawals=len(result['reopens']),
                withdrawn_owners=len({x['source'].split('/')[1] for x in result['reopens']}),
                audits=3, verified_quotes=read(BASE / 'verification.json')['counts']['quotes'],
                routes=len(read(BASE / 'final-routes.json')['placements']))


def reports(batch, scan):
    reviews, after = {}, {}
    for e in batch.c.events:
        if e['op'] != 'result':
            continue
        where = e['order']
        answer = BASE / where / 'answer.json'
        check(digest(answer) == e['answer_sha256'], where)
        if e['phase'] == 'audit' or e['kind'] == 'worker':
            continue
        role = 'source' if e['phase'] == 'source' else 'merge'
        ref = where.rsplit('/', 1)[0] if role == 'source' else where
        k, v = ref.split('/')[1:]
        reviews[where] = (role, ref, k, v, read(answer))
        after.setdefault(k, []).append(where)
    check(len(reviews) == 190, 'all source and merge reviews')
    for path, (phase, ref, k, version, data) in reviews.items():
        if data['verdict'] == 'approved':
            continue
        targets = data['required_changes']
        attempts = after[k]
        following = attempts[attempts.index(path) + 1]
        last = attempts[-1]
        final = scan['final_sources' if phase == 'source' else 'final_topics'][k]
        check(data['verdict'] == 'changes_requested' and len(targets) and
              reviews[last][1] == final and reviews[last][-1]['verdict'] == 'approved', ref)
        if phase == 'source':
            check(read(BASE / ref / 'feedback.txt') == data, ref)
        else:
            previous, _ = json.JSONDecoder().raw_decode(batch.proposals[following]['reason'])
            check(previous == targets, path + ' complete carry-forward')
        for i, change in enumerate(targets, 1):
            yield dict(label=k[6:] + '/' + version + '.' + str(i), phase=phase, owner=k, returned=path,
                       request_sha256=sha(change), next_review=following,
                       next_decision=reviews[following][-1]['verdict'], final_review=last,
                       final_sha256=digest(BASE / last / 'answer.json'), request=change)

def grade(scan, records):
    prompts = {p['id']: p for p in scan['prompts']}
    lookup = {(p['at'], p['owner'], p['rule'], p['field']): p['id'] for p in prompts.values()}
    check(len(lookup) == len(prompts), 'duplicate prompts')
    used = defaultdict(list)
    rows, reopens = [], []
    for item in records:
        key, path = item['label'], item['returned']
        source = item['phase'] == 'source'
        ref = path.rsplit('/', 1)[0] if source else path
        authorized = {} if source else scan['scans'][ref]['sources']
        need = LABELS.get(key, '')
        matches, missed = [], []
        if need == 'packet':
            blocked = scan['evidence']['blocked']
            check(path in blocked and ref + '/worker' in blocked and item['next_review'] not in blocked, ref)
            matches = ['dispatch']
        else:
            for label in need.split():
                owner, rule, names = label.split(':')
                owner = 'adyen-' + owner
                for field in names.split(','):
                    where = ref if source or field in ('topic', 'history') else authorized[owner]
                    match = lookup.get((where, owner, rule, field))
                    if not match:
                        missed.append(owner + '/' + field)
                        continue
                    final = (scan['final_topics'][item['owner']] if field in ('topic', 'history')
                             else scan['final_sources'][owner])
                    if (final, owner, rule, field) in lookup:
                        check(rule == 'caption_date' and all(
                            (BASE / 'supplements/webhook-date.txt').read_text().strip() in
                            read(BASE / v / 'input.json')['reason']
                            for v in scan['final_topics'].values() if owner in scan['scans'][v]['sources']),
                            'no combined clearance ' + key)
                    matches.append(match)
                    used[match].append(key)
        status = ('retained' if not matches else 'partial' if missed or key in LIMIT else 'full')
        rows.append(dict(status=status, signals=' '.join(matches), unmatched=' '.join(missed),
                         note=LIMIT.get(key, NOTES.get(key, '')), **item))
    check(set(LABELS) <= {r['label'] for r in rows}, 'unbound labels')
    summary = {}
    for phase, counts in [('source', (34, 37, 58)), ('merge', (13, 19, 44))]:
        selected = [r for r in rows if r['phase'] == phase]
        reports = {r['returned'] for r in selected}
        owners = {r['owner'] for r in selected}
        check((len(owners), len(reports), len(selected)) == counts, phase)
        coverage = [[r['status'] for r in selected if r['returned'] == report] for report in reports]
        summary[phase] = dict(owners=len(owners), returns=len(reports), items=len(selected),
                              fully_flagged=sum(all(x == 'full' for x in group) for group in coverage),
                              any_signal=sum(any(x != 'retained' for x in group) for group in coverage),
                              requests=dict(Counter(r['status'] for r in selected)))
    for entry in scan['reopens']:
        path = entry['source']
        name = path.removeprefix('attempts/adyen-')
        targets = REOPEN[name].split()
        matches = [p for p in entry['prompts'] if prompts[p]['rule'] in targets and p in used]
        final = scan['final_sources'][path.split('/')[1]]
        check(path != final and not any(prompts[p]['rule'] in targets for p in scan['scans'][final]['prompts']), path)
        reopens.append(dict(source=path, receipt=entry['receipt'], rule=' '.join(targets),
                            relevant=' '.join(matches), final=final, final_receipt=scan['scans'][final]['receipt']))
    finals = set(scan['final_sources'].values()) | set(scan['final_topics'].values())
    all_approved = finals | {v['source'] for v in scan['reopens']}
    all_approved.update(q for q in scan['scans'] if q.startswith('merge-review/') and
                        read(BASE / q / 'answer.json')['verdict'] == 'approved')
    summary['reopens_with_signal'] = sum(bool(r['relevant']) for r in reopens)
    summary['prompts'] = dict(total=len(prompts), matched=len(used), unmatched=len(prompts) - len(used),
                              unique_inputs=len({x['at'] for x in prompts.values()}),
                              on_any_approved=sum(p['at'] in all_approved for p in prompts.values()),
                              unmatched_approved=sum(p['at'] in all_approved and p['id'] not in used for p in prompts.values()),
                              on_final=sum(p['at'] in finals for p in prompts.values()),
                              unmatched_final=sum(p['at'] in finals and p['id'] not in used for p in prompts.values()),
                              existing_peer_pairs=len({(p['source'], p['related']) for p in scan['comparisons']}))
    ledger = [dict(id=k, path=v['at'], owner=v['owner'], rule=v['rule'], field=v['field'],
                   matches=' '.join(used.get(k, [])), approved=v['at'] in all_approved, final=v['at'] in finals,
                   evidence=' | '.join(v['evidence']), question=v['question']) for k, v in prompts.items()]
    return summary, rows, reopens, ledger


def lead_time(events, reopens, ledger):
    """Original gap from draft result to first relevant combined proposal. No time saved."""
    ended = {e['order']: e['clock'] for e in events if e['op'] == 'result'}
    sent = {e['order']: e['clock'] for e in events if e['op'] == 'dispatch'}
    proposals = {e['job'][6:] + '/' + str(e['attempt']): e['clock']
                 for e in events if e['op'] == 'merge_ready'}
    hints = {r['id']: r['matches'].split() for r in ledger}
    gaps = []
    for r in reopens:
        where = r['source']
        candidates = {target.rsplit('.', 1)[0] for sig in r['relevant'].split()
                      for target in hints[sig] if target.rsplit('.', 1)[0] in proposals}
        if not candidates:
            continue
        trigger = min(candidates, key=proposals.get)
        at = ended[where + '/worker']
        check(at <= sent[where + '/reviewer'] < ended[where + '/reviewer'] < proposals[trigger], where)
        gaps.append(proposals[trigger] - at)
        r['first_relevant_proposal'] = trigger
        r['seconds_before_proposal'] = round(gaps[-1], 3)
    return dict(reopenings=len(gaps), min_s=min(gaps), median_s=median(gaps), max_s=max(gaps))


def main():
    count = frozen()
    batch = Batch()
    scan = read(HERE / 'scan.json')
    check(batch.run() == scan, 'second scan')
    original = read(HERE / 'initial-scan.json')
    check(digest(HERE / 'initial-scan.json') ==
          '5d7a9a2cc7a3ef39cc6c952e5fabd99a683ef7f095e71c8dea2d4da5b36abcf4' and
          original == dict(control=scan['control'], evidence=scan['evidence'],
                           **batch.semantic(expanded=False)), 'first scan')
    # Only now open review results. The original verifier also checks controls in C76.
    archive = runpy.run_path(str(BASE / 'verify_results.py'))['verify'](False)
    retained = retention(batch, scan)
    items = list(reports(batch, scan))
    initial, prior, first_reopens, first_ledger = grade(original, items)
    result, findings, recalls, ledger = grade(scan, items)
    for row, earlier in zip(findings, prior, strict=True):
        row['first_pass'] = earlier['status']
        row['first_signals'] = earlier['signals']
    for row, earlier in zip(recalls, first_reopens, strict=True):
        row['first_signals'] = earlier['relevant']
    result['draft_to_affected_proposal'] = lead_time(batch.c.events, recalls, ledger)
    write_csv('findings.csv', findings)
    write_csv('reopenings.csv', recalls)
    write_csv('prompts.csv', ledger)
    write_csv('initial-prompts.csv', first_ledger)
    summary = dict(controls=count, retained=retained, original=scan['control'], evidence=scan['evidence'],
                   initial=initial, exploratory=result, baseline_seconds=archive['C77']['elapsed_s'])
    check(frozen() == count, 'end control')
    dump(HERE / 'quality.json', summary)
    print(json.dumps([retained, initial, result], indent=2))


if __name__ == '__main__':
    main()

"""Offline C77 scan. No reviewer verdicts or requested changes used as labels here."""
import argparse
from collections import Counter
from pathlib import Path

from refinements import Expanded, cross_route, passage_supplied
from consistency import Compare, caption_date, fields, missing_history, search
from evidence import BASE, HERE, Corpus, check, digest, dump, frozen, read, sha

INVENTORY = '3d2e211065fbec0985077822a05f0c016a6d361cef04e8fb2a4d48543a17d5d5'


class Batch:
    def __init__(self, calls=None):
        self.c = c = Corpus()
        self.prompts = c.messages(calls) if calls else None
        check(digest(HERE / 'attachments.json') == INVENTORY, 'changed packet inventory')
        self.rows = read(HERE / 'attachments.json')
        self.drafts, self.checks, self.orders, self.proposals = {}, {}, {}, {}
        self.receipts = {}
        self.diff = {}
        for e in c.dispatch.values():
            path = BASE / e['order']
            if e['kind'] == 'worker':
                folder = path.parent
                where = folder.relative_to(BASE).as_posix()
                self.drafts[where] = read(path / 'answer.json')
                self.receipts[where] = digest(folder / 'receipt.json')
                self.orders[where] = read(folder / 'review-input.json')
                self.checks[where] = read(folder / 'precheck.json')
                check(self.orders[where]['receipt_sha256'] == self.receipts[where] and
                      digest(path / 'answer.json') == self.checks[where]['draft'], where)
            elif e['phase'] == 'merge':
                self.proposals[e['order']] = read(path / 'proposal.json')
                self.diff[e['order']] = (path / 'proposed.diff').read_text()
        check(len(self.drafts) == 144 and len(self.proposals) == 45, 'incomplete attempt set')

    def control(self):
        """Retain original prechecks and compare against their original orders."""
        outcomes = Counter()
        for path, item in self.checks.items():
            check(self.orders[path]['precheck'] == item, path)
            outcomes['source_flags'] += len(item['findings'])
            outcomes['mechanical_failures'] += len(item['mechanical'])
            outcomes['drafts'] += 1
        for path, item in self.c.orders.items():
            check(sha(self.diff[path]) == item['diff'] and item['sources'] ==
                  self.proposals[path]['receipts'] and item['reason'] ==
                  self.proposals[path]['reason'], path)
            outcomes['shared_flags'] += len(item['checks'])
            outcomes['proposals'] += 1
        return dict(outcomes)

    def evidence(self):
        if self.prompts is not None:
            check(self.c.inventory(self.prompts) == self.rows, 'unreproducible original attachments')
        blocked = self.c.inspect(self.rows)
        return dict(blocked=blocked, orders=len(self.rows),
                    rendered_captures=sum(len(row['captures']) for row in self.rows.values()),
                    supplemental_orders=sum(1 for order, e in self.c.dispatch.items()
                                            if order not in self.c.orders and
                                            len(self.c.expected[order]) > len(self.c.caps[e['job']])),
                    full_prior_chapters=sum(len(x['history']) for x in self.rows.values()),
                    complete_merge_pairs=sum(len(x['complete']) for x in self.c.orders.values()),
                    selected_merge_entries=sum(len(x['jobs']) - len(x['complete']) for x in self.c.orders.values()))

    def semantic(self, expanded=True):
        """Replay approved receipts at original events. Never borrow a later version."""
        c = self.c
        compare = Expanded(c) if expanded else Compare(c)
        hints, scans, active, revoked, reopenings, placements = [], {}, {}, set(), [], {}
        peers, cached, text_by_draft = [], {}, {}

        def emit(at, hint):
            ident = f'P{len(hints)+1:03}'
            hints.append(dict(id=ident, at=at, **hint))
            scans[at]['prompts'].append(ident)

        for e in c.events:
            op = e['op']
            k = e.get('job')
            if op == 'result' and e['kind'] == 'worker':
                path = e['order'].rsplit('/', 1)[0]
                draft = self.drafts[path]
                scans[path] = dict(receipt=self.receipts[path], prompts=[])
                cached[path] = compare.draft(k, draft)
                text_by_draft[path] = '\n'.join(fields(draft).values())
                for note in cached[path]:
                    emit(path, note)
                for field, value in fields(draft).items():
                    if caption_date(value) and not self.rows[path + '/reviewer']['caption_proof']:
                        emit(path, dict(owner=k, field=field, rule='caption_date',
                                        question='Verify the placement date separately from the raw capture date.',
                                        evidence=[r['target_path'] for r in c.jobs[k]['route_pins']]))
            elif op == 'approved':
                path = f"attempts/{k}/{e['attempt']}"
                check(k not in active and path in scans and self.receipts[path] not in revoked, path)
                active[k] = path
                # A peer's independent review can finish first or last. Re-evaluate both
                # directions when the pair becomes available, tied to both receipts.
                for other, sibling in active.items():
                    if other == k or not set(c.jobs[k]['dependencies']) & set(c.jobs[other]['dependencies']):
                        continue
                    for a, b in ((path, sibling), (sibling, path)):
                        if not scans[a]['prompts']:
                            continue
                        for note in cached[a]:
                            text = text_by_draft[b]
                            match = (note['rule'] == 'booking' and search(r'incoming.{0,70}credit', text)
                                     or note['rule'] == 'duplicate_url' and search(r'two different .?returnUrl', text)
                                     or note['rule'] == 'liability' and search('downgrade', text)
                                     or note['rule'] == 'redirect_actor' and search('instructed you to include userAgent', text))
                            if match and any(c.jobs[b.split('/')[1]]['raw_path'] + ':' in ref or
                                             (note['rule'] == 'redirect_actor' and
                                              'redirect_actor' in compare.rules[b.split('/')[1]]) or
                                             (note['rule'] == 'duplicate_url' and
                                              'duplicate_url' in compare.rules[b.split('/')[1]])
                                             for ref in note['evidence']):
                                peers.append(dict(at=e['clock'], source=a, related=b, rule=note['rule'],
                                                  field=note['field'], bindings=[self.receipts[a], self.receipts[b]]))
            elif op == 'reopen':
                path = active.pop(k)
                revoked.add(self.receipts[path])
                reopenings.append(dict(source=path, clock=e['clock'], receipt=self.receipts[path],
                                       prompts=scans[path]['prompts']))
            elif op == 'merge_ready':
                path = f"merge-review/{k}/{e['attempt']}"
                order = c.orders[path]
                bound = {owner: active[owner] for owner in order['jobs']}
                check({owner: self.receipts[where] for owner, where in bound.items()} == order['sources'], path)
                check(not revoked.intersection(order['sources'].values()), 'stale ' + path)
                proposal = self.proposals[path]
                additions = '\n'.join(line[1:] for line in self.diff[path].splitlines()
                                      if line.startswith('+') and not line.startswith('+++'))
                check(all(line in additions.splitlines() or line in c.contexts[path]['prior'].splitlines()
                          for line in proposal['text'].splitlines() if line), 'diff ' + path)
                scans[path] = dict(diff=order['diff'], sources=bound, prompts=[])
                for owner, where in bound.items():
                    draft = self.drafts[where]
                    values = fields(draft)
                    check(draft['caption'] in additions, 'missing reciprocal caption ' + where)
                    for hint in compare.shared(owner, additions):
                        emit(path, hint)
                    if expanded and (refs := cross_route(c, owner, draft, order, c.contexts[path]['prior'])):
                        emit(path, dict(owner=owner, rule='linked_caption', field='history',
                                        question='Verify the cited historical caption from the other topic.', evidence=refs))
                    if (owner in c.history and owner not in self.rows[path]['history'] and
                            not (expanded and passage_supplied(c, owner, order))):
                        targets = [f for f, text in values.items() if missing_history(text)]
                        if targets or missing_history(additions):
                            emit(path, dict(owner=owner, rule='prior_chapter', field='history',
                                            question='Attach the dated earlier chapter for the historical claim.',
                                            evidence=[c.jobs[owner]['source_target']], targets=targets))
                    if not self.rows[path]['caption_proof'] and any(map(caption_date, values.values())):
                        emit(path, dict(owner=owner, field='history', rule='caption_date',
                                        question='Supply the original caption and its placement date.',
                                        evidence=[r['target_path'] for r in c.jobs[owner]['route_pins']]))
                placements[k] = path
        check(set(scans) == set(self.drafts) | set(self.proposals), 'scan coverage')
        check(len(active) == 90 and len(revoked) == len(reopenings) == 18, 'reopenings')
        check(len(placements) == 24, 'final proposals')
        for path in placements.values():
            check(all(active[k] == v for k, v in scans[path]['sources'].items()), 'stale placement')
        return dict(scans=scans, prompts=hints, reopens=reopenings, comparisons=peers,
                    final_sources=active, final_topics=placements)

    def run(self):
        return dict(control=self.control(), evidence=self.evidence(), **self.semantic())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--calls', type=Path, help='Optional original temporary role prompt directory')
    args = parser.parse_args()
    frozen()
    batch = Batch(args.calls)
    initial = dict(control=batch.control(), evidence=batch.evidence(), **batch.semantic(expanded=False))
    check(initial == read(HERE / 'initial-scan.json'), 'changed first scan')
    result = batch.run()
    dump(HERE / 'scan.json', result)
    print(result['control'], len(result['prompts']), 'pilot prompts', len(result['comparisons']), 'peer checks')

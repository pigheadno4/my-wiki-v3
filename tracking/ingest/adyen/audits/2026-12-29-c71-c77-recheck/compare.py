"""Compare saved outcomes and a second clean audit, ignoring wall time for ranking equality."""
import csv
import hashlib
import json
from pathlib import Path
import sys

NEW = Path(__file__).resolve().parent
OLD = NEW.with_name(NEW.name.removesuffix('-recheck'))


def read(path):
    return json.loads(path.read_bytes())


def rows(p):
    with p.open() as stream:
        return [{k: v for k,v in row.items() if not k.endswith('_ms')} for row in csv.DictReader(stream)]


def check(repeat):
    for name, digest in read(NEW/'control.json').items():
        if hashlib.sha256(Path(name).read_bytes()).hexdigest() != digest:
            raise ValueError(name)
    for p in ['coverage.json','coverage.csv','routes.csv','claim-screen.json','advisories.json',
              'numeric-screen.csv','topics.csv','partial-captures.csv','decision-checks.csv',
              'linked-evidence.json','validator-scoped.txt'] + [
                  prefix+f for prefix in ('','extra-') for f in ('benchmark.json','citations.csv','answer-review.csv')]:
        if (NEW/p).read_bytes() != (repeat/p).read_bytes():
            raise ValueError('Changed result ' + p)
    for prefix in ('','title-','live-'):
        for suffix in ('retrieval.csv','question-search.csv'):
            p = prefix + suffix
            if rows(NEW/p) != rows(repeat/p):
                raise ValueError('Ranking mismatch ' + p)
            if prefix == 'live-' and rows(NEW/p) != rows(NEW/'timed-snapshot'/p):
                raise ValueError('Post-review rank movement ' + p)
    changed = []
    for b in rows(NEW/'live-question-search.csv'):
        old = next(r for r in rows(OLD/'question-search.csv') if r['id'] == b['id'])
        if old['all5'] != b['all5']:
            changed.append([b['id'], old['ranks'], b['ranks']])
    before, after = [read(p/'benchmark.json') for p in (OLD,NEW)]
    report = dict(same_48=OLD.joinpath('questions.json').read_bytes() == NEW.joinpath('questions.json').read_bytes(),
                  reproducible=True, unchanged_live_ranks_after_followup=True, changed_question_top5=changed,
                  strict=[before['strict'],after['strict']], separate=read(NEW/'extra-benchmark.json')['strict'])
    report['reader_seconds'] = {k: [before[k],after[k]] for k in ('wall_seconds','median_batch_s','total_reader_s')}
    report['batches'] = {a['batch']:[a['seconds'],b['seconds']] for a,b in zip(before['batches'],after['batches'],strict=True)}
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    check(Path(sys.argv[1]))

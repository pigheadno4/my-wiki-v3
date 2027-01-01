"""Reproduce the packet manifest from aggregate volume data, with no scoring inputs."""
import csv
import hashlib
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path('scripts').resolve()))
from query_batches import plan, estimate_groups

HERE = Path(__file__).resolve().parent
BASE = HERE.with_name('2026-12-29-c71-c77-recheck')
MAIN = tuple('R'+str(i) for i in range(1, 9))


def read(path):
    return json.loads(path.read_bytes())


def save(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n')


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def require(condition, msg):
    if not condition:
        raise ValueError(msg)


def prepare(out):
    times = {r['batch']: r['seconds'] for r in read(BASE/'benchmark.json')['batches']}
    # Reduce the prior citation ledger to two numbers per question. No semantic fields enter the scheduler.
    seen = defaultdict(dict)
    with (BASE/'citations.csv').open() as f:
        for row in csv.DictReader(f):
            p = Path(row['path'])
            require(sha(p) == row['sha256'], p)
            seen[row['id']][p] = p.stat().st_size
    volume = {b: {k: [len(v), sum(v.values())] for k,v in seen.items() if k[0] == b} for b in times}
    cost = estimate_groups(times, volume)
    assignment = dict(zip(MAIN, plan(cost, len(MAIN)), strict=True))
    payload = {}
    for prefix, n in [('', 48), ('extra-', 6)]:
        name = prefix + 'questions.json'
        require(sha(BASE/name) == sha(HERE/name), name)
        questions = read(HERE/name)
        ids = [r['id'] for r in questions]
        require(len(set(ids)) == len(ids) == n and not set(ids).intersection(payload), name)
        if prefix:
            assignment['J'] = ids
        else:
            require(set(ids) == set(cost), 'missing historical volumes')
        payload.update({q['id']: dict(id=q['id'], question=q['question']) for q in questions})
    require(all(len(v) == 6 for v in assignment.values()), 'incorrect size')
    out.mkdir(exist_ok=True, parents=True)
    packets = out/'packets'
    packets.mkdir(exist_ok=True)
    for key, group in assignment.items():
        save(packets/f'set-{key}.json', [payload[k] for k in group])
    schedule = dict(original_seconds=times, volumes=volume, estimated_seconds=cost, groups=assignment,
                    estimated_totals={g: round(sum(cost[k] for k in assignment[g]), 3) for g in MAIN})
    save(out/'schedule.json', schedule)
    return schedule


if __name__ == '__main__':
    print(prepare(Path(sys.argv[1]))['estimated_totals'])

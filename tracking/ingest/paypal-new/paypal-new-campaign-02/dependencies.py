"""Verify narrowly scoped PayPal peer edits against their original review orders."""
from hashlib import sha256
from pathlib import Path
import json
import sys

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE.parents[3]/'scripts'))
from paypal_ingest_review import PartnerPassage, review_key, reusable, digest, require


def read(p):
    return json.loads(p.read_bytes())


def file_digest(p):
    return sha256(p.read_bytes()).hexdigest()


def projected_keys(previous, current, before, after, decision, recorded):
    """Return the pair of keys only for explicitly confirmed exact line changes."""
    owner = previous['target']
    require(decision['scope_confirmed'] is True, 'whole dependencies')
    require(previous['partition'] == current['partition'], 'changed scope')
    require(previous['policy'] == current['policy'], 'policy drift')
    require(recorded and set(before) == set(after), 'missing partition')
    passages = []
    seen = set()
    for item in recorded:
        peer, number = item['partner'], item['line']
        require((peer, number) not in seen, 'ambiguous change')
        seen.add((peer, number))
        matches = [s for s in previous['partition'] if s['owner'] == peer and s['line'] == number]
        require(len(matches) == 1, 'unpartitioned edit')
        scope = matches[0]
        require(scope['consumer'] == owner and scope['text'] == item['before'] and
                scope['purpose'] == item['purpose'] and item['reason'].strip(), 'wrong scope')
        require(before[peer].splitlines()[number-1] == item['before'] and
                after[peer].splitlines()[number-1] == item['after'], 'different position')
        require(item['before'].split(']]')[0] == item['after'].split(']]')[0] and
                item['after'].count('[[') == item['before'].count('[[') == 1, 'route changed')
        passages.append(PartnerPassage(owner, peer, item['before'], item['after'], item['reason']))
    keys = [review_key(data, docs, scopes=passages, policy=previous['policy'])
            for data, docs in ((previous, before), (current, after))]
    require(reusable(*keys, verdict=decision['verdict'], pending=bool(decision['required_changes']),
                     ownership_verified=True), 'not reusable')
    return keys


def verify_dependencies(b, root, reviews):
    """Every separately owned edit requires its own final review before installation."""
    results = {r['target']: r for r in reviews}
    partitions = read(b/'partitions.json')
    passed = set()
    for n, r in results.items():
        folder = b/'merge-review'/Path(n).stem/Path(r['folder']).name
        prior, answer = read(folder/'input.json'), read(folder/'answer.json')
        require(prior['partition'] == partitions[n] and prior['policy'] ==
                file_digest(b.parents[3]/'scripts/paypal_ingest_review.py'), n)
        if 'scope_proof' not in r:
            require(all(file_digest(root/k)==pin for k,pin in prior['concepts'].items()), n)
            continue
        proof_path = b/'scope'/r['scope_proof']
        require(file_digest(proof_path) == r['proof_sha256'], n)
        proof = read(proof_path)
        require(proof['review'] == r['input_sha256'] and proof['answer']==r['sha256'], n)
        current = proof['current']
        after = {k:(root/k).read_text() for k in current['concepts']}
        before = {k:(b/'scope'/v).read_text() if v!=current['concepts'][k] else after[k]
                  for k,v in prior['concepts'].items()}
        keys = projected_keys(prior, current, before, after, answer, proof['changes'])
        require(keys == proof['keys'], n)
        for edit in proof['changes']:
            peer = edit['partner']
            final = results[peer]
            guard = b/'merge-review'/Path(peer).stem/Path(final['folder']).name
            review, effect = read(guard/'input.json'), read(guard/'answer.json')
            require(final['verdict']==effect['verdict']=='approved' and not effect['required_changes']
                    and review['target']==peer and review['staged']==digest(after[peer])
                    and file_digest(guard/'input.json')==final['input_sha256']
                    and file_digest(guard/'answer.json')==final['sha256']
                    and peer in review['merged_files'] and review['full_source_review'], peer)
            passed.add((n, peer))
    return passed

"""C77 pilot only. Bind the rendered evidence to the independent order, in order."""
from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1] / 'adyen-campaign-77'
ROOT = HERE.parents[4]
CONTROL = 'ad9365d0c58a90f6f7e3019be60f1dacfede87b2e0bb2b91e31bd9b7274180d4'
HEADER = re.compile(r'^1\t<!-- Source URL: (\S+) -->\n2\t<!-- Fetched: ([^ \n]+) -->$', re.M)
DATA = '\nApproved individual contributions, both dated claims, answers, supporting quotes and citations.\n'
SUPPLEMENT = '\nSupplementary numbered captures for this order where applicable\n'


def check(ok, what):
    if not ok:
        raise ValueError(what)


def read(path):
    return json.loads(path.read_bytes())


def dump(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n')


def sha(data):
    return sha256(data.encode() if isinstance(data, str) else data).hexdigest()


def digest(path):
    return sha(path.read_bytes())


def numbered(text):
    return '\n'.join(f'{n}\t{line}' for n, line in enumerate(text.splitlines(), 1))


def frozen():
    path = HERE / 'control-hashes.json'
    check(digest(path) == CONTROL, 'changed C77 file inventory')
    expected = read(path)
    actual = {f.relative_to(BASE).as_posix(): digest(f)
              for f in BASE.rglob('*') if f.is_file() and '__pycache__' not in f.parts}
    check(expected == actual, 'C77 files changed or missing')
    return len(actual)


@dataclass(frozen=True)
class Capture:
    owner: str
    path: str
    url: str
    date: str
    raw_sha: str
    payload: str
    rendered_sha: str

    @classmethod
    def bind(cls, job, version, raw):
        path, pin = job[version + '_path'], job[version + '_sha256']
        url = job['canonical_url']
        date = Path(path).stem
        check(pin == sha(raw), 'capture bytes ' + path)
        check(job['url'] == url + '.md', 'canonical URL ' + url)
        suffix = url.removeprefix('https://docs.adyen.com/')
        check(url.startswith('https://docs.adyen.com/') and
              path == 'raw/adyen/' + ('' if suffix.startswith('api-explorer/') else 'docs/')
              + suffix + '/' + date + '.md', 'path or operation ' + path)
        check(re.fullmatch(r'\d{4}-\d{2}-\d{2}', date), 'capture date ' + path)
        rows = raw.decode().splitlines()
        check(rows[:2] == ['<!-- Source URL: ' + url + '.md -->',
                           '<!-- Fetched: ' + date + ' -->'], 'identity ' + path)
        body = numbered(raw.decode())
        return cls(job['job_id'], path, url, date, pin, body, sha(body))

    def token(self):
        return [self.owner, self.path, self.raw_sha, self.rendered_sha]


def render_index(prompt, by_header):
    """Check the actual numbered bodies and immediately preceding locators.

    The known-good hash of the whole dispatch is checked independently at load.
    Archive only small fingerprints, never prompts, scripts or credentials.
    """
    result = []
    for match in HEADER.finditer(prompt):
        url, date = match.groups()
        key = (url.removesuffix('.md'), date)
        check(key in by_header, 'unregistered capture ' + url)
        cap = by_header[key]
        start = match.start()
        boundary = start + len(cap.payload)
        label = prompt[prompt.rfind('\n', 0, start - 1) + 1:start - 1]
        label = label.removeprefix('Complete earlier capture ').removeprefix('Complete current capture ')
        check(label in (cap.path, cap.url), 'mislabelled ' + cap.path)
        check(prompt[boundary:boundary + 1] in ('', '\n') and
              not re.match(r'\n\d+\t', prompt[boundary:boundary + 10]) and
              sha(prompt[start:boundary]) == cap.rendered_sha, 'numbered bytes ' + cap.path)
        result.append(cap.token())
    return result


def mismatches(expected, seen):
    tokens = [c.token() for c in expected]
    if seen == tokens:
        return []
    left = Counter(map(tuple, tokens))
    right = Counter(map(tuple, seen))
    issues = []
    for name, diff in [('missing', left - right), ('unexpected', right - left)]:
        for item in diff.elements():
            issues.append([name, item[1]])
    return issues or [['order', 'wrong sequence']]


def requested(job, reopened, jobs):
    """Supplement contracts for the two existing cross-reference orders.

    A reopening activates the order. It persists through corrections. Do not
    derive the desired second operation from the attachments or replacement.
    """
    key = job['job_id']
    if key not in reopened:
        return []
    url = job['canonical_url']
    if url.endswith(('/transfers/latest/post/transfers', '/post/balancePlatform.transfer.created')):
        suffixes = ['/transfer-webhooks/latest/post/balancePlatform.transfer.updated']
    elif url.endswith('/online-payments/authentication'):
        suffixes = ['/authentication/google-secure-payment-authentication',
                    '/authentication/scheme-passkeys']
    else:
        return []
    result = []
    for suffix in suffixes:
        related, = [k for k, j in jobs.items() if j['canonical_url'].endswith(suffix)]
        check(related != key and set(job['dependencies']) & set(jobs[related]['dependencies']),
              'independent supplemental owner')
        result.append(related)
    return result


def merge_evidence(text, order, ctx):
    """Bind selective evidence too, including partial excerpts and old prose."""
    body, numbered_part = text.split(DATA)[1].split(SUPPLEMENT)
    supplement = numbered_part.split('\nThis is a separate shared-page review')[0]
    check(sha(body) == order['evidence'] and sha(supplement) == ctx['related']['supplement_sha256'],
          'evidence or selective supplement')
    prior = text.split('\nOriginal topic with prose and relevant routes. Unrelated catalog rows omitted.\n')[1]
    prior, diff = prior.split('\nProposed unified diff\n')
    diff, deps = diff.split('\nEarlier passages for cross-checking. Other guides retain distinct time and operation scopes.\n')
    deps = deps.split(DATA)[0]
    check(sha(diff) == order['diff'] and sha(prior) == order['earlier'] and
          sha(deps) == order['dependencies'] and json.loads(deps) == ctx['related'] and
          ctx['prior'] == prior and json.loads(text.split('\nTrusted order\n')[1].split(
              '\nOriginal topic with prose and relevant routes.')[0]) == order, 'combined packet')
    data = json.loads(body)
    check([v['id'] for v in data] == order['jobs'], 'wrong contribution order')
    return data


class Corpus:
    def __init__(self):
        self.jobs = {j['job_id']: j for j in read(BASE / 'manifest.json')['jobs']}
        self.events = sorted(map(json.loads, (BASE / 'events.jsonl').read_text().splitlines()),
                             key=lambda e: e['clock'])
        self.history = read(HERE / 'history.json')
        self.raw, self.caps, self.by_header = {}, {}, {}
        proof = (BASE / 'supplements/webhook-date.txt').read_text().strip()
        self.proof = proof
        for key, j in self.jobs.items():
            check((sha(self.history[key]) if key in self.history else None) ==
                  (j['source_sha256'] or None), key + ' chapter')
            self.raw[key] = {}
            self.caps[key] = []
            for version in ('previous', 'raw'):
                if not j[version + '_path']:
                    continue
                raw = (ROOT / j[version + '_path']).read_bytes()
                cap = Capture.bind(j, version, raw)
                check((cap.url, cap.date) not in self.by_header, 'duplicate raw owner')
                self.raw[key][version] = raw.decode()
                self.caps[key].append(cap)
                self.by_header[cap.url, cap.date] = cap
            check(len(self.caps[key]) == 1 + (key in self.history) and
                  self.caps[key][0].date <= self.caps[key][-1].date, key)
        self.dispatch = {}
        self.expected = {}
        self.orders = {}
        self.contexts = {}
        self.priors = {k: numbered(t) for k, t in self.history.items()}
        opened = set()
        for e in self.events:
            if e['op'] == 'reopen':
                opened.add(e['job'])
            if e['op'] != 'dispatch':
                continue
            where = e['order']
            self.dispatch[where] = e
            if e['phase'] == 'merge':
                f = BASE / where
                order = self.orders[where] = read(f / 'input.json')
                self.contexts[where] = read(f / 'context.json')
                owners = []
                complete = {}
                for k in order['jobs']:
                    slug = Path(self.jobs[k]['source_target']).stem
                    if slug in order['complete']:
                        owners.append(k)
                        complete[slug] = sha('\n'.join(x.path + '\n' + x.payload for x in self.caps[k]))
                check(complete == order['complete'], 'wrong complete pair digest in ' + where)
            else:
                owners = [e['job']] + requested(self.jobs[e['job']], opened, self.jobs)
            self.expected[where] = [c for k in owners for c in self.caps[k]]

    def inventory(self, prompts):
        rows = {}
        for where, text in prompts.items():
            e = self.dispatch[where]
            versions = render_index(text, self.by_header)
            if where in self.orders:
                order = self.orders[where]
                merge_evidence(text, order, self.contexts[where])
                prior = [k for k in order['jobs'] if k in self.priors and
                         (self.priors[k] in order['reason'] or self.history[k].strip() in order['reason'])]
                placed = self.proof in order['reason']
            else:
                k = e['job']
                prior = [k] if k in self.priors and self.priors[k] in text else []
                placed = self.proof in text
            rows[where] = dict(prompt=e['prompt_sha256'], captures=versions, history=prior,
                               caption_proof=placed)
        return rows

    def inspect(self, rows):
        check(rows.keys() == self.dispatch.keys(), 'dispatch coverage')
        blocked = {}
        for where, e in self.dispatch.items():
            row = rows[where]
            check(row['prompt'] == e['prompt_sha256'], 'wrong dispatch binding')
            issues = mismatches(self.expected[where], row['captures'])
            if where not in self.orders and e['job'] in self.history and row['history'] != [e['job']]:
                issues.append(['missing prior chapter', e['job']])
            if issues:
                blocked[where] = issues
        return blocked

    def messages(self, root):
        prompts = {where: (root / where / 'prompt.txt').read_bytes() for where in self.dispatch}
        for where, body in prompts.items():
            check(sha(body) == self.dispatch[where]['prompt_sha256'], where + ' prompt bytes')
        return {k: body.decode() for k, body in prompts.items()}

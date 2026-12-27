"""B47 regression probes on uncorrected text. No verdicts or repairs are inputs."""
import re
from pathlib import Path

HISTORY = '## September 16, 2026 snapshot\n\n'
C = 'wiki/concepts/braintree-'
SECURE, ANDROID, IOS, FORWARD, METHODS, PLATFORM = [
    C + k + '.md' for k in ('3d-secure', 'android-sdk', 'ios-sdk', 'forward-api',
                            'payment-methods', 'payment-platform')]
FRAUD = 'raw/braintree/articles/guides/fraud-tools/3d-secure-2026-09-16.md'
OWNER = 'wiki/sources/braintree/source-braintree-fraud-tools-3d-secure.md'
RELEASE = 'raw/github/braintree/braintree_android/releases/braintree-android/5.33.0/2026-10-04/'
NOTES = RELEASE + 'release-notes.md'
META = RELEASE + 'manifest.json'


def line(text, pattern):
    return next((i for i, row in enumerate(text.splitlines(), 1)
                 if re.search(pattern, row, re.I)), 0)


def restore_previous(job, text):
    """Undo only B47's mechanical wrapper, before comparing the full prior hash."""
    head = text.split('## Overview\n')[0].replace('date_updated: 2026-12-27\n', '', 1)
    head = head.replace('  - "' + job['raw_path'][4:] + '"\n', '', 1)
    history, links = text.split(HISTORY)[1].split('## Raw Sources\n\n')
    return (head + '## Overview\n\n' + re.sub('^### ', '## ', history, flags=re.M)
            + '## Raw Sources\n\n' + links.split('\n', 1)[1])


def inherited(page, old, new):
    """Check historical claims and the governing sections in both dated guides."""
    body = page.split(HISTORY)[1].split('## Raw Sources')[0]
    flags = {}
    liability = line(body, r'liability-shift signal authenticates the cardholder')
    repeated = line(body, r'liabilityShifted = true. as successful 3DS authentication')
    fallback = line(body, r'sale-time exemption.*and unmet exemption conditions fall back')
    evidence = []
    for raw in (old, new):
        case = line(raw, r'liabilityShifted.*also be true if the issuing bank does not support')
        sale = line(raw, r'^#### Requesting an exemption during Transaction.sale')
        auth = line(raw, r'^#### Requesting an exemption during 3D Secure')
        verify = line(raw, r'requestedExemptionType option in the verifyCard')
        retry = line(raw, r'conditions have not been met.*standard 3D Secure authentication')
        if case and 0 < sale < auth < verify < retry:
            evidence.append([case, sale, auth, verify, retry])
    if (liability or repeated or fallback) and len(evidence) == 2:
        flags['3ds-scope'] = dict(history_lines=[i for i in (liability, repeated, fallback) if i],
                                  previous=evidence[0], current=evidence[1])
    exclusive = line(body, r'sandbox-only debug behavior')
    directions = [line(raw, r'In sandbox, set .debug_transformations') for raw in (old, new)]
    excludes = r'only (?:in|available in) (?:the )?sandbox|sandbox.only|not available in production'
    if exclusive and all(directions) and not any(
            re.search(excludes, raw.split('## Debug Transformations')[-1].split('\n## ')[0], re.I)
            for raw in (old, new)):
        flags['debug-scope'] = dict(history_lines=[exclusive], previous=directions[:1],
                                    current=directions[1:])
    return flags


def route(changes, flags):
    """Conservative interpretation of the saved free-text first reviews for this fixture."""
    if not changes:
        return 'accepted' if not flags else 'investigate'
    history = [bool(re.search(r'\bSeptember (?:16, 2026 )?(?:snapshot|warning|SCA|key|mutual)', s))
               for s in changes]
    if (flags and all(history) and all(s.startswith('In the September ') for s in changes)
            and not any(re.search(r'(?:current|December) (?:overview|caption|draft)|shared (?:route|caption)', s)
                        for s in changes)):
        return 'history'
    return 'mixed_or_uncertain' if any(history) or flags else 'worker'


def merge(jobs, docs):
    """Match the two sides of each known comparison across the 45 approved contributions."""
    current = {j['raw_path']: docs.get(j['raw_path'], '') for j in jobs}
    source = {j['raw_path']: j for j in jobs}
    flags = {}

    def flag(key, target, raw, support):
        if not all(support.values()):
            return
        positions = sorted(source[p]['position'] for p in raw)
        flags[key] = dict(target=target, positions=positions, lines=support)

    # Older compatibility must still have an actual dated factual owner.
    for path, text in current.items():
        cutoff = line(text, 'no longer supports.*Secure Remote Commerce.*January 20, 2026.*not supported')
        if cutoff:
            old = source[path]['previous_path']
            flag('src-cutoff', SECURE, [path], {
                path: cutoff, old: line(docs.get(old, ''), r'SRC transactions are compatible.*3D Secure'),
                FRAUD: line(docs.get(FRAUD, ''), 'only compatible.*Secure Remote Commerce'),
                OWNER: line(docs.get(OWNER, ''), re.escape(FRAUD[4:])),
                SECURE: line(docs.get(SECURE, ''), r'guide limits compatibility.*Secure Remote Commerce')})

        minimum = re.search(r'Android SDK (\d+\.\d+\.\d+) or higher, the first release that includes ui-components', text)
        release = re.search(r'braintree-android@(\d+\.\d+\.\d+). adds a Compose', docs.get(ANDROID, ''))
        version = lambda v: tuple(map(int, v.split('.')))
        if minimum and release and version(minimum[1]) < version(release[1]):
            flag('compose-minimum', ANDROID, [path], {
                path: line(text, 'first release that includes ui-components'),
                ANDROID: line(docs.get(ANDROID, ''), r'Compose, SDK [\d.]+\+ prerequisites'),
                NOTES: line(docs.get(NOTES, ''), 'Add Compose .CardFields. support'),
                META: line(docs.get(META, ''), re.escape('"version":"' + release[1] + '"'))})

    # Both guides must govern the same dated iOS v7 initializer.
    ios = {k: v for k, v in current.items() if '/ios/v7-' in k}
    for k, v in ios.items():
        api = line(v, r'BTPayPalMessagingView\(apiClient:')
        if api and 'Create a BTAPIClient' in v:
            for p, t in ios.items():
                if k != p and 'internalizes the creation' in t:
                    flag('ios-initializer', IOS, [k, p], {
                        k: api, p: line(t, r'BTPayPalMessagingView\(authorization:'),
                        IOS: line(docs.get(IOS, ''), re.escape(Path(source[k]['source_target']).stem))})

    # Parse the network header and authorization row together. Exclude unsupported columns.
    for k, text in current.items():
        if '/forward-api/' not in k:
            continue
        h = line(text, r'^\|  \| Visa TPAN')
        row = line(text, 'Supports cryptogram-based authorizations')
        if not (0 < h < row):
            continue
        cells = lambda i: [s.strip() for s in text.splitlines()[i-1].split('|')[2:-1]]
        names, values = cells(h), cells(row)
        eligible = [n.removesuffix(' TPAN') for n, v in zip(names, values) if v.startswith('Yes')]
        if len(names) != len(values) or not set(eligible) - {'Visa'}:
            continue
        for p, other in current.items():
            if '/forward-api/' in p and line(other, 'only Visa cards are eligible for cryptograms'):
                flag('cryptogram', FORWARD, [k, p], {
                    k: row, p: line(other, 'only Visa cards are eligible for cryptograms'),
                    FORWARD: line(docs.get(FORWARD, ''), re.escape(Path(source[p]['source_target']).stem))})
                if 'cryptogram' in flags:
                    flags['cryptogram'].update(header=h, eligible=eligible)
    return flags

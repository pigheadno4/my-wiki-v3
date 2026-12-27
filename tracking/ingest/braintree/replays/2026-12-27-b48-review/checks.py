"""B48 regression probes. Inputs are ungraded guide text, candidate pages and routes."""
from pathlib import Path
import re


def locate(text, pattern):
    return next((i for i, s in enumerate(text.splitlines(), 1) if re.search(pattern, s, re.I)), 0)


def single(paths, fragment):
    matches = [p for p in paths if fragment in p]
    if len(matches) != 1:
        raise ValueError(f'Expected one evidence path for {fragment}, found {len(matches)}')
    return matches[0]


def schedules(jobs, docs):
    """Find repeated notices from body text, including non-Drop-in guides."""
    pairs = {}
    for j in jobs:
        raw = j['raw_path']
        d = docs[raw]
        if not re.search(r'Drop-in SDK will (?:be|become)', d, re.I):
            continue
        sdk = j['variant'].split('/')[0]
        platform = {'javascript': 'web', 'ios': 'ios', 'android': 'android'}[sdk]
        repo = f'braintree-{platform}-drop-in'
        readme = single(docs, f'raw/github/braintree/{repo}/snapshots/')
        owner = single(docs, f'github/source-github-{repo}.md')
        if readme not in docs[owner] or not readme.endswith('/files/README.md'):
            raise ValueError(f'Unverified README owner for {raw}')
        def dates(path):
            matches = {}
            for i, row in enumerate(docs[path].splitlines(), 1):
                m = re.search(r'([A-Z][a-z]+ \d+, 20\d\d).*?(deprecated|unsupported)', row)
                if m:
                    name = m[2]
                    if name in matches:
                        raise ValueError(f'Ambiguous lifecycle dates in {path}')
                    matches[name] = [m[1], i]
            if set(matches) != {'deprecated', 'unsupported'}:
                raise ValueError(f'Missing lifecycle dates in {path}')
            return matches
        website, repository = dates(raw), dates(readme)
        if any(website[k][0] != repository[k][0] for k in website):
            pairs[j['position']] = dict(website=raw, readme=readme, owner=owner,
                                        website_dates=website, repo_dates=repository)
    return pairs


def scan(jobs, docs, rows):
    """Case-specific tests for competing evidence AND unqualified retained wording.

    No review responses, correction list, query grades, job numbers or event times
    select the signals. A match is a review question, never an automatic ruling.
    """
    by_raw = {j['raw_path']: j for j in jobs}
    evidence = [p for p in docs if p.startswith('raw/braintree/')]
    found = {}

    def guide(fragment):
        return single(evidence, fragment)

    def flag(key, j, raw_tests, source_test=None, row_test=None, partner=None):
        raw = {p: [locate(docs[p], rx) for rx in tests] for p, tests in raw_tests.items()}
        if any(not all(lines) for lines in raw.values()):
            return
        pos = j['position']
        src = j['source_target']
        target = next(iter(j['concepts']))
        cited = {}
        if source_test:
            cited[src] = locate(docs[src], source_test)
        if row_test:
            if not re.search(row_test, rows[pos], re.I):
                return
            cited[target] = locate(docs[target], re.escape(rows[pos]))
        if partner:
            cited[partner[0]] = locate(docs[partner[0]], partner[1])
        if not all(cited.values()):
            return
        if key in found:
            raise ValueError('Ambiguous affected claim '+key)
        found[key] = dict(position=pos, group=target, source=src, claims=cited,
                          evidence=raw, participants=sorted(by_raw[p]['position']
                                                         for p in raw if p in by_raw))

    for path, j in by_raw.items():
        src = docs[j['source_target']]
        caption = rows[j['position']]
        topic = next(iter(j['concepts']))
        if '/drop-in/overview/android/' in path:
            setup = guide('/start/hello-client/android/'+j['variant'].split('/')[1]+'-')
            if not ('does not support Drop-in UI' in src and 'excludes Drop-in UI' in caption):
                flag('android-compatibility', j, {
                    path: [r'slug: .*/drop-in/overview/android/v\d+', r'payment method nonce'],
                    setup: [r'Android v\d+ SDK does not support the Drop-In UI.*Android v\d+ SDK docs']},
                    r'Android v\d+ guide describes Drop-in', r'Android v\d+ Drop-in overview')
        if '/3d-secure/step-by-step-integration/android/' in path:
            candidates = sorted(p for p in evidence if '/3d-secure/advanced-options/'+j['variant']+'-' in p)
            if len(candidates) != 2:
                raise ValueError('Incomplete 3DS version pair')
            old, recent = candidates
            notice = [r'Starting .*Drop-in SDK.*deprecated', r'Starting .*Drop-in SDK.*unsupported']
            def schedule(p):
                return re.findall(r'Starting (\w+ \d+, \d{4}).*Drop-in SDK.*(?:deprecated|unsupported)', docs[p])
            if (len(schedule(old)) == len(schedule(path)) == 2 and schedule(path) != schedule(old)
                    and not schedule(recent) and not all(d in src for d in schedule(old))):
                flag('android-3ds-dates', j, {
                    path: notice, old: [r'Drop-in UI with Google Pay', *notice],
                    recent: [r'Verify Google Pay card using 3DS', r'Custom UI with Google Pay']},
                    r'Drop-in deprecation began.*Support ends')
        if '/paypal/client-side/javascript/' in path and 'Pay Later guidance conflicts' not in src:
            vault = guide('/paypal/vault/'+j['variant']+'-')
            flag('pay-later-flow', j, {
                path: [r'combination of features and Pay Later.*Use.*Vaulted Payments'],
                vault: [r'Vault flow does not support Pay Later.*Checkout with Vault']},
                r'Pay Later requires transaction eligibility')
        if '/paypal/features/app-switch/' in path:
            beta = guide('/paypal/app-switch/ios/v7-')
            if j['variant'].startswith('javascript/') and not all(
                    'listed the JavaScript SDK' in page for page in [src, docs[topic]]):
                flag('app-switch-availability', j, {
                    path: [r'JavaScript SDK \(web\) integrations are not supported'],
                    beta: [r'available across JavaScript SDK.*One-time Payments and Vaulted Payments']},
                    r'App Switch is unsupported for JavaScript SDK',
                    partner=(topic, r'JavaScript v3 SDK guide excludes web SDK integrations'))
            if j['variant'] == 'ios/v7' and 'requires '+chr(96)+'userAuthenticationEmail' not in src:
                flag('ios-app-switch', j, {
                    path: [r'<string>paypal-app-switch-checkout.*iOS v6', r'<string>paypal<.*iOS v7',
                           r'Although optional, providing the buyer.*email'],
                    beta: [r'<string>paypal-app-switch-checkout<', r'userAuthenticationEmail.*required']},
                    r'allowlist uses .*paypal.*v7.*paypal-app-switch-checkout.*v6')
        if '/paypal-order/overview/android/' in path:
            other = guide('/paypal-order/client-side/javascript/')
            version = r'introduced in Android (v\d+)'
            a, b = [re.search(version, docs[p]) for p in (path, other)]
            if a and b and a[1] != b[1] and not all('Android '+v in src for v in (a[1], b[1])):
                flag('order-android-version', j, {path: [version], other: [version]},
                     r'introduced in Android v\d+')
        if '/graphql/integration_guides/paypal/transaction-management-' in path:
            other = guide('/graphql/integration_guides/paypal/vaulted-payments-')
            if 'chargePayPalAccount' not in caption:
                flag('settlement-mutation', j, {
                    path: [r'captured and settled immediately.*successful.*chargePayPalAccount'],
                    other: [r'chargePaymentMethod\(input:', r'"status": "SETTLING"']},
                    row_test=r'immediate capture and settlement on successful charges')
        if '/paypal-order/overview/javascript/' in path:
            node = guide('/paypal-order/additional-options/node-')
            flag('order-vault-scope', j, {
                path: [r'only with the Checkout flow.*not available with the Vault flow'],
                node: [r'customer in your Vault.*create a new customer', r'gateway.customer.create',
                       r'customer already exists in your Vault.*add a new payment method', r'gateway.customer.update']},
                r'Vault is unsupported', r', Vault exclusion,')
    return found

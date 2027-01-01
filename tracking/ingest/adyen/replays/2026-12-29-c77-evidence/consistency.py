"""Advisory comparison prompts, scoped to relevant dated evidence. No decisions."""
import json
import re


FIELDS = ('overview', 'details', 'change', 'caption', 'answer1', 'answer2')


def fields(draft):
    return dict(zip(FIELDS, [draft[x] for x in FIELDS[:4]] + draft['answers'], strict=True))


def search(pattern, text):
    return re.search(pattern, text, re.I | re.S)


def loc(text, pattern):
    return [n for n, s in enumerate(text.splitlines(), 1) if re.search(pattern, s, re.I)]


def repeated_redirect(text):
    """Compare duplicate keys inside one JSON object, never separate examples."""
    lines = text.splitlines()
    start = None
    for n, line in enumerate(lines):
        if not line.strip().startswith('```'):
            continue
        if start is None:
            start = n + 1
            continue
        code = '\n'.join(lines[start:n])
        start_line, start = start, None
        first, last = code.find('{'), code.rfind('}')
        if first == -1 or last <= first:
            continue
        conflicts = []

        def inspect(pairs):
            urls = [v for k, v in pairs if k == 'returnUrl' and isinstance(v, str)]
            if len(set(urls)) > 1:
                conflicts.append(urls)
            return dict(pairs)
        try:
            json.loads(code[first:last + 1], object_pairs_hook=inspect)
        except ValueError:
            continue
        if conflicts:
            return [start_line + v for v in loc(code, r'"returnUrl"\s*:')]
    return []


def booking_evidence(text):
    """Both outer booked events must exhibit the opposing directions and balances."""
    status = loc(text, r'\| *- status .*example:.*booked.*deduct')
    anchors = status[:1]
    if not status:
        return []
    lines = text.splitlines()
    for title, kind, flow, sign in [('payout-booked', 'bank', 'outgoing', -1),
                                    ('internal-booked', 'internal', 'incoming', 1)]:
        starts = loc(text, r'^### ' + title + r'\s*$')
        if len(starts) != 1:
            return []
        n = starts[0]
        try:
            opening = next(i for i in range(n, len(lines)) if lines[i].startswith('```'))
            end = lines.index('```', opening + 1)
            if any(line.startswith('#') for line in lines[n:opening]):
                return []
            example = json.loads('\n'.join(lines[opening+1:end]))
            data = example['data']
            if (example['type'] != 'balancePlatform.transfer.updated' or
                    (data['category'], data['direction'], data['status']) != (kind, flow, 'booked') or
                    sign * data['balances'][0]['balance'] <= 0):
                return []
        except (KeyError, TypeError, ValueError, IndexError, StopIteration):
            return []
        anchors.append(f'{n}-{end + 1}')
    return anchors


def missing_history(text):
    return search(r'\b(?:prior|earlier|previous|former|old|October|November|2026-\d\d-\d\d)'
                  r'[^.\n]{0,48}(?:wiki|chapter|summary|caption)|\bwiki.{0,14}previously', text)


def caption_date(text):
    return search(r'(?:October 31|2026-10-31)[^.\n]{0,50}Webhooks (?:concept )?caption', text)


class Compare:
    def __init__(self, c):
        self.c = c
        self.references = {}
        self.rules = {k: {} for k in c.jobs}

        def cite(k, version, lines):
            return c.jobs[k][version + '_path'] + ':' + ','.join(map(str, lines))

        def share(k, other):
            return set(c.jobs[k]['dependencies']) & set(c.jobs[other]['dependencies'])

        def sources(suffix):
            return [k for k, j in c.jobs.items() if j['canonical_url'].endswith(suffix)]

        updates = sources('/transfer-webhooks/latest/post/balancePlatform.transfer.updated')
        booking = []
        if len(updates) == 1:
            peer, = updates
            for version in ('previous', 'raw'):
                lines = booking_evidence(c.raw[peer].get(version, ''))
                if lines:
                    booking.append(cite(peer, version, lines))
        methods = sources('/authentication/google-secure-payment-authentication') + sources(
            '/authentication/scheme-passkeys')
        redirects = {}
        for k, job in c.jobs.items():
            rules = self.rules[k]
            raw = c.raw[k]['raw']
            old = c.raw[k].get('previous', '')
            history = c.history.get(k, '')
            url = job['canonical_url']
            if len(booking) == 2 and share(k, updates[0]):
                definition = loc(raw, r'example:.*booked.*deduct')
                if definition and url.endswith(('/transfers/latest/post/transfers',
                                               '/post/balancePlatform.transfer.created')):
                    rules['booking'] = [cite(k, 'raw', definition), *booking]
                if k == updates[0]:
                    scope = loc(history, r'bank payout.s .*booked.*deduction')
                    if scope:
                        rules['history_scope'] = [job['source_target'] + ':' + str(scope[0]), *booking]
            if url.endswith('/online-payments/authentication') and len(methods) == 2:
                if all(share(k, x) and loc(c.raw[x]['raw'], 'downgrade.*liability') for x in methods):
                    rules['liability'] = [cite(x, 'raw', loc(c.raw[x]['raw'], 'downgrade.*liability'))
                                          for x in methods]
            if 'returnUrl' in raw:
                refs = repeated_redirect(raw)
                if refs:
                    redirects[k] = cite(k, 'raw', refs)
            mobile = loc(old, r'mobile app integrations, include .*userAgent.*acceptHeader.*routed to')
            if mobile:
                rules['redirect_actor'] = [cite(k, 'previous', mobile)]
                if loc(history, r'browser information for web 3DS'):
                    rules['request_stage'] = [job['source_target'] + ':' + str(
                        loc(history, r'browser information for web 3DS')[0]), cite(k, 'previous', mobile)]
            for name, anchor in [
                ('asset_model', r'only if .*type.*logo.*every other screen'),
                ('payout_window', 'typically become available to the cardholder within 30 minutes'),
                ('local_bank', 'account holders who pay out to smaller, local banks'),
                ('cancel_actor', r'dateOfCancellation.*cancelled by the cardholder'),
                ('component_version', r'Advanced flow .*React Native Components.*v2\.11\.0'),
                ('mid_literal', r'<internal>'),
                ('optional_bin', r'Optional.*Acquirer BIN'),
            ]:
                rows = loc(raw, anchor)
                if rows:
                    rules[name] = [cite(k, 'raw', rows)]
            if 'OriginalPOITransaction' in history and 'AcquirerID' in history:
                parents = loc(history, r'Optional .*OriginalPOITransaction')
                if parents and not any('AcquirerID' in history.splitlines()[i-1] for i in parents):
                    rules['nested'] = [job['source_target'] + ':' + str(parents[0])]
        for k, ref in redirects.items():
            siblings = [v for other, v in redirects.items() if other != k and share(k, other)
                        and c.jobs[k]['canonical_url'].rsplit('/', 1)[0] ==
                        c.jobs[other]['canonical_url'].rsplit('/', 1)[0]]
            if siblings:
                self.rules[k]['duplicate_url'] = [ref, siblings[0]]

    def draft(self, key, draft):
        rules = self.rules[key]
        parts = fields(draft)
        flags = []

        def emit(rule, field, question):
            flags.append(dict(rule=rule, owner=key, field=field, question=question,
                              evidence=rules[rule]))

        for field, text in parts.items():
            if 'booking' in rules:
                if (search(r'booked.{0,80}deduct|deduct.{0,65}\bbooked', text)
                        and not search(r'\boutgoing\b|bank payout|incoming.{0,55}credit', text)):
                    emit('booking', field, 'Does the deduction example apply to the incoming internal credit?')
                if (field == 'answer2' and search(r'booked.{0,80}deduct', parts['change'])
                        and not search(r'(?:incoming|internal).{0,90}credit', text)):
                    emit('booking', field, 'Carry the chapter’s dated booking correction into the comparison answer.')
            if ('history_scope' in rules and search(r'(?:general description of booked|'
                    r'overstated booking as a general deduction)', text)):
                emit('history_scope', field, 'Compare the old status examples and bank-only conclusion with the separate creation chapter.')
            if ('liability' in rules and search('liability', text) and not search('downgrade', text)):
                emit('liability', field, 'Check the two method guides on downgrade during authorization and distinguish the overview.')
            if 'redirect_actor' in rules and search(r'mobile apps? to (?:supply|include)', text):
                emit('redirect_actor', field, 'Who must include the two fields, and under what routing condition?')
            if ('request_stage' in rules and search(r'wiki.*(?:web requirement|browser information as a web)', text)
                    and not search(r'(?:distinguish|specify|identify).{0,30}stage', text)):
                emit('request_stage', field, 'Did the old wiki assign a stage or just describe a general requirement?')
            if 'local_bank' in rules and search('receiving payouts at smaller', text):
                emit('local_bank', field, 'Check who pays out to the local bank.')
            if 'asset_model' in rules and field == 'caption' and search('Android model', text):
                emit('asset_model', field, 'Does the selector allow model All for logo? Name the actual selector keys.')
            if 'cancel_actor' in rules and any(
                    search(r'dateOfCancellation.{0,120}cancelled', sentence)
                    and not search(r'cardholder (?:has )?cancelled|cancelled by the cardholder', sentence)
                    for sentence in re.split(r'(?<=\.)\s+', text)):
                emit('cancel_actor', field, 'Identify who cancelled and who charged in this trigger.')
            if 'component_version' in rules and search(r'Advanced (?:integration )?flow v\d', text):
                emit('component_version', field, 'Does the minimum version qualify the component or the flow?')
            if 'payout_window' in rules and search('30 minutes is a typical', text):
                emit('payout_window', field, 'Preserve the within qualifier on the typical window, separate from the disclaimer.')
            if 'mid_literal' in rules and search(r'(?<!`)<internal>(?!`)', text):
                emit('mid_literal', field, 'Will this literal be visible as text when rendered?')
            if 'nested' in rules and search('wiki.*described their optionality', text):
                emit('nested', field, 'Did the prior summary cover a parent only or the nested response field too?')
        if ('duplicate_url' in rules and
                not search(r'(?:two|different|duplicate|repeated|twice|repeats)\b[^.\n]{0,28}returnUrl|'
                           r'returnUrl[^.\n]{0,24}(?:twice|two|different|both an? )', parts['change'] + '\n' + parts['details'])):
            emit('duplicate_url', 'chapter', 'Check both returnUrl values inside this one Sessions request. Is precedence established?')
        return flags

    def shared(self, key, text):
        hints = []
        if 'optional_bin' in self.rules[key] and search(r'(?:^|\. )Add Acquirer BIN through', text):
            hints.append(dict(owner=key, rule='optional_bin', field='topic',
                              question='Is adding Acquirer BIN optional and before generation?',
                              evidence=self.rules[key]['optional_bin']))
        return hints

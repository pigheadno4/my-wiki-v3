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


MONTH = (r'(?:January|February|March|April|May|June|July|August|September|October|November|December)')


def missing_history(text):
    return search(r'\b(?:prior|earlier|previous|former|old|' + MONTH + r'|20\d\d-\d\d-\d\d)'
                  r'[^.\n]{0,48}(?:wiki|chapter|summary|caption)|\bwiki.{0,14}previously', text)


def caption_date(text):
    return search(r'(?:' + MONTH + r' \d{1,2}|20\d\d-\d\d-\d\d)[^.\n]{0,50}Webhooks (?:concept )?caption', text)


class _Checks:
    def __init__(self, c):
        self.c = c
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
                ('component_version', r'Advanced flow .*React Native Components.*v\d+\.\d+'),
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


def passage_supplied(c, owner, order):
    old = c.history[owner].splitlines()
    relevant = [line for line in old if '`booked`' in line and ('deduct' in line or 'deducted' in line)]
    return (bool(relevant) and c.jobs[owner]['source_sha256'] in order['reason'] and
            all(line in order['reason'] for line in relevant))


def cross_route(c, owner, draft, order, prior):
    """Ask for the other concept's literal caption if its wording is being corrected."""
    if not search(r'webhooks? (?:concept )?(?:entry|caption)', draft['change']):
        return []
    return [pin['target_path'] + ':' + str(pin['row_line']) for pin in c.jobs[owner]['route_pins']
            if pin['target_path'].endswith('/adyen-webhooks.md') and
            pin.get('row') and pin['row'] not in prior and pin['row'] not in order['reason']]


def variant_covered(variant, text):
    if variant.casefold() in text.casefold():
        return True
    platform, _, integration = variant.partition(' ')
    return (integration in ('component', 'drop-in')
            and search(r'both (?:Component and Drop-in|Drop-in and Component) on ', text)
            and re.search(r'\b' + re.escape(platform) + r'\b', text, re.I))


def decision_evidence(c):
    """Index the primary passage and available operation guides. Never fetch extra inputs here."""
    by_url = {j['canonical_url'].rstrip('/'): k for k, j in c.jobs.items()}
    for url, key in by_url.items():
        compares = []
        if url.endswith(('/cash-out-instantly', '/cash-out-instantly/cashout-request')):
            base = url.removesuffix('/cashout-request')
            compares.append(('cashout_limit', {
                base: r'\|\s*minimum amount\s*\|',
                base + '/cashout-request': r'minimum required amount'}))
        if url.endswith('/how-adyen-applies-split-instructions'):
            base = url.rsplit('/', 1)[0]
            compares.append(('capture_priority', {
                url: r'split instructions in the original authori[sz]ation',
                **{base + '/' + channel + '/split-transactions/split-payments-at-capture':
                   r'when the capture amount differs' for channel in ('online-payments', 'in-person-payments')},
                base + '/automatic-split-configuration': r'recalculate the split amounts'}))
        for rule, routes in compares:
            if not loc(c.raw[key]['raw'], routes[url]):
                continue
            evidence = []
            for peer_url, pattern in routes.items():
                peer = by_url.get(peer_url)
                lines = loc(c.raw[peer]['raw'], pattern) if peer else []
                if lines:
                    evidence.append(c.jobs[peer]['raw_path'] + ':' + ','.join(map(str, lines)))
                else:
                    evidence.append('Verify separately: ' + peer_url)
            yield key, rule, evidence


def decision_questions(key, rules, parts):
    """Review each claim in its own field, even if another answer covers the exception."""
    for field, text in parts.items():
        question = None
        if 'cashout_limit' in rules:
            # A disagreement about settlement dates elsewhere cannot qualify this threshold.
            for paragraph in text.split('\n\n'):
                threshold = r'\b(?:minimum|floor)\b'
                if field == 'topic':
                    threshold = r'cash[ -]?out.{0,55}' + threshold
                if search(threshold, paragraph) and not search(
                        r'unresolved|disagree|conflict|cannot (?:infer|determine|establish)', paragraph):
                    question = 'Compare the overview minimum with the request error for the same currencies. Is enforcement known?'
                    rule = 'cashout_limit'
                    break
        if 'capture_priority' in rules and search(r'\bcapture\b.{0,180}authori[sz]ation', text):
            if not (search(r'(?:amount|value).{0,40}(?:differ|chang)|changed.amount', text)
                    and search(r'liable (?:balance )?account', text)):
                question = 'Check explicit splits when the capture amount changes in both channels. Separate automatic profile recalculation.'
                rule = 'capture_priority'
        if question:
            yield dict(owner=key, rule=rule, field=field, question=question, evidence=rules[rule])


class CrossChecks(_Checks):
    """Index verified EvidenceIndex inputs once. Advisory results never authorize a decision."""

    def __init__(self, c):
        super().__init__(c)
        for key, name, passages in decision_evidence(c):
            self.rules[key][name] = passages
        for k, job in c.jobs.items():
            text = c.raw[k]['raw']
            rules = self.rules[k]
            history = c.history.get(k, '')
            for name, anchor in [
                    ('sdk_name', r'Adyen [A-Za-z ]+ Provisioning SDK'),
                    ('reference_owner', r'Your reference for the payment method'),
                    ('beneficiary', r'referenceForBeneficiary.*Supported characters.*a-z.*A-Z.*0-9')]:
                if name == 'reference_owner' and not search(r'`reference` is the merchant', history):
                    continue
                if name == 'beneficiary' and not job['canonical_url'].endswith(
                        '/transfer-webhooks/latest/post/balancePlatform.transfer.updated'):
                    continue
                hits = []
                for tag, contents in c.raw[k].items():
                    lines = loc(contents, anchor)
                    if name == 'beneficiary':
                        payload = loc(contents, r'"referenceForBeneficiary":\s*"[^"]*[ -][^"]*"')
                        if not lines or not payload:
                            continue
                        lines += payload
                    if lines:
                        hits.append(job[tag + '_path'] + ':' + ','.join(map(str, lines)))
                if len(hits) == len(c.raw[k]):
                    rules[name] = hits
            if 'liability' in rules:
                for other, rec in c.jobs.items():
                    if rec['canonical_url'].endswith('/authentication/scheme-passkeys'):
                        lines = loc(c.raw[other]['raw'], 'cannot enforce|another authentication|PIN or|or PIN')
                        if lines and 'scheme-passkeys' in text:
                            rules['method_choice'] = [rec['raw_path'] + ':' + ','.join(map(str, lines))]

    def draft(self, key, draft):
        hints = super().draft(key, draft)
        parts = fields(draft)
        rules = self.rules[key]
        hints.extend(decision_questions(key, rules, parts))

        def emit(rule, field, question):
            hints.append(dict(rule=rule, field=field, owner=key, question=question, evidence=rules[rule]))

        if ('sdk_name' in rules and 'Provisioning SDK' in parts['details'] and
                ' SDK guide' in parts['caption'] and 'Provisioning SDK' not in parts['caption']):
            emit('sdk_name', 'caption', 'Does the caption conflate a product with the named platform SDKs?')
        if ('reference_owner' in rules and search(r'wiki.{0,90}attributed data\.reference', parts['change'])
                and not search(r'wiki.{0,90}data\.reference', parts['answer2'])):
            emit('reference_owner', 'answer2', 'Repeat the dated correction of who owns this reference in the answer.')
        if ('method_choice' in rules and search(r'registration followed by device biometrics', parts['details'])
                and not search('another method|other method|select a different', parts['details'])):
            emit('method_choice', 'details', 'Verify the registration condition, subsequent method selection and PIN alternative.')
        if 'beneficiary' in rules:
            for field, value in [('chapter', parts['change'] + ' ' + parts['details']), ('answer1', parts['answer1'])]:
                if not search(r'referenceForBeneficiary.{0,660}(?:hyphens|spaces)|'
                              r'(?:hyphens|spaces).{0,300}referenceForBeneficiary', value):
                    emit('beneficiary', field, 'Check the documented character set and length against bank and internal examples on each date.')
        return hints

    def shared(self, key, text):
        hints = super().shared(key, text)
        rules = self.rules[key]
        for paragraph in text.split('\n\n'):
            hints.extend(decision_questions(key, rules, {'topic': paragraph}))
        if 'duplicate_url' in rules:
            variant = self.c.jobs[key]['canonical_url'].rsplit('/', 1)[1].replace('-', ' ', 1)
            scope = search(r'conflicting .?returnUrl.{0,150}?examples for ([^.]+)', text)
            if scope and not variant_covered(variant, scope[1]):
                hints.append(dict(owner=key, rule='variant_scope', field='topic',
                                  question='Does the stated list cover this variant with conflicting redirect URLs?',
                                  evidence=rules['duplicate_url']))
        if 'beneficiary' in rules and search(r'referenceForBeneficiary.{0,80}creation webhook.s character', text):
            hints.append(dict(owner=key, rule='beneficiary', field='topic',
                              question='Compare the same constraints and examples for the updated event.',
                              evidence=rules['beneficiary']))
        return hints

    def review(self, owner, draft, *, caption_proof=False):
        """Use a verified date record, separately from the date printed on an older capture."""
        hints = self.draft(owner, draft)
        for field, value in fields(draft).items():
            if caption_date(value) and not caption_proof:
                hints.append(dict(owner=owner, field=field, rule='caption_date',
                                  question='Verify the placement date separately from the raw capture date.',
                                  evidence=[r['target_path'] for r in self.c.jobs[owner]['route_pins']]))
        return hints

    def combined(self, owner, draft, additions, order, prior, *, chapter_supplied, caption_proof):
        """Evaluate an approved contributor within the actual proposed change."""
        hints = self.shared(owner, additions)
        values = fields(draft)
        refs = cross_route(self.c, owner, draft, order, prior)
        if refs:
            hints.append(dict(owner=owner, rule='linked_caption', field='history',
                              question='Verify the cited historical caption from the other topic.', evidence=refs))
        if owner in self.c.history and not chapter_supplied and not passage_supplied(self.c, owner, order):
            targets = [f for f, text in values.items() if missing_history(text)]
            if targets or missing_history(additions):
                hints.append(dict(owner=owner, rule='prior_chapter', field='history',
                                  question='Attach the dated earlier chapter for the historical claim.',
                                  evidence=[self.c.jobs[owner]['source_target']], targets=targets))
        if not caption_proof and any(map(caption_date, values.values())):
            hints.append(dict(owner=owner, field='history', rule='caption_date',
                              question='Supply the original caption and its placement date.',
                              evidence=[r['target_path'] for r in self.c.jobs[owner]['route_pins']]))
        return hints

    def peer_checks(self, source, related, hints, related_draft):
        """Give both directions the same test when a newly approved sibling arrives."""
        a, b = self.c.jobs[source], self.c.jobs[related]
        if source == related or not set(a['dependencies']).intersection(b['dependencies']):
            return []
        patterns = {'booking': r'incoming.{0,70}credit', 'duplicate_url': 'two different .?returnUrl',
                    'liability': 'downgrade', 'redirect_actor': 'instructed you to include userAgent'}
        text = '\n'.join(fields(related_draft).values())
        matches = []
        for hint in hints:
            rule = hint['rule']
            if rule not in patterns or not search(patterns[rule], text):
                continue
            comparable = rule == 'redirect_actor' and rule in self.rules[related]
            if rule == 'duplicate_url' and rule in self.rules[related]:
                comparable = a['canonical_url'].rsplit('/', 1)[0] == b['canonical_url'].rsplit('/', 1)[0]
            if comparable or any(ref.startswith(b['raw_path'] + ':') for ref in hint['evidence']):
                matches.append(hint)
        return matches

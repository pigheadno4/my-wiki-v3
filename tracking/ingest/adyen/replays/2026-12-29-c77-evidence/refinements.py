"""Exploratory second pass, designed AFTER reading C77 returns. Report separately."""
import re
from pathlib import Path

from consistency import Compare, fields, loc, search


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


class Expanded(Compare):
    def __init__(self, c):
        super().__init__(c)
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
                if name == 'beneficiary' and 'history_scope' not in rules:
                    continue
                hits = []
                for tag, contents in c.raw[k].items():
                    lines = loc(contents, anchor)
                    if name == 'beneficiary':
                        payload = loc(contents, r'"referenceForBeneficiary":\s*"[^"]*[ -][^"]*"')
                        if not payload:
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
        if 'duplicate_url' in rules:
            variant = self.c.jobs[key]['canonical_url'].rsplit('/', 1)[1].replace('-', ' ', 1)
            scope = search(r'conflicting .?returnUrl.{0,150}?examples for ([^.]+)', text)
            if scope and variant.lower() not in scope[1].lower() and not search(
                    'both Component and Drop-in on Android, iOS and Web', scope[1]):
                hints.append(dict(owner=key, rule='variant_scope', field='topic',
                                  question='Does the stated list cover this variant with conflicting redirect URLs?',
                                  evidence=rules['duplicate_url']))
        if 'beneficiary' in rules and search(r'referenceForBeneficiary.{0,80}creation webhook.s character', text):
            hints.append(dict(owner=key, rule='beneficiary', field='topic',
                              question='Compare the same constraints and examples for the updated event.',
                              evidence=rules['beneficiary']))
        return hints

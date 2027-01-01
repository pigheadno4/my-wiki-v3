"""Negative controls for the offline rules. None of the inputs is modified on disk."""
from copy import deepcopy
from pathlib import Path
import unittest

from consistency import Compare, booking_evidence, repeated_redirect
from evidence import BASE, HERE, Capture, Corpus, mismatches, read, render_index
from refinements import Expanded, passage_supplied
from replay import Batch


class EvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.b = Batch()
        cls.c = cls.b.c
        cls.where = 'attempts/adyen-3071/4/reviewer-replacement'
        cls.want = cls.c.expected[cls.where]
        cls.good = [x.token() for x in cls.want]

    def test_replacement_and_original(self):
        blocked = self.b.evidence()['blocked']
        self.assertEqual(set(blocked), {self.where.rsplit('/', 1)[0] + '/' + k for k in ('worker', 'reviewer')})
        self.assertTrue(all(len(v) == 4 for v in blocked.values()))
        self.assertFalse(mismatches(self.want, self.good))

    def test_missing_extra_duplicate_wrong_owner_order_and_digest(self):
        a, b, c, d = self.good
        for altered in ([a, b, c], [a, b, c, d, c], [a, b, a, b], [a, b, c, c],
                        [a, b, d, c], [a, b, c, ['other'] + d[1:]], [a, b, c, d[:-1] + ['bad']]):
            with self.subTest(case=altered[-1][0]):
                self.assertTrue(mismatches(self.want, list(altered)))

    def test_capture_bytes_not_labels(self):
        cap = self.want[-1]
        job = self.c.jobs[cap.owner]
        raw = self.c.raw[cap.owner]['raw'].encode()
        with self.assertRaises(ValueError):
            Capture.bind(job, 'raw', raw + b'\n')
        for label in ('url', 'canonical_url', 'raw_path'):
            with self.subTest(label=label), self.assertRaises(ValueError):
                Capture.bind({**job, label: job[label].replace('updated', 'created')}, 'raw', raw)

    def test_mislabelled_short_or_extended_numbered_body(self):
        cap = self.want[-1]
        prompt = cap.path + '\n' + cap.payload
        self.assertEqual([cap.token()], render_index(prompt, self.c.by_header))
        for altered in (prompt[:-10], prompt.replace(cap.path, self.want[1].path),
                        prompt + '\n9999\tunknown', prompt.replace('2\t<!-- Fetched: 2026', '2\t<!-- Fetched: 2025')):
            with self.assertRaises(ValueError):
                render_index(altered, self.c.by_header)

    def test_missing_prior(self):
        rows = deepcopy(self.b.rows)
        rows[self.where]['history'] = []
        self.assertIn(self.where, self.c.inspect(rows))

    def test_rows_do_not_transfer_between_calls(self):
        rows = deepcopy(self.b.rows)
        rows[self.where]['prompt'] = rows[self.where.removesuffix('-replacement')]['prompt']
        with self.assertRaises(ValueError):
            self.c.inspect(rows)

    def test_missing_order(self):
        rows = dict(self.b.rows)
        rows.pop(self.where)
        with self.assertRaises(ValueError):
            self.c.inspect(rows)

    def test_stale_binding_fails(self):
        b = Batch()
        b.c.orders['merge-review/adyen-platforms/2']['sources']['adyen-3152'] = b.receipts['attempts/adyen-3152/2']
        with self.assertRaises(ValueError):
            b.semantic()

    def test_history_excerpt(self):
        order = self.c.orders['merge-review/adyen-platform-internal-transfers/2']
        self.assertTrue(passage_supplied(self.c, 'adyen-3152', order))
        self.assertFalse(passage_supplied(self.c, 'adyen-3152',
                                           dict(order, reason=order['reason'].replace('bank payout', 'payout'))))


class ComparisonTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c = Corpus()
        cls.compare = Expanded(cls.c)

    def test_return_url_one_object(self):
        self.assertTrue(repeated_redirect('```json\n{"returnUrl":"one","returnUrl":"two"}\n```'))
        self.assertFalse(repeated_redirect('```json\n{"returnUrl":"one","nested":{"returnUrl":"two"}}\n```'))
        self.assertFalse(repeated_redirect('```\n{"returnUrl":"one"}\n```\n```\n{"returnUrl":"two"}\n```'))
        self.assertFalse(repeated_redirect('```\n{"returnUrl":"one","returnUrl":"one"}\n```'))

    def test_direction_requires_two_examples(self):
        current = self.c.raw['adyen-3152']['raw']
        self.assertTrue(booking_evidence(current))
        self.assertFalse(booking_evidence(current.replace('"incoming"', '"outgoing"')))
        self.assertFalse(booking_evidence(current.replace('### payout-booked', '### payout-other')))
        self.assertFalse(booking_evidence(self.c.raw['adyen-3071']['raw']))

    def targets(self, owner, attempt):
        draft = read(BASE / 'attempts' / owner / str(attempt) / 'worker/answer.json')
        return {(p['rule'], p['field']) for p in self.compare.draft(owner, draft)}

    def test_outcomes_do_not_resolve_duplicate(self):
        for k in ('adyen-1618', 'adyen-1621'):
            self.assertIn(('duplicate_url', 'chapter'), self.targets(k, 1))
            self.assertNotIn(('duplicate_url', 'chapter'), self.targets(k, 2))

    def test_standalone_answers(self):
        self.assertIn(('booking', 'answer2'), self.targets('adyen-3071', 3))
        self.assertNotIn(('booking', 'answer2'), self.targets('adyen-3071', 4))
        self.assertIn(('reference_owner', 'answer2'), self.targets('adyen-2922', 1))
        self.assertNotIn(('reference_owner', 'answer2'), self.targets('adyen-2922', 2))

    def test_version_boundary(self):
        self.assertIn(('history_scope', 'change'), self.targets('adyen-3152', 3))
        self.assertNotIn(('history_scope', 'change'), self.targets('adyen-3152', 4))


if __name__ == '__main__':
    unittest.main()

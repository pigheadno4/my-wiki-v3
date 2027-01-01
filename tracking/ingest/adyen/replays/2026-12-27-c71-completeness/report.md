# Adyen C71 first-pass replay

**The revised checks flagged all 17 source correction reports and both merge issues.** All 24 individual requests in the source reports matched the intended field and issue. The one duplicate quotation also failed preflight. C71’s submitted text, approval decisions and installed wiki remain unchanged. C72 has not started.

[Original C71 results](../../adyen-campaign-71/results.md) · [New worker and review rules](../../../../../rules/psp/adyen-ingest.md) · [Item-by-item matches](detection.csv) · [Recorded findings](findings.json) · [Replay results](results.json)

## What changed

Before drafting, the coordinator can now give a worker questions tied to the relevant lines in both captures. The worker checks the alternative case, such as automatic capture or payment with a stored token. Before review, the [local checker](../../../../../scripts/adyen_ingest_checks.py) scans the current summary, dated comparison, short caption and both answers. It also checks the actual additions to a shared page. A condition in the body cannot supply a missing condition in a caption.

The existing independent reviewer resolves the prompts alongside a full read. Mechanical defects block handoff. Semantic prompts cannot approve, reject or rewrite a submission on their own. The shared job limit, attempt budget, separate merge reviews and audit policy stay in place.

## Speed and coordinator time

The comparison starts at first dispatch and ends at installed validation. C71 took 693.9 seconds including the earlier 95.8 seconds of preflight. It used ten shared slots with no fallback.

| Scenario | Calls | Elapsed | Pages/min | Time without active calls | Change in elapsed time |
|---|---:|---:|---:|---:|---:|
| C71 recorded | 131 | 598.1 s | 4.11 | 109.4 s | — |
| Replay with all attempts retained | 131 | 598.3 s | 4.11 | 109.5 s | +0.17 s |
| If all source retries were avoided | 96 | 542.5 s | 4.53 | 109.5 s | −9.3% |
| If both merge retries were avoided | 129 | 540.3 s | 4.55 | 79.1 s | −9.7% |
| If both types of retries were avoided | 94 | 484.5 s | 5.08 | 79.1 s | −19.0% |

**Only the original live run and the local check timings were measured.** Replaying unchanged work adds about 0.03% to elapsed time when all of the added cost is charged serially. The optimistic 113.6-second saving assumes every proposal is already correct at first submission. No model generated a new draft or answer. The impact of longer instructions, reviewer attention and changes in service latency remains unknown.

- **Local cost.** After warming both paths, 11 paired runs alternated their order. Median time increased from 23.4 to 196.9 ms for the batch. The median paired increase was 173.4 ms, about 4.2 ms per page. Both paths checked quotations, reproduced all 58 saved vocabulary checklists and hashed the 11 diffs. The revised path also indexed 41 pairs of captures, prepared worker questions, checked all 59 drafts and inspected all 11 proposals. The [timings](benchmark.json) exclude disk access, model calls, rendering, archive verification and writing results.
- **Coordinator time.** Time without an active call includes scheduling gaps, preparation and validation. It excludes concurrent coordinator work and cannot measure total labor. Even in the optimistic case the [schedule](timing.py) keeps 39.5 seconds after the last call. The two merge retries had a large effect because they started after a 30.4-second gap following the last first-round merge review. Saving that gap depends on avoiding the correction work entirely.
- **Model assumptions.** The [recorded events](../../adyen-campaign-71/events.jsonl) reproduce the original 598.106 seconds of elapsed time and 109.356 seconds with no call active. The replay keeps the ten-slot limit, order, prerequisites, durations and recorded scheduling delays of retained calls. Avoiding a source retry keeps the first worker and first full review. The optimistic case still has 41 workers, 41 independent source reviews, three audits and nine independent merge reviews.

## Knowledge quality

| Check | Saved C71 | Replay |
|---|---|---|
| First submissions | 24 of 41 approved | 17 of 17 returned sources flagged on draft one, plus two prompts on accepted drafts |
| Source corrections | 17 semantic reports with 24 requested changes | 17 of 17 reports and 24 of 24 items matched, all corresponding flags clear on approved text |
| Mechanical correction | One repeated quotation | Same text detected at lines 876 and 1857 in the Android Component guide |
| Merge review | Two issues in nine concepts | Both flagged on proposed changes, no prompts on the nine approved versions |
| Preserved knowledge | 41 source approvals, 205 quotations, 82 fixed answers, three successful audits | All rechecked against the saved records, all 54 installed hashes unchanged |

One source received two returns. The Android Component draft repeated a quotation before independent review and its next draft still needed a correction to the caption. This explains the 18 returns across 17 distinct sources. The replay shows where to focus review. Only a live run can establish how often those prompts prevent a return.

The two merge checks caught the specific missing qualifications.

1. **Clearpay** — The combined text implied all test payments require manual capture. The [API-only guide](../../../../../raw/adyen/docs/payment-methods/clearpay/api-only/2026-12-27.md#L1170) makes the 13-day capture instruction conditional on using manual capture. Test authorization expiry is separate. The same warning had two supporting guides and counted once.
2. **Shopper input** — The combined text generalized empty `TextInput` to every canceled response. The [guide](../../../../../raw/adyen/docs/point-of-sale/shopper-engagement/shopper-input/amount/2026-12-27.md#L230) describes a timeout with `Failure/Cancel`. It explicitly ties the empty field to [selecting Cancel](../../../../../raw/adyen/docs/point-of-sale/shopper-engagement/shopper-input/amount/2026-12-27.md#L234).

### Two additional prompts on approved sources

These are wording concerns for review. They did not count toward the 17 reports. No approved text was edited.

| Accepted passage | Evidence and proposed clarification |
|---|---|
| [Clearpay API-only comparison](../../../../../wiki/sources/adyen/source-adyen-docs-payment-methods-clearpay-api-only.md#L27) | The [September wording](../../../../../raw/adyen/docs/payment-methods/clearpay/api-only/2026-09-15.md#L196) conditions the one-day capture deadline on manual capture. Repeat that condition in the historical comparison. |
| [SEPA React Native Component](../../../../../wiki/sources/adyen/source-adyen-docs-payment-methods-sepa-direct-debit-react-native-component.md#L20) | Scope the owner name and IBAN to the [bank-detail request](../../../../../raw/adyen/docs/payment-methods/sepa-direct-debit/react-native-component/2026-12-27.md#L61). The [subscription example](../../../../../raw/adyen/docs/payment-methods/sepa-direct-debit/react-native-component/2026-12-27.md#L968) uses `storedPaymentMethodId`. |

Two already-returned drafts, 1058 and 1060, also prompted a question about which reference identifies the shopper. Neither prompt counts as another recovered report. The evidence checks were designed using C71’s known failure patterns. The replay tests regression coverage on those examples. It cannot establish accuracy on unseen pages or measure fresh query quality.

## Recommendation before C72

Carry the prompts into the existing worker and review orders. Prioritize the short combined warnings because two late retries cost nearly as much elapsed time in this schedule as all 35 extra source calls. Keep independent review. On the next authorized batch record first-pass approvals, reviewer dispositions for extra prompts, merge retries, time without active calls and audited answer quality. Compare with C71’s 24 of 41 first-pass approvals while accounting for page mix.

## Reproduction

Run from the repository root with Python 3.12. The default command is read-only. It verifies the [841 original file hashes](control-hashes.json), the pinned controls, 82 captures, independent sessions, approved evidence, installed hashes and derived results. A later wiki revision can invalidate the installed-file check. Preserve the C71 snapshot for comparison.

```sh
python3 -B tracking/ingest/adyen/replays/2026-12-27-c71-completeness/replay.py
python3 -B -m unittest discover -s tests -p 'test_adyen_ingest_checks.py'
```

The [replay](replay.py) computes all findings before loading verdicts for scoring. The scoring key specifies the affected field and rule for each recorded request. Each match must also clear on the approved version. Only `--measure` replaces the derived outputs in this directory. It does not change C71 or the wiki.

All 13 [focused tests](../../../../../tests/test_adyen_ingest_checks.py) passed. The full suite ran 1,017 tests and reported six GitHub registry failures. An isolated run of the registry tests from commit `b2b5a5acd` reproduced all six with the same assertions. They concern collection cadence and version policies outside this replay.

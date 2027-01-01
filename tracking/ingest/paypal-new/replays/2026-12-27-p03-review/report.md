# P03 eligibility and review scope replay

**All 27 saved reports remain covered.** The new eligibility check flags the Przelewy24 comparison before the first review. If reviewers confirm their scopes up front, five of the ten final rechecks can be avoided in this replay. That saves an estimated **35.8 seconds** through installation. Coordinator time stays nearly flat.

## Same 84 guides, same recorded service times

| Measure | [Live P03](../../paypal-new-campaign-03/retrospective.md) | Updated checks, whole-page reviews | Confirmed scopes, estimated |
|---|---:|---:|---:|
| Time through installation | 26m 56.1s | 26m 56.7s | 26m 20.4s |
| Guides per minute | 3.119 | 3.117 | 3.189 |
| All grouped reviews through installation | 498.9s | 499.5s | 463.2s |
| Time with no active call before installation | 175.1s | 175.6s | 175.6s |
| Time with no active call per guide | 2.084s | 2.091s | 2.091s |
| Of the total, no active call during merge and installation | 136.5s | 137.1s | 137.1s |
| Review orders by pass | 10 + 10 + 10 | 10 + 10 + 10 | 10 + 10 + 5 |
| Final review pass | 92.3s | 92.3s | 56.0s |
| Occupied review time summed across jobs | 1,854.7s | 1,854.7s | 1,588.4s |
| Review input excluding retries, decimal MB | 22.77 | 24.69 | 20.20 |
| Activation through verification | 30m 33.0s | 30m 33.5s | 29m 57.2s |

Only the first column measures a live run. The other columns use P03's approvals, timings, failed transports, fixed audits and assisted retrieval results. The original orders explicitly lack scoped confirmation. Replaying those exact permissions requires all 30 reviews. The right column models independent confirmations on the original reviews for a future authorized round. It leaves the historical decisions unchanged.

The 14.4% reduction in occupied review time yields a 2.3% increase in guides per minute because the original calls overlapped. The projected 11.3% reduction in review bytes includes the extra checks and historical evidence. The comparison uses the original order sizes plus the serialized scope and evidence supplement. Service time receives no discount for smaller input.

## What the two changes caught

The [updated rules](../../../../../rules/psp/paypal-new-ingest.md) and [coordinator checks](../../../../../scripts/paypal_topic_review.py) cover two separate decisions.

**Check old eligibility comparisons before merge.** The previous checks stopped at Sources. The [old topic](control/paypal-apm.before.md) contains a Przelewy24 caption at line 247 that assigns the same restrictions to other bank redirects. It appears at line 349 of the assembled first pass and line 350 of the first correction. The new check locates all three occurrences. The dedicated [Przelewy24 capture](../../../../../raw/paypal-new/przelewy24-2026-12-26.md) describes global merchant coverage with exclusions at line 34. [PayU](../../../../../raw/paypal-new/payu-2026-12-26.md) and [Verkkopankki](../../../../../raw/paypal-new/verkkopankki-2026-12-26.md) each list 33 seller countries at lines 26 and 27 respectively. The corrected caption drops that comparison. The [saved locators](preflight.json) also pin the comparison table and both buyer and seller roles.

The first scan returned 59 question locations across the earlier topic, new topic, source bodies and both catalogs. These include repeated wording. Three historical reports have a direct early prompt, covering BLIK eligibility comparisons, the Przelewy24 generalization and the OxxoPay payer versus seller caption. A match requires judgment. The remaining 24 reports rely on retained independent review. This replay does not measure the precision of all 59 questions or whether a fresh reviewer would find every issue.

**Separate shared guidance from method-specific decisions.** Shared privacy, failure, fulfillment and redirect claims still reopen all ten groups. The first correction changed shared text, so all ten readers remain. The final correction changed only one legacy caption. Its original wording linked several methods, so the [trial scope](orders.json) keeps five readers.

| Final pass | Groups | Rationale |
|---|---|---|
| Recheck | BLIK, online | The BLIK reviewer covers the older Polish comparison. The online group includes both PayU and Verkkopankki, positions 64 and 79. |
| Recheck | Regional, banks, mobile | Keep other documented bank redirects and uncertain bank-linked transfer or approval flows in scope. |
| Conditional carry | Indonesia, voucher, deferred, cross-border, invoice | Wallet, cash, prepaid, deferred and invoice assignments have unchanged scoped inputs and approved second-pass decisions. The old and new comparisons were checked for dependencies. |

Both versions of the complete topic remain available to reviewers. The replay verifies the existing three historical Przelewy24 captures and pre-attaches the separate July and December portal versions. It checks full order hashes and recomputes the differences and comparison questions before deriving scope keys. Missing confirmation, a changed dependency or an unresolved finding reopens the reader. Ambiguous or missing anchors block reuse.

## Evidence and limitations

- Rebuilt all three topic versions from approved receipts and recorded patches. Checked **26 first-pass reports and one follow-up**, including duplicate observations. Restored each reported defect individually in memory. Its original reviewer reopened in all 27 cases. Each report is tied to the actual decision, evidence, correction, independent follow-up approval and final hash. See the [report ledger](cases.md) and [exact restoration records](cases.json).
- Ran 21 scope and drift controls. The original verifier reproduced 89 installed hashes, 84 approved sources, 420 exact quotes, three fixed audits and the saved **168/168 assisted retrieval checks**. No fresh model calls, query tests or live edits were made. A later Adyen entry in the shared log was preserved. Only the exact P03 suffix with the original installed hash was used in the temporary verification view.
- Local preparation ran five times, with a [median of 0.555s](local.json) for the three passes together. The estimates charge all this work sequentially. Archive checks and mutation tests are replay-only. Time with no active call includes waits and local work. It excludes coordinator activity overlapping a model job.
- The [schedule](schedule.json) reproduces the original launches to within 1 ms, then ranks the augmented orders by byte size. It preserves the original ten-to-eight fallback, eight-slot merge limit, service and retry intervals, launch gaps by admission rank, decision delays and inter-pass waits. The whole-page and scoped estimates retain all reported findings at their recorded passes.
- A separate [sensitivity case](results.json) assumes the late comparison is corrected in time for approval in pass two. It removes the third review interval while charging all existing coordination gaps. This gives 25m 24.4s through installation. No reviewer has confirmed this hypothetical earlier resolution.

**Recommendation for P04** — Use the early scan and require explicit scope confirmation in the first review order. Retain full rechecks when readers cannot confirm the boundary. Measure actual carry counts and review time separately from time without a job. P04 remains unstarted.

Run `python3 -B tracking/ingest/paypal-new/replays/2026-12-27-p03-review/replay.py` from the repository root with Python 3.12. The script verifies the [frozen inputs](control/pins.json) and [historical profile](control/paypal-new-ingest.before.md) and writes replay results only in this directory. Timing samples vary. See [validation](validation.json) for the test baseline.

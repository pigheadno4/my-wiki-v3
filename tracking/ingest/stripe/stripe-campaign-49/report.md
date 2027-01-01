# Stripe S49 live ingestion compared with S48

26 December 2026 · [Stripe index](../../../../wiki/stripe-index.md#stripe-documentation-s49) · [Approved routes](routing.approved.json) · [Measured times](metrics.json) · [Comparison](comparison.json)

**S49 completed locally in 16m 42.7s.** It added 61 source pages, kept four captures as navigation links and updated 12 concepts, nine of them new. The Stripe catalog now has 2,312 sources. The [last round](status.json) settled all 65 November 7 captures at queue positions 4,201–4,265.

**Throughput rose 7.9% and coordinator time per capture fell 36.7%.** S49 had 35 fewer captures than [live S48](../stripe-campaign-48/report.md). That smaller batch accounts for much of the 11m 02.2s reduction in elapsed time. The two rounds covered different topics, had different audit workloads and encountered different levels of service disruption. These measurements cannot isolate the speed effect of either new safeguard.

## Speed

| Measure | S48 | S49 | Change |
| --- | ---: | ---: | ---: |
| Captures | 100 | 65 | −35.0% |
| Factual contributions / navigation only | 92 / 8 | 61 / 4 | |
| Raw bytes | 753,379 | 522,378 | −30.7% |
| Elapsed time | 27m 44.9s | 16m 42.7s | −39.8% |
| Seconds per capture | 16.65 | 15.43 | −7.3% |
| Captures per minute | 3.60 | 3.89 | +7.9% |
| Raw bytes per second | 453 | 521 | +15.1% |
| Factual contributions per minute, end to end | 3.32 | 3.65 | +10.1% |
| Approvals per minute during drafting and review | 9.25 | 11.18 | +20.8% |
| Factual input bytes per second during drafting and review | 1,251 | 1,569 | +25.4% |

The clock runs from activation through local installation and wiki validation. Durations include retries and corrections. Pre-activation work, the subsequent queue reconciliation and report preparation are outside both timing boundaries. Rates use the full durations before rounding.

| Elapsed phase | S48 | S49 |
| --- | ---: | ---: |
| Classification and initial review | 840.3 s | 385.9 s |
| Independent classification audit and follow-up | 15.4 s | 186.1 s |
| Source drafting, full review and corrections | 596.5 s | 327.5 s |
| Independent source audit | 15.5 s | 15.8 s |
| Merge review including any rework | 115.1 s | 53.6 s |
| Coordinator outside those phases | 82.1 s | 33.8 s |
| **Total** | **1,664.9 s** | **1,002.7 s** |

Initial classification fell from 8.40 to 5.94 seconds per capture. An independent audit found an overbroad webhook instruction. Expanding the sample to the entire round, correcting the instruction and checking it again took 170.7 seconds after the fixed sample. **With the audit included, classification rose from 8.56 to 8.80 seconds per capture** (+2.9%). The draft and merge stages made up for this.

## Coordinator and concurrency

| Interval | S48 | S49 |
| --- | ---: | ---: |
| Activation to classification | 10.2 s | 9.9 s |
| Classification to audit | <0.1 s | <0.1 s |
| Classification audit to drafting | 49.0 s | 5.9 s |
| Drafting to audit | 0.5 s | 0.7 s |
| Source audit to merge review | 10.0 s | 5.8 s |
| Final checks and local installation | 12.4 s | 11.4 s |
| **Coordinator alone** | **82.1 s** | **33.8 s** |
| Coordinator alone per capture | 0.82 s | 0.52 s |
| **Coordinator including merge review** | **197.2 s** | **87.4 s** |
| Including merge review per capture | 1.97 s | 1.34 s |

Coordinator time covers elapsed gaps between the five phases. Work concurrent with a phase is counted only in that phase. The gap between the classification audit and drafting accounts for 43.1 of the 48.3 seconds saved outside merge review. Including merge review, overhead per capture fell 31.8%. S48 spent 56.3 seconds in two review passes and 58.8 seconds between them. S49 needed one 53.6-second pass.

Both rounds used a shared limit of ten with fallback to eight. Mean active calls rose from 7.91 to 9.31 in classification and from 7.20 to 9.24 in drafting. S48 had 11 retries, including ten timeouts, and admitted 330 calls under the reduced limit. S49 stayed at the initial limit through drafting. Successful draft calls averaged 29.6 seconds in S49 and 27.9 in S48. The higher drafting rate coincided with more simultaneous work.

### How the two safeguards performed

- **Cross-guide comparisons.** S49 indexed 60 of 61 factual contributions before drafting closed and all 61 before the source audit. Local indexing took 0.20 seconds in total. The index proposed no automatic warnings. Reviewers answered [14 comparison questions](source-generation/promotion/independent-merge-audit.json), including checks on webhook versions and the distinct Salesforce Billing extensions. S49 contained no NetSuite guides. The [preflight regression](regression.json) reproduced both S48 conflicts over price precedence and won-dispute reversal classification, matched all eight affected pages and preserved all 106 final page hashes.
- **Recovery.** A connection error after 39.1 seconds on the app integrations merge review lowered the limit to eight. The scheduler released the failed call, acquired a new slot and retried once with the identical order and prompt. Reviewers approved the result. The [scheduler audit](scheduler-audit.json) records 362 attempts, 362 releases, 361 successful calls, zero excess admissions and zero outstanding calls. No S49 call timed out. Evidence for terminating and reaping an overdue process comes from the [separate local S48 test](../classification-pilot/runs/2026-12-26-s48-recovery/report.md).

## Knowledge quality

| Check | S48 | S49 |
| --- | ---: | ---: |
| First classification retained after audit | 87/100 (87.0%) | 54/65 (83.1%) |
| First source draft accepted | 87/92 (94.6%) | 60/61 (98.4%) |
| Final independent classification audits passed | 3/3 | 65/65 |
| Final independent source audits passed | 3/3 | 3/3 |
| Verified evidence excerpts, classification / draft | 492 / 456 | 323 / 303 |
| Merge findings requiring correction | 2 | 0 |
| Wiki files verified | 106 | 78 |
| Open captures / new global validation findings | 0 / 0 | 0 / 0 |

**Classification.** Reviewers initially accepted 55 of 65 classifications. A fixed audit found that one of those answers applied the organization context header too broadly. The [corrected source](../../../../wiki/sources/source-stripe-webhooks.md) separates the snapshot example’s account-specific API key from the Clover+ thin handler’s header and two automatic SDK exceptions. A fresh draft of the classification, independent review and re-audit passed. The coordinator traced [all 11 classification corrections](correction-checks.json) into the approved source pages. The local screening checks alone flagged none of the 76 classification and 62 draft attempts.

**Sources and navigation.** Every factual contribution had a full independent review. The only source revision removed a claim that Shopify exposed separate pause and resume permissions. The approved text describes one setting. The PrestaShop key conflict and Xstore address discrepancy remain visible. All four navigation destinations were available at first review, including two coordinator-supplied candidates. No selector or REST reference appeared in this batch. All [35 deliberately introduced navigation defects](navigation-tests.json) were detected on test copies.

**Validation.** The [promotion record](source-generation/promotion/results.json) covers 76 typed pages and the separately checked index and root log. Scoped validation and 182 focused tests passed. The global validator retained the same 11 PayPal findings. The full suite ran 928 tests with the same six GitHub registry failures as S48. All 665 S48 control files were unchanged. These checks measure evidence retention, review findings and navigation. There was no new query benchmark.

**Recommendation.** Keep the ten-slot limit and eight-slot fallback. For the next collection, test a check that asks reviewers to tie each instruction to the event format, account scope and SDK exceptions when a guide mixes snapshot and thin handlers. Replay the original webhook error and the corrected answer before adopting it. Retain the expanded audit whenever a material issue survives initial review.

## Queue closure and reproduction

The [queue check](queue-closure.json) matched all 3,965 raw hashes and canonical URLs, 240 pinned round artifacts and current source ownership across S10–S49. It found 2,473 factual attachments and 1,492 raw references, with zero mismatches and zero unsettled captures. The [ledger](../remaining-ingestion/progress.json) is complete. The 37 legacy identity exceptions remain outside the [approved scope](../remaining-ingestion/workflow.proposed.md). There was no recollection, commit or push.

At the S49 checkpoint, run these read-only checks from the repository root. The last two reproduce the queue report and [comparison](comparison.json).

```sh
python3 -B tracking/ingest/stripe/stripe-campaign-49/verify.py
python3 -B tracking/ingest/stripe/stripe-campaign-49/verify_queue.py
python3 -B tracking/ingest/stripe/stripe-campaign-49/compare.py
```

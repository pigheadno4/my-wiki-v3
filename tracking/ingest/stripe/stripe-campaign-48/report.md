# Stripe S48 live ingestion compared with S47

On 26 December 2026 the local wiki accepted all 100 November 7 captures at positions 4,101–4,200. The round added 90 source pages, updated 2 existing sources and linked 8 raw pages for navigation. It updated 10 concepts, including 7 new ones. The Stripe catalog now contains 2,251 sources. The [checkpoint](../remaining-ingestion/progress.json) is paused before S49 with 65 captures remaining. There was no recollection, commit or publication.

## What changed

**S48 took 27m 45s, down from 67m 34s for S47.** Elapsed time fell by 39m 49s (58.9%). Coordinator time outside the measured review phases fell 27.3%. Including merge review and rework, it fell 79.5%.

Two differences account for 58.2% of the elapsed saving. The S47 source audit expanded from the fixed sample to all 93 contributions, while the three S48 samples passed. The merge window also shrank, mostly because investigation and revalidation between review passes fell from 618.0 to 58.8 seconds. Every factual contribution still received a separate full review in both rounds.

**Workload matters.** Draft approvals per minute almost doubled. Measured in raw bytes of factual material per second of drafting and review, throughput rose just 2.6%, from 1,219.5 to 1,251.2. End-to-end raw throughput rose 21.8%. S48 also averaged fewer concurrent calls. These observations give no basis for raising the cap.

The [S47 control](../stripe-campaign-47/report.md) used a different 100-page batch. Its 483 files retained their original hashes. S48 contained 50.0% fewer raw bytes. The topic mix, service response times, audit coverage and correction volume all varied. This comparison cannot isolate a causal speedup from the two changes.

## Measured ingestion

| Phase | S47 | S48 | Change |
| --- | ---: | ---: | ---: |
| Classification and full review | 1,189.8 s | 840.3 s | -349.5 s |
| Independent classification audits | 41.6 s | 15.4 s | -26.3 s |
| Drafting, review and corrections | 1,189.6 s | 596.5 s | -593.0 s |
| Independent source audits | 669.7 s | 15.5 s | -654.2 s |
| Merge review including any rechecks | 850.6 s | 115.1 s | -735.5 s |
| Coordinator outside these phases | 112.9 s | 82.1 s | -30.8 s |
| **Total** | 4,054.2 s | 1,664.9 s | -2,389.3 s |

| Workload and speed | S47 | S48 |
| --- | ---: | ---: |
| Raw bytes | 1,506,838 | 753,379 |
| Raw lines | 27,349 | 11,131 |
| Factual contributions / navigation only | 93 / 7 | 92 / 8 |
| Captures per minute end to end | 1.48 | 3.60 |
| Raw bytes per second end to end | 372 | 453 |
| Factual contributions per minute end to end | 1.38 | 3.32 |
| Approvals per minute during drafting | 4.69 | 9.25 |
| Mean concurrent calls during classification | 9.60 | 7.91 |
| Mean concurrent calls during drafting | 8.66 | 7.20 |

The clock starts at activation and ends after local installation and validation, using S47’s checkpoint boundary. After the checkpoint, the additional correction verifier initially reused a variable name from the audit loop. I fixed it and reran verification successfully. The recorded duration excludes that follow-up and report preparation. Each elapsed interval counts once. Concurrent approvals, checks and waits run inside those intervals. The raw byte rate describes input volume, including navigation captures. Factual approval speed uses the drafting and full-review interval only.

## Coordinator and scheduling

| Coordinator interval | S47 | S48 | Change |
| --- | ---: | ---: | ---: |
| Activation to classification | 23.3 s | 10.2 s | -13.2 s |
| Classification to audit | 0.0 s | 0.0 s | +0.0 s |
| **Classification audit to drafting** | 69.5 s | 49.0 s | -20.5 s |
| Drafting to audit | 0.3 s | 0.5 s | +0.2 s |
| **Source audit to merge review** | 6.1 s | 10.0 s | +3.9 s |
| Final checks and installation | 13.6 s | 12.4 s | -1.2 s |
| **Coordinator alone** | 112.9 s | 82.1 s | -30.8 s |
| Coordinator plus merge review | 963.5 s | 197.2 s | -766.3 s |

| Review and rework | S47 | S48 |
| --- | ---: | ---: |
| Independent review waves | 2 | 2 |
| Review elapsed time | 232.7 s | 56.3 s |
| Between waves, including investigation and revalidation | 618.0 s | 58.8 s |
| Destinations prepared before drafting closed | 106 | 100 |

The coordinator time outside the five review phases covers setup, routing, transition delays, preparation on the critical path, validation and closing. The broader measure includes the entire merge interval. The shared log changed during classification. The coordinator checked the [unrelated Braintree edits](preflight/baseline-refresh.json) before continuing, preserving the other work. Those checks are included in elapsed time.

S48 reached 10 shared jobs. The first deadline reduced new admissions to eight. 330 dispatches used the lower limit, with 0 above the active limit. All 11 transport retries reused identical inputs, including 11 before drafting. The [overdue NetSuite review](overdue-review.json) needed an explicit process stop at 173.1 seconds, followed by a successful retry. The [scheduler audit](scheduler-audit.json) accounts for the stopped calls and all 92 source reservations.

| Successful call | S47 calls | S48 calls | S47 mean | S48 mean |
| --- | ---: | ---: | ---: | ---: |
| Classification | 116 | 113 | 50.8 s | 28.5 s |
| Classification review | 115 | 113 | 44.1 s | 20.2 s |
| Earlier-guide check | 10 | 2 | 42.4 s | 23.6 s |
| Coverage check | 2 | 0 | 37.1 s | — |
| Draft | 105 | 97 | 54.3 s | 27.9 s |
| Draft review | 105 | 96 | 45.3 s | 16.6 s |
| Merge review | 25 | 20 | 44.0 s | 17.3 s |

The call means exclude failed attempts. Wall times include them. Assembly took 0.66 seconds and staged validation took 5.17 seconds on the last successful pass. [Measured intervals](metrics.json) include the final installation steps.

## How the two optimizations performed

1. Workers and independent reviewers checked who acts, who is affected, mandatory and conditional steps, access and versions. The local checks ran on 113 classification attempts and 97 draft attempts. They raised 0 flags in 0.325 cumulative seconds. The full reviews still had to inspect the raw evidence. The [correction checks](correction-checks.json) trace 13 classification corrections into approved source text.
2. The coordinator indexed 91 of 92 approved contributions before the last draft closed. Index work took 0.510 cumulative seconds. There were 0 automatic provisional warnings, 0 automatic comparison groups and 14 additional checks. Each of the 14 questions has a decision in the [independent merge review](source-generation/promotion/independent-merge-audit.json). The [saved regression](regression.json) separately reproduced both S47 audit issues, both S47 merge issues and all six S46 merge issues.

The automated patterns did not identify the live NetSuite issues. Independent review remained necessary. The drafting process rejected one inexact quotation before review. Independent reviewers returned four drafts for unsupported timing, an administrator requirement, invoice representation and transaction search scope. All five passed on the second attempt. The checks ran on every handoff, including the early rejection. All 96 rendered candidates passed formatting before review.

**Merge findings.** The [first reviews](source-generation/promotion/first-decisions.json) returned two issues. The price guides disagreed about whether the price matching setting or metadata took priority. The coordinator traced this to a third guide and found that the instructions also disagreed on one-time price metadata. The payout and dispute guides gave different deposit classifications for a won dispute reversal. Both conflicts remain explicit in the wiki. The captures do not establish one universal rule.

Dated reciprocal warnings were the only changes to the [first plan](source-generation/promotion/first-plan.json). They affected five source pages and three concepts. Reviewers rechecked those eight pages. The other nine merge decisions were reused on identical inputs. See [NetSuite](../../../../wiki/concepts/stripe-netsuite.md), [payment collection](../../../../wiki/concepts/stripe-netsuite-payments.md) and [reconciliation](../../../../wiki/concepts/stripe-netsuite-reconciliation.md).

**Recommendation for S49.** Keep independent reviews and the ten-job ceiling with fallback to eight. Test the two S48 merge cases against the saved evidence before extending the matching rules. Compare precedence only within the same record type and distinguish dispute reversals from fee refunds. The first-pass actor check should include unsupported permission claims such as narrowing a generic user to an administrator. The most useful scheduler follow-up is a test that a stuck reviewer exits and is reaped at the deadline. This round provides no controlled comparison of eight versus ten jobs.

## Knowledge quality

| Review measure | S47 | S48 |
| --- | ---: | ---: |
| First-pass classifications | 84/100 | 87/100 |
| First-pass drafts | 82/93 (88.2%) | 87/92 (94.6%) |
| Final independent audits, classification / source | 3 / 93 | 3 / 3 |
| Located quotations in classifications / drafts | 497 / 465 | 492 / 456 |
| Merge findings / targets requiring changes | 2 / 1 | 2 / 2 |
| Wiki pages verified | 116 | 106 |
| Open reviews | 0 | 0 |
| New global findings | 0 | 0 |

The API upgrade guide retained the effect of leaving the old webhook endpoint enabled. The guide to automatic payment methods keeps the May and November parameter names side by side. It does not infer a change date. The [additional evidence](source-generation/supplementary-comparisons.json) also checks the XML and PHP class names in two Adobe recipes. A cookbook index and seven SuiteSync migration pages remain navigation links outside factual attachments. The migration links preserve the account and workflow conditions. No selector or REST-reference job entered this batch.

The [promotion record](source-generation/promotion/results.json) covers all 106 changed wiki files, including the shared catalog and log checks. All 66 deliberate navigation defects were detected. Scoped wiki validation passed. The 11 existing global findings remained unchanged. All 121 focused tests passed. The full suite ran 908 tests and retained the same six GitHub registry failures. Review and evidence checks measure ingestion quality. Answer accuracy and query latency were not benchmarked.

## Reproducing the checks

Run `python3 -B tracking/ingest/stripe/stripe-campaign-48/verify.py` at this local checkpoint to validate the evidence and review chain. Run `python3 -B tracking/ingest/stripe/stripe-campaign-48/compare.py` to reproduce [the comparison](comparison.json) from recorded events without further model calls.

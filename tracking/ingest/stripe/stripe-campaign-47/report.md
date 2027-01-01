# Stripe S47 live ingestion compared with S46

26 December 2026 · [Scope](dispatch-contract.md) · [S46 baseline](../stripe-campaign-46/report.md) · [Metrics](metrics.json) · [Comparison](comparison.json) · [Installation](source-generation/promotion/results.json)

**S47 took 67m 34s for 100 captures, 40m 21s longer than S46.** The two coordinator changes ran successfully. This round provides no evidence of an overall speedup. Coordinator time outside the five measured phases grew by 14.2 seconds, accounting for 0.6% of the increase. Expanded source audits and the merge phase together accounted for 50.8%. The rest came mainly from longer classification and drafting.

**The live local wiki is updated.** Queue positions 4,001–4,100 produced 91 new source pages, two updated Terminal sources and seven navigation links. Three links share a page with factual work and four are on separate pages. The [plan](source-generation/promotion/plan.json) also covers 12 concepts, three earlier guides with corresponding warnings, two catalogs and two logs. That is 116 wiki paths in total. The four new topics cover Terraform, testing, Treasury for businesses and Treasury for platforms. The catalog now has 2,161 Stripe sources.

The [checkpoint](../remaining-ingestion/progress.json) records 4,612 of 4,777 captures settled and 165 remaining. Only the S47 row changed. S48 is queued and the campaign is paused. No collection, commit or push was performed for S47.

## Measured speed

Both rounds ran staged classification, routing, drafting and independent review. Elapsed time runs from activation through validated local installation, including waiting, retries, corrections and rechecks. It excludes reporting. S47 ran from 12:38:22 to 13:45:56 in Shanghai. All times below come from the saved [S46](../stripe-campaign-46/events.jsonl) and [S47](events.jsonl) runs. The earlier offline replay contributes no timing estimates.

| Workload and speed | S46 | S47 |
| --- | ---: | ---: |
| Raw bytes | 1,239,732 | 1,506,838 |
| Raw lines | 16,016 | 27,349 |
| Factual contributions / navigation only | 73 / 27 | 93 / 7 |
| Captures per minute end to end | 3.67 | 1.48 |
| Raw bytes per second end to end | 759 | 372 |
| Factual contributions per minute end to end | 2.68 | 1.38 |
| Approvals per minute during drafting | 8.40 | 4.69 |
| Mean concurrent calls during classification | 9.76 | 9.60 |
| Mean concurrent calls during drafting | 9.42 | 8.66 |

| Phase | S46 | S47 | Change |
| --- | ---: | ---: | ---: |
| Classification and full review | 682.8 s | 1,189.8 s | +507.0 s |
| Independent classification audits | 39.6 s | 41.6 s | +2.0 s |
| Drafting, review and corrections | 521.5 s | 1,189.6 s | +668.1 s |
| Independent source audits | 27.5 s | 669.7 s | +642.1 s |
| Merge review including any rechecks | 262.6 s | 850.6 s | +588.0 s |
| Coordinator outside these phases | 98.7 s | 112.9 s | +14.2 s |
| **Total** | 1,632.7 s | 4,054.2 s | +2,421.4 s |

S47 needed 20 more factual contributions and processed 24.8% more factual bytes (1,450,721 versus 1,162,129). Even after accounting for the number of drafts, approvals per drafting minute fell 44.1%. Classification was slower before fallback, while an average of 9.60 calls were already active. Average call duration rose in every role below. These measurements include differences in content, retries and service conditions. The two batches do not isolate the effect of the scheduling changes.

| Successful call | S46 calls | S47 calls | S46 mean | S47 mean |
| --- | ---: | ---: | ---: | ---: |
| Classification | 101 | 116 | 32.6 s | 50.8 s |
| Classification review | 101 | 115 | 25.7 s | 44.1 s |
| Earlier-guide check | 36 | 10 | 25.2 s | 42.4 s |
| Coverage check | 1 | 2 | 21.7 s | 37.1 s |
| Draft | 75 | 105 | 40.0 s | 54.3 s |
| Draft review | 75 | 105 | 25.5 s | 45.3 s |
| Merge review | 33 | 25 | 25.9 s | 44.0 s |

The [scheduler](scheduler-audit.json) recorded 586 attempts, 576 completed calls and ten recovered transport failures, including two audit timeouts. The first failure during drafting reduced the shared limit from ten to eight for the remaining 37m 14s. Nine existing calls took 4.7 seconds to drain to eight. The scheduler admitted 242 calls under the reduced limit and zero calls over the active limit. S46 completed 428 calls with no fallback or transport retry. The means above cover successful calls only. Concurrent call durations cannot be added to obtain wall time.

## What the two optimizations did

**1. Share idle slots with routing checks.** The [admission checks](coordination.py) verified 11 orders. Ten compared earlier guides, and one checked coverage. The latter required a second review to distinguish the Terminal migration selector's canonical URLs from the Markdown fetch URLs. At most two comparisons were active together. No order needed a borrowed third slot. The new capacity was available but the run did not exercise it beyond the previous two-slot allowance.

After the fixed classification audits, outstanding reviews occupied 26.0 seconds versus 42.7 seconds in S46. There were only 12 routing calls versus 37. The remaining time in that interval rose from 1.8 to 43.5 seconds. This included [refreshing the baseline](preflight/baseline-refresh.json) after nine unrelated PayPal and shared-log changes, repeating the routing checks and preserving the latest log. The [checkout check](preflight/checkout-refresh.json) later confirmed the refreshed inventory. Overall, drafting started 69.5 seconds after the classification audit, up from 44.5 seconds.

**2. Prepare conflicting claims while drafting.** The [initial comparison record](source-generation/audit-expansion/original-preparation.json) included 92 of 93 contributions before drafting closed and all 93 before the source audit. Two audit corrections invalidated their earlier entries. Of the [final versions](source-generation/conflict-preparation.json), 90 were ready before drafting closed and 91 before the audit. Total recorded indexing work was 0.402 seconds. The first comparison was ready 29m 29s before the first merge review.

The automatic patterns raised one group. Seven broader questions covered readers, testing, eligibility, ownership, timing, balances and platform programs. Reviewers recorded a decision on all eight. The [Terminal](source-generation/terminal-comparison.json) and [complaints](source-generation/complaints-comparison.json) comparisons preserved differing qualifications. Independent review of the merged pages still found two additional conflicts. Preparation alone did not settle them.

| Coordinator interval | S46 | S47 | Change |
| --- | ---: | ---: | ---: |
| Activation to classification | 35.5 s | 23.3 s | -12.1 s |
| Classification to audit | 0.0 s | 0.0 s | +0.0 s |
| **Classification audit to drafting** | 44.5 s | 69.5 s | +25.0 s |
| Drafting to audit | 0.7 s | 0.3 s | -0.3 s |
| **Source audit to merge review** | 5.7 s | 6.1 s | +0.4 s |
| Final checks and installation | 12.4 s | 13.6 s | +1.2 s |
| **Coordinator alone** | 98.7 s | 112.9 s | +14.2 s |
| Coordinator plus merge review | 361.3 s | 963.5 s | +602.2 s |

Coordinator time is elapsed time outside classification, classification audit, drafting, source audit and combined review. It includes waits, checks and installation. The last row adds the entire merge phase, including time between review waves. It is an alternative total and should not be added to the phase table.

| Review and rework | S46 | S47 |
| --- | ---: | ---: |
| Independent review waves | 2 | 2 |
| Review elapsed time | 120.1 s | 232.7 s |
| Between waves, including investigation and revalidation | 142.5 s | 618.0 s |
| Destinations prepared before drafting closed | 96 | 106 |

The 618.0-second gap ran from the first decision at 13:33:45 to renewed review at 13:44:03. It includes my time investigating the conflicting passages, preparing linked warnings and rebuilding and validating the affected pages. The log does not separate each activity. The final rebuild took 0.77 seconds and staged validation took 5.15 seconds. **The gap alone was 10m 18s** and is included in the reported time. Independent calls occupied 232.7 seconds across the two review waves.

## Knowledge quality

| Review measure | S46 | S47 |
| --- | ---: | ---: |
| First-pass classifications | 99/100 | 84/100 |
| First-pass drafts | 71/73 (97.3%) | 82/93 (88.2%) |
| Final independent audits, classification / source | 3 / 3 | 3 / 93 |
| Located quotations in classifications / drafts | 494 / 364 | 497 / 465 |
| Merge findings / targets requiring changes | 6 / 2 | 2 / 1 |
| Wiki pages verified | 104 | 116 |
| Open reviews | 0 | 0 |
| New global findings | 0 | 0 |

First-pass drafts count approved versions that survived all corrections. In S47, draft reviewers initially accepted 83 of 93 on the first attempt. The subsequent audit changed one of those and one already revised draft, leaving 82 original first attempts in the wiki. All 105 rendered candidates passed [format checks](preflight-results.json) before review. A successful format check says nothing about the accuracy of a condition or actor.

**Source audit.** All three fixed classification samples passed. One of the three fixed source samples was partial, so the coordinator expanded the [source audit](source-generation/audit-expansion/results.json) to all 93 factual contributions. Two needed correction. Both received fresh drafting, review and audit, and all 93 final versions passed. S46 audited three sources after its individual draft reviews. Differences in audit coverage and subject matter prevent a claim of equivalent accuracy. No downstream query benchmark ran.

- The [Terminal quickstart](../../../../wiki/sources/source-stripe-terminal-quickstart.md) now assigns the connected-account fee check before manual capture to the integrator.
- The [legacy connected-account guide](../../../../wiki/sources/source-stripe-treasury-connect-legacy-v1-account-management-connected-accounts.md) now requires confirmation that Treasury and every additionally requested capability are active. The expanded audit caught this second omission.

**Merge review.** The [first plan](source-generation/promotion/first-plan.json) required 17 independent groups. The reviewer of [Treasury money movement](../../../../wiki/concepts/stripe-treasury-money-movement.md) flagged two disagreements across the November captures. We preserved each guide's scope and linked both sides on five sources and two concepts.

- The legacy payouts guide gives a general two-hour standard manual payout estimate. Two timing guides give one business day. Instant estimates of 30 minutes and one hour overlap. The wiki keeps the standard timing discrepancy open.
- The mixed-version guide uses `transaction_purpose` for ACH payroll on v2 OutboundPayments. The [v2 guide](../../../../wiki/concepts/stripe-money-management-v2.md) distinguishes that field on Payout Intents from `purpose` on Outbound Payments. The wiki leaves the applicable field unresolved.

Eight affected groups were reviewed again or newly reviewed, including an earlier dependent guide. Fourteen unaffected approvals were retained. All 22 [final groups](source-generation/promotion/independent-merge-audit.json) passed. Zero outstanding editorial reviews means the differences are documented. The underlying provider discrepancies still require verification before use.

## Verification and limits

- The [launcher](preflight/launcher.json) passed in 0.322 seconds. The [index scan](preflight/timing.json) completed 0.049 seconds after activation. Of 116 repeated whole-page destinations, one affected S47. Both entries were preserved by linking one to the existing [Overview heading](preflight/index-anchor.json). The [staged scan](preflight/staged.json) showed zero affected duplicates and 115 unrelated repeats.
- All four selectors received full classification. Three remained navigation only and one contained factual guidance. Twelve label occurrences point to [ten distinct variants missing from the collection](variant-gaps.json). No missing body was inferred. All seven navigation parents passed and all 94 deliberate [navigation defects](navigation-tests.json) were detected.
- The verifier checked 100 raw identities, all 116 wiki paths and the closed checkpoint. Validation passed on 114 typed pages. The existing 11 PayPal findings were unchanged. All 108 focused tests passed. The 886-test suite retained the same six GitHub registry failures as S46. All 446 files in the S46 control were unchanged.
- At this checkpoint, run `python3 -B tracking/ingest/stripe/stripe-campaign-47/verify.py` to verify the installed round and `python3 -B tracking/ingest/stripe/stripe-campaign-47/compare.py` to reproduce the [comparison](comparison.json) from saved evidence.

## Priority before S48

Keep the 10/8 limit and independent review. First, check who performs each action, the prerequisites and any version restrictions in the initial answers and source drafts. Test that change against the two audit failures. Second, prepare side-by-side evidence for payment timing and request fields as soon as both sources are approved. Have the coordinator prepare provisional warnings while other work continues, then require the same independent approval. Replay the two S47 and six S46 findings before adopting a change. A higher concurrency limit would leave the 10m 18s between review waves untouched.

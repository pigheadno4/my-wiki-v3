# Stripe S46 live ingestion compared with S45

22 December 2026 · [Scope](dispatch-contract.md) · [Preflight rules](../../../../rules/psp/stripe.md#stripe-round-preflight) · [S45 control](../stripe-campaign-45/report.md) · [Measured times](metrics.json) · [Comparison](comparison.json) · [Local installation](source-generation/promotion/results.json)

**S46 finished 100 captures in 27m 13s, 6m 59s faster than S45 (20.4% less time).** Drafting and full review improved from 6.61 to 8.40 approvals per minute. Across the whole round, factual contributions per minute were nearly flat at 2.68 versus 2.72. S46 processed more bytes but needed 20 fewer drafts. It also avoided the service retries seen in S45. These batches cannot isolate the effect of either preflight check or the concurrency limit.

The [closed round](status.json) covers queue positions 3,901–4,000. The coordinator created **51 sources**, updated 22 earlier sources with dated evidence and added 27 navigation links. Nine navigation entries share a page with a factual contribution. The other 18 are on separate pages. Seven topics, two earlier guides with corresponding warnings, two catalogs and two logs bring the total to **104 changed wiki paths**. The Stripe company page gained 25 missing links to existing guides, counted separately from new sources. The catalog now has **2,070 Stripe sources**.

The [campaign checkpoint](../remaining-ingestion/progress.json) records 4,512 of 4,777 November captures settled, with 265 remaining. Only S46 changed in the round ledger. S47 remains queued. No collection, commit or push occurred.

## Workload and observed speed

Both rounds used staged classification, audit, routing and drafting with full independent review. The elapsed interval starts at activation and ends at validated local installation. It includes startup, waits, retries, corrections and rechecks. It excludes reporting. The comparison uses the actual [S45 timings](../stripe-campaign-45/metrics.json) and the [S46 event record](events.jsonl). No simulated schedules enter these figures.

| Workload and speed | S45 | S46 |
| --- | ---: | ---: |
| Raw bytes | 936,163 | 1,239,732 |
| Raw lines | 16,478 | 16,016 |
| Factual contributions / navigation only | 93 / 7 | 73 / 27 |
| Captures per minute end to end | 2.92 | 3.67 |
| Raw bytes per second end to end | 456 | 759 |
| Factual contributions per minute end to end | 2.72 | 2.68 |
| Approvals per minute during drafting | 6.61 | 8.40 |
| Mean concurrent calls during classification | 7.67 | 9.76 |
| Mean concurrent calls during drafting | 8.35 | 9.42 |

| Phase | S45 | S46 | Change |
| --- | ---: | ---: | ---: |
| Classification and full review | 868.5 s | 682.8 s | -185.7 s |
| Independent classification audits | 50.4 s | 39.6 s | -10.8 s |
| Drafting, review and corrections | 843.9 s | 521.5 s | -322.4 s |
| Independent source audits | 44.6 s | 27.5 s | -17.0 s |
| Merge review including any rechecks | 127.5 s | 262.6 s | +135.1 s |
| Coordinator outside these phases | 117.0 s | 98.7 s | -18.3 s |
| **Total** | 2,051.8 s | 1,632.7 s | -419.1 s |

The [scheduler audit](scheduler-audit.json) shows 428 calls, peak concurrency 10, no fallback, no transport retries and no admissions over the active limit. The longest call lasted 58.2 seconds. [S45](../stripe-campaign-45/scheduler-audit.json) had 444 attempts, including ten recovered failures and 379 starts at eight slots. The S46 factual captures contained 1,162,129 bytes versus 911,639 in S45. Bytes indicate workload size, with no adjustment for tables, examples or complexity.

## Startup and coordinator time

The [launcher handshake](preflight/launcher.json) passed in 0.254 seconds before dispatch. The [initial index scan](preflight/index-scan.json) finished writing 0.102 seconds after activation, including process startup. The [timing record](preflight/timing.json) separates the two measurements. Neither check needed recovery.

The initial scan found 116 repeated whole-page source destinations. None affected the 91 destinations selected for S46. The [proposed](preflight/proposed.json) and [approved](preflight/approved.json) checks covered all 100 routes, including navigation parents. The [staged rescan](preflight/staged.json) found the same 116 unrelated repeats and no affected duplicate. No index repair was needed. S45 had both launcher recovery and a late duplicate repair.

| Coordinator interval | S45 | S46 | Change |
| --- | ---: | ---: | ---: |
| Activation to classification | 47.8 s | 35.5 s | -12.3 s |
| Classification to audit | 0.0 s | 0.0 s | 0.0 s |
| **Classification audit to drafting** | 6.3 s | 44.5 s | +38.3 s |
| Drafting to audit | 0.9 s | 0.7 s | -0.2 s |
| **Source audit to merge review** | 50.3 s | 5.7 s | -44.6 s |
| Final checks and installation | 11.9 s | 12.4 s | +0.5 s |
| **Coordinator alone** | 117.0 s | 98.7 s | -18.3 s |
| Coordinator plus merge review | 244.6 s | 361.3 s | +116.7 s |

Coordinator time includes intervals outside the five processing and review phases. It fell 15.7% in seconds, while its share rose from 5.7% to 6.0% of a shorter run. Of the 44.5 seconds after the classification audits, 42.7 seconds overlapped outstanding checks against earlier guides. S46 had [36 earlier-guide comparisons](overlap-decisions.json) and one additional coverage review, versus two and three respectively in S45. The [routing analysis](preflight-results.json) shows that the helper identified 9 of 27 navigation parents. The coordinator supplied the other candidates before dispatch. No approved route needed a late change.

The coordinator prepared 96 distinct targets before the final draft approval. Concurrent preparation is counted within drafting. Including merge review, coordinator time rose **47.7%** to 361.3 seconds, or 22.1% of elapsed time. S46 spent 52.9 seconds on the first review wave, 142.5 seconds reconciling findings and preparing the next wave, and 67.2 seconds on rechecks. The corresponding S45 times were 58.2, 42.6 and 26.7 seconds. The interval between waves includes coordinator investigation, edits and validation.

## Knowledge quality

| Review measure | S45 | S46 |
| --- | ---: | ---: |
| First-pass classifications | 92/100 | 99/100 |
| First-pass drafts | 90/93 (96.8%) | 71/73 (97.3%) |
| Independent fixed audit passes | 6/6 | 6/6 |
| Located quotations in classifications / drafts | 494 / 459 | 494 / 364 |
| Merge findings / targets requiring changes | 2 / 2 | 6 / 2 |
| Wiki pages verified | 114 | 104 |
| Open reviews | 0 | 0 |
| New global findings | 0 | 0 |

All 100 captures took the full semantic classification path. The [24 selectors](variant-gaps.json) were Tax and Terminal pages outside the approved Stripe Apps shortcut. Their 277 distinct query variants were absent from the November inventory. The wiki preserves their labels, query strings and missing status as navigation. Their implementation details remain unverified. Three more captures had adequate existing coverage. All 27 stayed outside factual attachments.

The classification correction restored a warning about what expiration of a tax registration does and does not do. Independent source reviewers corrected the exclusive-tax description and separated partner hardware integrations from support for third-party payment readers. All 75 rendered draft attempts passed format checks before independent review. The [classification audits](coordinator-audits.json) and [source audits](source-generation/coordinator-audits.json) passed on their fixed samples. The coordinator separately checked Payment Links and Taxually against the complete captures.

### Six findings from combining individually approved drafts

The [first merge review](source-generation/promotion/independent-merge-audit.json) held both shared topics. The coordinator reconciled the approved evidence on 12 source pages and two concepts. The second wave obtained 15 fresh decisions, including a dependent earlier guide. Fourteen unchanged approvals were reused. All 29 final groups passed. An approved warning records the disagreement while leaving the real-world answer open where the captures conflict.

| Topic | What the wiki now preserves |
| --- | --- |
| [IOSS threshold](../../../../wiki/sources/source-stripe-tax-physical-goods.md) | The physical goods guide excluded exactly €150. The registration and EU guides included it. |
| [Shipping origin](../../../../wiki/sources/source-stripe-tax-standalone-tax-api.md) | The Naperville example used the Illinois origin. The ship-from rules listed no Illinois exception for this Florida business scenario. |
| [Zero tax](../../../../wiki/sources/source-stripe-tax-tax-for-platforms.md) | The platform guide’s registration check is qualified by a second possible cause of `not_collecting`, an explicit Nontaxable product code. |
| [V660p status](../../../../wiki/sources/source-stripe-terminal-setup-v660p.md) | US general availability in the setup guide conflicts with US public preview in two other November captures. |
| [Mexico](../../../../wiki/sources/source-stripe-terminal-global-availability.md) | The global guide marked Tap to Pay only. The reader guide listed S710 and WisePad 3 in public preview. |
| [Battery guidance](../../../../wiki/concepts/stripe-terminal.md) | The model guide documented eight hours before first use and warned about prolonged time below 10%. The comparison guide alone left these points unconfirmed. |

The [navigation tests](navigation-tests.json) caught all 1,045 individual mutations. The S41 regression also caught all four historical defects and 324 mutations. The final check retained earlier source content, canonical identities and all 100 raw hashes. The scoped validator passed 102 typed pages. The Stripe index and root log passed separate checks. All 94 targeted tests passed. The 878-test suite reproduced the same six GitHub registry failures as S45. Global wiki validation retained 11 existing PayPal findings, with no new findings. All 446 saved S45 evidence files matched their pre-run hashes.

These results support comparable final ingestion quality. The 200 [classification answers](actual-query-answers.json) are part of triage. The run did not test downstream query quality or latency.

## Recommendation before S47

Keep both preflight checks and the ten-slot ceiling with fallback to eight. Prioritize the merge interval. While drafting continues, prepare the relevant passages and source links side by side for claims about thresholds, regional eligibility, limits and status. Keep final decisions with the independent reviewers after the source audit. Test the change by replaying these six findings and checking whether the 142.5-second interval shrinks. For rounds with many earlier-guide matches, let pending comparisons take idle slots once classification winds down, within the same overall ceiling.

## Reproduce at the S46 checkpoint

From the repository root, these checks read local records without model calls.

```sh
python3 tracking/ingest/stripe/stripe-campaign-46/verify.py
python3 tracking/ingest/stripe/stripe-campaign-46/compare.py
```

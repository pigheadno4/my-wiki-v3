# Stripe S44 live ingestion compared with S43

22 December 2026 · [Scope](dispatch-contract.md) · [Local results](source-generation/promotion/results.json) · [Metrics](metrics.json) · [Events](events.jsonl) · [S43 control](../stripe-campaign-43/report.md)

**S44 finished 100 captures in 17m 49s, down 30.5% from 25m 39s in S43.** The two handoffs we targeted took 11.1 seconds together, down from 115.9 seconds. Both rounds passed all six fixed audits and closed with zero outstanding reviews. The lower elapsed time reflects a lighter workload as well as shorter handoffs. S44 required 47 drafts versus 95, and approvals per minute during drafting fell 4.8%.

The [local checkpoint](../remaining-ingestion/progress.json) closes queue positions 3,701–3,800. The coordinator installed 47 new factual sources, added matching warnings to six earlier guides, updated nine concepts including eight new ones, and updated four catalogs and logs. The 53 navigation-only captures are linked on four of the new sources. There are now 1,927 Stripe sources. The [outcomes](jobs.json) and [checklists](checklist.json) cover all 100 jobs. The November collection has 4,312 of 4,777 captures settled, including navigation references. The campaign is paused before S45 with 465 remaining. No new collection, commit or push occurred in S44.

## What changed

The [ingestion rules](../../../../rules/ingest.md#check-the-destination-before-drafting) and [Stripe settings](../../../../rules/psp/stripe.md#stripe-coordinator-and-merge-checks) move two checks earlier. The [S43 replay](../classification-pilot/runs/2026-12-22-s43-preflight/results.json) reused the original evidence. It made no model calls or wiki changes. Its runtime of 0.051 seconds excludes index construction and cannot estimate the time a live rerun would have taken.

1. **Find a suitable parent during classification.** The [routing helper](../../../../scripts/stripe_ingest_routing.py) recovered the missing Android payment UI overview from the pinned S43 baseline. In S44 it supplied the eventual parent for 52 of 53 navigation pages. For the [backend example](early-routing/stripe-apps-back-end-app-example.json), the coordinator supplied the backend guide alongside the broader Apps overview. All 53 accepted owners were available in the first classification order. Reviewers verified their scope and the coordinator checked their final factual approvals. There were no late reroutes.
2. **Validate each rendered draft before review.** The [validator](../../../../scripts/validate_wiki.py) found both reserved markers at lines 20 and 29 of the original S43 SDK versioning draft. The other 94 original drafts and all 95 final versions passed. S44 checked all 48 rendered source and concept proposals, including one revision, before independent review. The [check records](preflight-results.json) show zero format errors. The checks took 0.032 seconds summed across attempts, excluding index construction. No S44 draft needed a late formatting repair, so S43 provides the positive test for this check.

## Time and workload

Both rounds used the same model, a shared ten-call ceiling and fallback to eight. Classification and its audits finished before drafting. The [scheduler audit](scheduler-audit.json) recorded 326 calls with a peak of ten, a longest call of 65.0 seconds, no failures and no fallback. The 47 drafts had distinct destinations. A single coordinator applied the approved pages locally.

Timing covers activation through live validation, including waits and corrections. It excludes rule development, historical replay and report writing. The S43 comparison was recomputed from its event log and checked against the saved metrics. Differences use unrounded timings.

| Phase | S43 | S44 | Change |
| --- | ---: | ---: | ---: |
| Classification and full review | 626.7 s | 605.1 s | -21.6 s |
| Independent classification audits | 23.6 s | 24.0 s | +0.4 s |
| Drafting, review and corrections | 553.4 s | 287.7 s | -265.7 s |
| Independent source audits | 26.2 s | 24.9 s | -1.3 s |
| Merge review including any rechecks | 121.3 s | 78.8 s | -42.5 s |
| Coordinator outside these phases | 187.4 s | 48.6 s | -138.8 s |
| **Total** | 1,538.6 s | 1,069.1 s | -469.5 s |

| Workload and speed | S43 | S44 |
| --- | ---: | ---: |
| Raw bytes | 1,187,103 | 414,759 |
| Raw lines | 14,833 | 7,088 |
| Factual contributions / navigation only | 95 / 5 | 47 / 53 |
| Captures per minute end to end | 3.90 | 5.61 |
| Raw bytes per second end to end | 772 | 388 |
| Factual contributions per minute end to end | 3.70 | 2.64 |
| Approvals per minute during drafting | 10.30 | 9.80 |
| Mean concurrent calls during classification | 9.32 | 9.34 |
| Mean concurrent calls during drafting | 9.49 | 9.15 |

The shorter drafting phase accounts for 265.7 seconds of the 469.5-second reduction. S44 contained 65.1% fewer bytes. Captures per minute increased 43.9%, while drafting throughput declined from 10.30 to 9.80 approvals per minute. These are two live batches with different content. A same-input comparison would be needed to isolate the effect of the rule changes.

## Coordinator and merge review

Coordinator time measures elapsed time outside the five processing and review windows above. It includes handoffs, waiting, final checks and installation. Work done concurrently during those windows is excluded. This is a wall-clock measure rather than CPU usage.

| Coordinator interval | S43 | S44 | Change |
| --- | ---: | ---: | ---: |
| Activation to classification | 60.2 s | 25.2 s | -35.1 s |
| Classification to audit | 0.0 s | 0.0 s | +0.0 s |
| **Classification audit to drafting** | 73.8 s | 6.4 s | -67.5 s |
| Drafting to audit | 0.6 s | 0.9 s | +0.2 s |
| **Source audit to merge review** | 42.0 s | 4.7 s | -37.3 s |
| Final checks and installation | 10.7 s | 11.5 s | +0.8 s |
| **Coordinator alone** | 187.4 s | 48.6 s | -138.8 s |
| Coordinator plus merge review | 308.7 s | 127.4 s | -181.4 s |

Coordinator time dropped 74.1%, from 12.2% to 4.5% of elapsed time. The two targeted handoffs fell 90.5%, accounting for 104.8 seconds of the 138.8-second coordinator reduction. Faster activation accounted for another 35.1 seconds. Including merge review, coordinator and merge time fell 58.7%.

The coordinator prepared 59 of 62 source and concept destinations before the last draft cleared. The [merge audit](source-generation/promotion/independent-merge-audit.json) covers 43 unchanged individual approvals, 19 independent merge targets and four [catalog and log checks](source-generation/promotion/catalog-verification.json). The 19 targets comprise nine concepts, four sources with both factual and navigation additions and six earlier guides with new warnings.

Initial merge review took 48.0 seconds. One [service-principals correction](source-generation/promotion/reconciled/stripe-service-principals.json) clarified that Workload Identity Federation was the only authentication method in the private preview. The change preserved the evidence without implying that support ended after preview. Rebuilding and checking dependencies took 4.6 seconds. A fresh review of the corrected concept took 26.2 seconds. All 18 other approvals were reused.

## Knowledge quality

| Review measure | S43 | S44 |
| --- | ---: | ---: |
| First-pass classifications | 95/100 | 99/100 |
| First-pass drafts | 91/95 (95.8%) | 46/47 (97.9%) |
| Independent fixed audit passes | 6/6 | 6/6 |
| Located quotations in classifications / drafts | 493 / 466 | 496 / 229 |
| Merge findings / targets requiring changes | 2 / 1 | 1 / 1 |
| Wiki pages verified | 114 | 66 |
| Open reviews | 0 | 0 |
| New global findings | 0 | 0 |

Each classification and each factual draft received a full independent review. [Classification audits](coordinator-audits.json) covered Signals, SEPA Debit and Box. [Source audits](source-generation/coordinator-audits.json) covered Signals, SEPA Debit and Open USD. The coordinator separately checked Signals and Open USD against their full raw captures. The two [overlap decisions](overlap-decisions.json) distinguish the stablecoin payments directory from a checkout guide, and Stripe Apps managed keys from the earlier account-owner material.

- A [backend review](attempts/stripe-apps-build-backend.json) restored the API version boundary for installation event names. The old names applied to versions before 2026-09-30.
- A [source review](source-generation/attempts/stablecoins-availability.json) separated USDP as an asset from Polygon as a USDC network. The [availability matrix](../../../../wiki/sources/source-stripe-stablecoins-availability.md) and [direct checkout guide](../../../../wiki/sources/source-stripe-stablecoin-payments.md) differ. Omission from a table does not prove removal or account eligibility.
- Six earlier sources now carry the corresponding warnings about Alipay disputes, Bancontact limits and refunds, giropay availability, Multibanco refunds, stablecoin payment support and Stripe Apps uninstall paths. Each insertion was reviewed against the older page, new evidence and shared topic. The [verification script](verify.py) removes each warning in memory and compares the remaining text with the prior hash. The underlying discrepancies remain visible.

The [variant inventory](variant-gaps.json) records 48 component selectors and one backend example selector. All 104 linked variants were absent from the November collection. The [component library](../../../../wiki/sources/source-stripe-apps-components.md) and [backend guide](../../../../wiki/sources/source-stripe-apps-build-backend.md) preserve exact labels and queries as navigation. The missing implementations remain unverified.

The [navigation tests](navigation-tests.json) caught all 675 single changes to captions, links, scope terms, labels, queries and collection status. The S41 regression also caught all four historical defects and 324 individual mutations. All 64 typed pages passed scoped validation. The two untyped catalogs or logs passed their separate checks. All 11 existing PayPal validation findings were unchanged. Comparing the complete wiki inventory with the original plus the approved changes found no other writes. Only S44 changed in the round ledger.

All 142 targeted tests passed, including seven [new checks](../../../../tests/test_stripe_ingest_preflight.py). The full suite ran 868 tests with the same six GitHub registry failures as S43. The [results](source-generation/promotion/results.json) retain the exact case identifiers.

- `test_adyen_postman_has_reviewed_checkout_terminal_policy`
- `test_braintree_graphql_api_has_reviewed_commit_policy`
- `test_native_sdks_use_tagged_tree_profiles` for Stripe iOS and Android
- `test_paypal_messages_ios_uses_the_reviewed_release_capsule`
- `test_registry_matches_appendix_a_inventory_and_collection_cadence`

The review results support comparable ingestion quality. The 200 [classification answers](actual-query-answers.json) were part of triage. S44 did not benchmark downstream query accuracy or latency.

## Next experiment

**Keep the two early checks. Test selector classification before adding concurrency.** Classification alone took 605.1 seconds or 56.6% of S44. The 49 selectors contributed 28,183 bytes (6.8% of the input) and consumed 2,853.3 of 5,607.8 seconds (50.9%) summed across classification and review calls. These overlapping durations measure work across slots and cannot be subtracted directly from elapsed time.

Replay the same 49 selectors offline with smaller orders that include the full raw page, verified candidate parents, extracted variant metadata and the two questions. Keep one independent review per capture. Include controls with deprecations, eligibility conditions, preview restrictions and competing parents. Compare measured time with the existing orders. Require preservation of all 104 labels, URLs and collection gaps, correct ownership and zero missed substantive rules before changing live behavior.

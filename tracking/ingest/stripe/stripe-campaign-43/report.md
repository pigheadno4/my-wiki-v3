# Stripe S43 live ingestion compared with S42

21 December 2026 · [Scope](dispatch-contract.md) · [Local results](source-generation/promotion/results.json) · [Timing](metrics.json) · [Events](events.jsonl) · [S42 live control](../stripe-campaign-42/report.md)

**S43 completed 100 captures in 25m 39s, 3m 26s faster than S42.** It delivered 95 reviewed factual contributions, up from 64. Initial classification saved 255 seconds and merge review saved 44 seconds. Coordinator time increased by 56 seconds. The batches differed in content, contention and service availability, so the time saved cannot be attributed to the scheduler alone.

The [local checkpoint](../remaining-ingestion/progress.json) closes positions 3,601–3,700. S43 added 91 source pages, updated four existing factual sources and kept five captures as navigation only. It updated 13 concepts, including six new ones, and brought the Stripe catalog to 1,880 sources. All 100 captures have [outcomes](jobs.json) and [completed checklists](checklist.json). Across the November collection, 4,212 of 4,777 are settled. The campaign is paused before S44 with 565 remaining. No collection, commit or push was performed.

## Wall time and workload

Both live runs used the same ten-call ceiling with fallback to eight. Timing covers activation through local validation, including corrections and waits. Rule development, prior-round tests and writing the report are outside this interval. The [metrics](metrics.json) reconstruct S42 from its existing records and check the totals against the saved control.

| Phase | S42 | S43 | Change |
| --- | ---: | ---: | ---: |
| Initial classification and full review | 881.5 s | 626.7 s | −254.8 s |
| Fixed classification audits | 22.1 s | 23.6 s | +1.5 s |
| Drafting, full review and corrections | 517.5 s | 553.4 s | +35.9 s |
| Fixed source audits | 27.0 s | 26.2 s | −0.8 s |
| Merge review through final recheck | 165.3 s | 121.3 s | −44.0 s |
| Coordinator outside those phases | 131.4 s | 187.4 s | +56.0 s |
| **Activation through validation** | **1,744.8 s** | **1,538.6 s** | **−206.2 s** |

| Workload and rate | S42 | S43 |
| --- | ---: | ---: |
| Raw bytes | 1,043,268 | 1,187,103 |
| Raw lines | 22,280 | 14,833 |
| Factual contributions / navigation only | 64 / 36 | 95 / 5 |
| Captures per minute overall | 3.44 | 3.90 |
| Raw bytes per second overall | 598 | 772 |
| Factual contributions per minute overall | 2.20 | 3.70 |
| Approvals per minute during drafting | 7.42 | 10.30 |
| Mean active calls during classification | 7.65 | 9.32 |
| Mean active calls during drafting | 7.57 | 9.49 |

Drafting delivered 48.4% more approvals in 6.9% more time. Its approval rate rose 38.8%. The overall rate of captures rose 13.4%, equivalent to an 11.8% reduction in elapsed time.

## Coordinator and merge review

The coordinator measure counts elapsed time outside the five review and drafting windows. It includes serial handoffs, routing decisions, waiting during those intervals, checks and installation. It excludes concurrent preparation and does not measure CPU usage.

| Coordinator interval | S42 | S43 |
| --- | ---: | ---: |
| Activation and preparation | 101.0 s | 60.2 s |
| Classification audit end to drafting | 9.4 s | 73.8 s |
| Other handoffs, assembly and pre-merge checks | 5.1 s | 42.6 s |
| Final checks, installation and validation | 16.0 s | 10.7 s |
| **Coordinator alone** | **131.4 s** | **187.4 s** |
| **Coordinator plus full merge window** | **296.7 s** | **308.7 s** |

Coordinator time grew 42.6%, from 7.5% to 12.2% of total elapsed time. Including merge review, the increase was 4.0%. Two intervals explain the increase.

- The [Android SDK directory](android-route.json) lacked a suitable source among its suggested destinations. The coordinator located the in-app payments overview and a fresh full review verified the route. The 73.8-second interval includes that review and the final routing checks.
- Staged validation found two uses of a reserved placeholder copied from Stripe’s SDK tables. The [correction](source-generation/promotion/reconciled/source-stripe-sdks-versioning.json) conveys that the versions were undetermined and preserves the conflicting .NET 9 dates. The 42.0 seconds from source audit to merge include the first validation, correction, repeat validation and review dispatch.

The coordinator had prepared 108 of 110 source and concept pages before the final draft cleared, compared with 99 of 101 in S42. Final composition took 0.4 seconds, successful staged validation 4.1 seconds and live validation 7.6 seconds. The [merge audit](source-generation/promotion/independent-merge-audit.json) covers 82 unchanged individually approved source drafts, 21 independently reviewed merge targets and 11 exact checks for two navigation inserts, five reciprocal citations and four catalogs or logs.

The first ten merge calls took 26.9 seconds. Resolving two conflicts, checking dependencies, rebuilding and dispatching the recheck took 61.8 seconds. Twelve fresh rechecks took 32.7 seconds. Nine unchanged approvals were reused. Total fresh merge calls fell from 37 to 22. The [dependencies](source-generation/promotion/dependencies.json) retain the evidence and output hashes.

## What the three scheduling changes demonstrated

The [shared rules](../../../../rules/ingest.md#scheduling-an-approved-parallel-round), [Stripe settings](../../../../rules/psp/stripe.md#stripe-coordinator-and-merge-checks) and [scheduler](../../../../scripts/stripe_ingest_scheduler.py) applied across all roles. See the [dispatch audit](scheduler-audit.json) and [scheduler tests](../../../../tests/test_stripe_ingest_scheduler.py).

1. **Count all active calls before admission.** S43 peaked at ten across 445 calls. The service stayed healthy, so fallback did not trigger. There were zero seconds above a reduced limit and zero excess admissions. S42 spent 43.6 seconds above eight during fallback and admitted 12 calls that brought the total above eight. Tests exercised draining, concurrent admission and recovery.
2. **Bound long calls and stop failed attempts before retry.** S43 had no service failures or timeouts. Its longest call took 54.1 seconds. The first-call limits were 100 seconds, or 180 seconds for prompts of at least 128 KiB. A single retry on identical evidence was available. The gap between the final two initial classifications was 26.1 seconds, down from 198.6 seconds in S42. The S42 PayPal call failed after 369.1 seconds. S43 had no comparable incident, so the live benefit of early termination remains unmeasured.
3. **Prioritize the next eligible contributor to a shared destination.** S43 had 95 distinct factual targets. No successor had to wait for an earlier writer. Replaying S42’s observed reservation durations at ten slots gave 428.5 seconds with priority versus 472.3 seconds with first-in, first-out order. This modeled 43.8-second saving holds durations fixed and excludes time outside reservations. It is separate from S43’s live timings.

## Knowledge quality

| Check | S42 | S43 |
| --- | ---: | ---: |
| Classifications approved on first attempt | 95/100 | 95/100 |
| Drafts approved on first attempt | 61/64 (95.3%) | 91/95 (95.8%) |
| Independent fixed audits passed | 6/6 | 6/6 |
| Merge findings addressed | 2 on 2 targets | 2 on 1 target |
| Open captures or outstanding review changes | 0 | 0 |
| Wiki pages verified | 105 | 114 |
| New global validation findings | 0 | 0 |

Each of the 100 classifications and 95 factual drafts received independent full review. S43 retained 493 located triage quotations and 466 draft quotations. The [six overlap decisions](overlap-decisions.json) kept renamed Radar guides with their original sources and distinguished similar report and search guides. Draft checks corrected the destination-charge actor, missing versus unrecognized split IDs, omitted fees versus funds withheld, and an inexact quotation in the Accountant guide.

Independent merge review caught two differences across the November 7 captures. The [Revenue Recognition concept](../../../../wiki/concepts/stripe-revenue-recognition.md) and 11 affected sources now show the disagreements. All 12 passed fresh review. The underlying documentation remains inconsistent.

- The setup guide describes per-second recognition by default for simple Stripe Billing subscriptions. The settings and examples guides describe daily amortization by default.
- The invoicing methodology keeps a finalized invoice on its original schedule when a subscription is canceled without a refund. The immediate cancellation example recognizes the remaining deferred revenue because it treats the obligation as fulfilled.

The [navigation checks](navigation-tests.json) detected all 43 introduced errors across five parents. S43 had no selectors. The S41 regression caught all four historical defects and 324 of 324 individual mutations. The scoped validator passed all 112 typed pages. [Catalog checks](source-generation/promotion/catalog-verification.json) also verified the provider index and root log. All 11 existing PayPal validator findings were unchanged.

All 135 targeted tests passed. The full suite ran 861 tests and retained six existing GitHub registry failures, identical to S42. The [test records](source-generation/promotion/results.json) identify the failing cases.

- `test_adyen_postman_has_reviewed_checkout_terminal_policy`
- `test_braintree_graphql_api_has_reviewed_commit_policy`
- `test_native_sdks_use_tagged_tree_profiles` for Stripe iOS and Android
- `test_paypal_messages_ios_uses_the_reviewed_release_capsule`
- `test_registry_matches_appendix_a_inventory_and_collection_cadence`

These results support comparable ingestion quality. The 200 [classification answers](actual-query-answers.json) belong to triage. A separate benchmark of query correctness and latency was outside this run.

**Next opportunity.** Keep the ten-call ceiling with fallback to eight. Surface missing navigation candidates during classification and run the placeholder check as soon as each draft renders. These two checks target the observed handoff delays. Their time savings are unmeasured. Run [verify.py](verify.py) on this local checkpoint before advancing.

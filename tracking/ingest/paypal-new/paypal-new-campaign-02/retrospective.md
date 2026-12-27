# PayPal developer portal P02 compared with P01

P02 added 48 reviewed sources to the [PayPal index](../../../../wiki/paypal-index.md). All 96 assisted questions passed. Through installation, throughput increased 0.4% to 2.55 guides per minute. With the test stall included, throughput through close fell 20.4%. The run included 5 fewer guides and 7,881 more words across the two snapshots.

## Observed performance and review coverage

| Live measure | [P01](../paypal-new-campaign-01/retrospective.md) | [P02](metrics.json) |
|---|---:|---:|
| Inputs and curated sources | 53 / 52 | 48 / 48 |
| Words in July and December captures | 179,732 | 187,613 |
| Classification | 3m 26s | 2m 55s |
| Drafting and full review | 8m 18s | 6m 43s |
| Fixed audit | 0m 30s | 0m 31s |
| Initial group review | 3m 56s | 2m 24s |
| Grouped reviews through installation | 8m 31s | 8m 32s |
| Review groups and dependent rechecks | 12 / 19 | 11 / 20 |
| Activation to installation | 20m 53s | 18m 50s |
| Inputs per minute through installation | 2.54 | 2.55 |
| Primary words per minute through installation | 8,607 | 9,964 |
| Activation to close | 23m 41s | 26m 56s |
| Inputs per minute through close | 2.24 | 1.78 |
| Curated sources per minute through close | 2.20 | 1.78 |
| Words per minute through close | 7,588 | 6,964 |
| No active role before installation | 3m 48s | 3m 13s |
| No active role per input before installation | 4.30s | 4.03s |
| No active role during review and installation | 172.4s | 183.9s |
| No active role through close | 3m 57s | 9m 34s |
| Median draft to review dispatch | 7.4 ms | 7.5 ms |
| First draft approved | 40/52 (76.9%) | 40/48 (83.3%) |
| Final source approvals | 52/52 | 48/48 |
| Source audits passed | 3 | 3 |
| Exact quote locations checked | 260 | 239 |
| Merge reports including repeat findings | 22 | 48 |
| Changed source bodies after the initial review | 10 | 17 |
| Assisted guide and detail checks | 106/106 | 96/96 |
| Assisted retrieval audit | 2m 39s | 1m 46s |
| Questions per audit minute | 39.9 | 54.3 |
| Repository validation and tests | 2m 22s | 8m 05s |

The [comparison](comparison.json) uses the original live campaigns. It counts one input per canonical guide and counts primary words once per dated capture. Both timing windows start at activation, after preparation of the manifest and import of the approved evidence. Installation ends with the serial wiki writes. Close includes the independent retrieval checks, validation and final reconciliation. Validation ran alongside the question audit. Content, service load, retries and review complexity differed. This comparison cannot isolate the effect of one policy.

## Where the time went

Drafting and full review processed 7.14 approved sources per minute, up from 6.26. The initial group review took 2m 24s, compared with 3m 56s. Three rounds of corrections followed that first pass. Time from the end of the first pass to the final group decision rose from 266.6 to 361.1 seconds. The combined review and installation interval changed by +0.2%.

The elapsed validation window includes a stalled Git batch read in an unrelated collector test, diagnosis and a clean rerun. The completed 948-test run took 115.2 seconds with large Git batch inputs supplied through temporary files. The [validation record](validation.json) contains the runner, timings, and before and after failure identities. No test expectations changed. Installation throughput is the better comparison of ingestion efficiency in this run.

## Coordinator work

The [event log](events.jsonl) measures elapsed time with no active model call. That includes waiting, local checks and manual work between calls. It excludes any coordinator work that overlapped a model call. Before installation that time fell 15.3%, from 228.1 to 193.3 seconds. The largest difference was in classification, where this interval fell from 47.8s to 0.1s. P01 needed a routing amendment. During grouped review and installation, that interval changed from 172.4 to 183.9 seconds. This increase partly offset the earlier gain. The [schedule](merge-review/schedule.json) records 6.8 seconds from the final group decision through installation.

## How the five controls worked

1. The first orders supplied [related evidence](support.json) for all 11 groups, including both primary dates and relevant older material. The [supplements](merge-review/extra.json) include initial reporting and repository evidence plus additional inputs needed when the corrections introduced cross-references. Repository version and portal date remained separate.
2. Each completed review with findings produced a [provisional record](merge-review/reconciliation.json) while the approved copies stayed unchanged. The coordinator reconciled all 38 first-pass and 10 subsequent reports, including repeated findings. These counts are reviewer reports. Distinct issues may be fewer.
3. The scheduler admitted the largest ready review first at each slot reservation. It verified 31 admissions across all passes. The first group was PayPal reconciliation at 990,580 UTF-8 bytes.
4. The [scope inventory](partitions.json) identified 34 context passages before review. No approval was reused across changed peer text. The second and third correction passes carried forward three and ten identical orders, respectively. Order tracking required a recheck after the disputes page changed. There was no eligible changed passage to test the value of scoped reuse on this batch. Changed direct claims always required a fresh independent review of the owner. No hypothetical savings enter the timings.
5. The [transport record](transports.json) shows 10 accepted startup diagnostics, 6 rate-limited calls, and 6 identical retries. All successful responses were checked against their pinned prompts and full role requirements. The pool fell from ten to eight and stayed there. It spent 0.67 seconds draining above eight, with 0 new admissions over the limit.

## Quality and limits

Forty first submissions passed in each campaign. P02 had 48 curated sources, compared with 52 in P01. Eight P02 drafts were corrected and independently approved on submission two. All three fixed audits passed without expansion. They covered disputes, the FX integration and the schema-heavy Transaction Detail specification.

The most consequential corrections came from reading guides together.

- The [disputes topic](../../../../wiki/concepts/disputes.md) distinguishes an escalation from the returned status and separates internal adjudication from the issuer and card network roles.
- The [tracking routes](../../../../wiki/concepts/paypal-order-tracking.md) preserve the Add Tracking v1 limits separately from Orders v2. The carrier guide contributes a version restriction. Its full list stays in raw.
- The [payment links guide](../../../../wiki/sources/paypal/source-paypal-portal-api-payment-links-buttons.md) preserves conflicting descriptions of a successful PUT response.
- The [partner](../../../../wiki/sources/paypal/source-paypal-portal-platforms-reports-partner-merchant-reconciliation-disbursement-reconciliation-report.md) and [merchant](../../../../wiki/sources/paypal/source-paypal-portal-reports-disbursement-reconciliation.md) disbursement instructions differ on how fees enter the zero-balance test. Both document the difference. The [reconciliation topic](../../../../wiki/concepts/paypal-reconciliation.md) identifies four event codes whose 2026 meanings differ from the older export examples.

Several follow-ups arose when a correction added a comparison that another reviewer could not check with the original packet. For the next round, collect both dated captures and the staged source for each newly cited comparison before sending the corrected packet. Keep the same full review for affected groups. The results suggest testing this change on saved packets before any new live round.

All 11 groups needed changes after the first review. [All final decisions](merge-review/summary.json) cover the installed hashes. The [query audit](query-audit.md) tests one location and one detail question per guide. It supplies the route and dated evidence, so it does not measure unaided search. Results describe coverage of these inputs. They cannot establish the correctness of every claim or the current availability of a payment product.

[Scoped validation](validation.json) passed for 61 typed files. The [checkpoint verifier](verification.json) covers all 63 final hashes, source ownership, reciprocal links, review receipts and counts. The 11 pre-existing wiki findings remained. The 948-test suite returned the same six GitHub registry failures as the baseline. All 1,436 P01 campaign files retained their hashes.

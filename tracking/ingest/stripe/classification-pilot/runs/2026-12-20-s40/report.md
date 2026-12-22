# Stripe S40 · Eight-job ingestion test

20 December 2026 · [100 page results](pages.csv) · [Timing data](timing.json) · [Scope and rules](protocol.md)

**The isolated run resolved 95 of 100 captures in 33m 18s.** Reviewers approved 86 factual contributions and 9 navigation-only references. Five captures stayed open. The live wiki and its S39 checkpoint are unchanged. S40 remains queued.

## What the pilot measured

| Measure | Result |
| --- | ---: |
| Elapsed from input verification to validated close | 1,997.927s |
| Resolved pages per hour in this sample | 171.18 |
| Initial classification and independent review | 100/100 |
| Drafts attempted | 91 |
| New sources in the copy | 77 |
| Updates to existing sources with new facts | 9 |
| Navigation references with no factual attachment | 9 |
| Peak active model calls / source jobs | 8 / 8 |
| Average active model calls | 7.69 of 8 |
| Overlap of drafting with classification and its audit | 97.3s |
| Source jobs started before classification audit ended | 13 |
| Classification / source retries | 19 / 15 |
| Total calls including retries / client errors | 454 / 2 |

The [frozen S40 manifest](manifest.json) contains queue positions 3,301–3,400. All are new captures from 7 November 2026. There were no REST operations eligible for automatic raw-only routing and no same-URL refreshes. All 16 Stripe.js pages were reviewed individually. Of 100 decisions, 82 proposed new sources, nine proposed factual updates and nine kept raw navigation. Existing source attachments and collector identities were checked independently of the title.

Classification and its audit finished at 16m 26s. The last reserved source finished 15m 56s later. The final audit, merge and close took another 56 seconds. Some source work was already in progress before the first milestone. Each of the eight slots could run either a worker, a reviewer or an auditor. No additional drafting pool was used.

## How much did scheduling help?

Only the eight-job pipeline ran. For comparison, [the scheduler replay](metrics_s40.py) holds observed classification, audits and closing time fixed, waits for classification to finish, then schedules the same source reservations by destination. It uses each job's measured draft, review and retry time, including failed jobs. It serializes work on a shared source. Estimates do not predict load, caching or model behavior at other concurrency levels.

| Schedule | Elapsed | Difference from measured pipeline |
| --- | ---: | ---: |
| Eight-job pipeline, measured | 33m 18s | — |
| Staged, 8 source jobs, estimated | 34m 22s | +64.1s |
| Staged, 6 source jobs, estimated | 39m 49s | +391.1s |
| Staged, 4 source jobs, estimated | 50m 47s | +1,049.0s |
| Staged, 1 source job, estimated | 2h 29m 22s | +6,964.5s |

The replay estimates that the pipeline took 77.7% less time than serial source drafting and 3.1% less time than staged eight-job drafting. This points to parallel drafting as the larger contributor. The original workflow was not timed on S40. The prior 24-page benchmark included ten automatic REST routes, so its pages-per-hour rate would be a misleading control. The eight slots were busy for 96.1% of this run. The orchestration data show little idle capacity to recover at this concurrency.

## Routing and quality

I put API Tokens first in the trial’s routing hints for the six API-key pages. The partner routing hints also included **Terminal** for general partner content. Both topics lacked a dedicated concept in the frozen Stripe concept list. Once classification chose a concept, the coordinator rendered its tag, link and reciprocal suggestion on every attempt. A worker asked to revise the summary could not change those fields. The following items remained outside the completed copy.

| Queue | Capture | Proposed concept | Blocker |
| ---: | --- | --- | --- |
| 3319 | keys-managed-api-keys | stripe-api-tokens | Credential guide routed to single-use tokens |
| 3320 | keys-organization-api-keys | stripe-api-tokens | Credential guide routed to single-use tokens |
| 3322 | keys-restricted-api-keys | stripe-api-tokens | Credential guide routed to single-use tokens |
| 3349 | partners-services | stripe-terminal | General partner guide routed to Terminal |
| 3350 | partners-training-and-certification | stripe-terminal | General partner guide routed to Terminal |

The five routing conflicts used **18 extra calls** after first review, totaling **11m 08s of parallel model work**. This sum cannot be subtracted from elapsed time. The other three key guides passed with related navigation, but all six belong in the same routing review before any live adoption. The [correction log](draft-corrections.csv) records initial findings and observed retry cost.

**Recommended next change.** Let reviewers return a route to the coordinator when they reject a fixed tag, concept or source target. Check the concept definition, allow an explicit missing-concept outcome and propose a reviewed concept when needed. Recheck reservations and approvals if the target changes. Keep the regular retry path for factual corrections. It fixed a reversed reconciliation limitation on the network sponsor reporting page.

### Check older coverage before creating a source

A separate [overlap scan](legacy-matches.csv) flagged 16 proposed new sources. It compared headings and sets of consecutive six-word sequences against earlier dated captures attached to existing Stripe sources. Five pairs shared at least 60% of their combined distinct sequences. The rest were flagged by heading alone. These are review candidates only. Preserve dates, query strings and platform distinctions, including all five Accept a payment variants. No equivalent-URL claim was inferred.

| New capture | Existing source for comparison | Sequence overlap |
| --- | --- | ---: |
| payment-authentication-writing-queries | [source-stripe-3ds-sigma-query](../../../../../../wiki/sources/source-stripe-3ds-sigma-query.md) | 96.8% |
| payments-analytics-optimization-a-b-testing | [source-stripe-authorization-boost-ab-test](../../../../../../wiki/sources/source-stripe-authorization-boost-ab-test.md) | 91.2% |
| payments-advanced-shipping | [source-stripe-checkout-dynamic-shipping](../../../../../../wiki/sources/source-stripe-checkout-dynamic-shipping.md) | 78.4% |
| payments-ach-direct-debit-migrating-from-another-processor | [source-stripe-ach-migrate-from-processor](../../../../../../wiki/sources/source-stripe-ach-migrate-from-processor.md) | 61.1% |
| payments-build-a-two-step-confirmation-legacy | [source-stripe-two-step-confirmation](../../../../../../wiki/sources/source-stripe-two-step-confirmation.md) | 60.0% |

The [Sigma spot check](spot-check.json) illustrates the difference between factual quality and destination choice. The draft preserved the [printed SQL multiplier](../../../../../../raw/stripe-payment-authentication-writing-queries-2026-11-07.md#L97) and warned against attributing the whole rate difference to deduplication. The earlier [source page](../../../../../../wiki/sources/source-stripe-3ds-sigma-query.md) used a different URL and did not appear among the permitted targets. Review that earlier source and the [concept wording](../../../../../../wiki/concepts/stripe-3d-secure.md#L174) before adding another page.

One [platform selector](../../../../../../raw/stripe-payments-accept-a-payment-synchronously-2026-11-07.md#L9) contained four exact links missing from the saved collection inventory. They point to Web, iOS, Android and React Native variants. The selector is navigable. The linked bodies remain collection gaps and were never fetched.

### Evidence and limits

- All 3 fixed classification audits passed. Of the three preselected draft samples, the partner certification candidate was rejected before audit. It stayed open. Both remaining approved samples passed the automated audit. The coordinator separately checked the next approved ID after the rejected midpoint, including the entire Sigma capture and all five quotes. This extra check leaves the original sample and audit totals intact.
- The coordinator validated 91 source targets, 3 shared-source merges and all 95 raw routes in the temporary copy. The recorded Stripe source count changed from 1,646 to 1,723 there. No new scoped validation findings. No live campaign activation, collection, publication or query benchmark. Approval counts describe this review workflow and do not measure downstream answer accuracy.
- Each accepted semantic decision and draft received independent full review. Prompt reconstruction checked complete raw inclusion, original role settings, independent calls and receipt hashes. Raw text and controls were read from local evidence. Workers used gpt-6.3-astra with low effort and reviewers used medium effort. Timing excludes snapshot preparation and subsequent offline diagnostics.
- Input tokens including cache hits totaled 11,898,046, of which 6,624,545 were cached. Output tokens totaled 188,911. Call durations below overlap.

| Role | Calls | Median | Summed time |
| --- | ---: | ---: | ---: |
| Classification | 119 | 33.0s | 1h 7m 12s |
| Classification review | 118 | 26.2s | 53m 24s |
| Classification audit | 3 | 26.2s | 1m 23s |
| Source draft | 106 | 41.1s | 1h 20m 05s |
| Source review | 103 | 28.9s | 51m 55s |
| Source audit | 2 | 29.2s | 0m 58s |
| Shared source merge | 3 | 22.4s | 1m 07s |

All 29 focused pilot tests passed. The broader 840-test suite retained the same six unrelated GitHub registry failures as the preceding run. Git batch requests used seekable input to avoid the previously observed macOS pipe hang.

Run the [offline verifier](verify.py) from the repository root.

~~~sh
python3 -B tracking/ingest/stripe/classification-pilot/runs/2026-12-20-s40/verify.py
~~~

[Reviewed classification answers](classification-answers.jsonl) · [Receipts and corrections](tasks.jsonl) · [Link checks](links.json) · [Isolated changes](changes.jsonl) · [Call evidence](model-calls.jsonl) · [Prompt checks](prompt-checks.jsonl) · [Audit selection](source-order.json)

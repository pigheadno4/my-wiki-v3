# PayPal P04 live ingestion compared with P03

P04 installed 63 reviewed portal sources on 15 topics, including a new [Commerce Cart API page](../../../../wiki/concepts/paypal-commerce-cart.md). The [PayPal index](../../../../wiki/paypal-index.md) now routes to 247 portal sources. The company count is 426. All 377 selected entries match their six manifests and local raw hashes in the [shortlist check](shortlist-coverage.json). The scope ends at this local checkpoint.

## Timing

P04 processed fewer guides per minute. It handled 36.2% more input words and had more topic-level conflicts. Word throughput improved by 25.3%. The two workloads are different, so these figures cannot isolate the effect of the rule changes.

| Live measurement | P03 | P04 | Change |
|---|---:|---:|---:|
| Primary guides | 84 | 63 | -25.0% |
| Current and comparison words | 101,558 | 138,366 | +36.2% |
| Activation to installation | 26m 56.13s | 29m 17.75s | +8.8% |
| Guides per minute to installation | 3.12 | 2.15 | -31.0% |
| Input words per minute to installation | 3,770.41 | 4,723.06 | +25.3% |
| Activation through validation and close | 30m 32.99s | 34m 53.91s | +14.2% |
| Classification including startup | 4m 38.63s | 3m 44.35s | -19.5% |
| Drafting and independent review | 12m 50.05s | 10m 38.46s | -17.1% |
| Drafting and review seconds per guide | 9.17 | 10.13 | +10.5% |
| First merge review through installation | 8m 18.92s | 14m 17.71s | +71.9% |
| Time without a model job before installation | 2m 55.07s | 6m 34.21s | +125.2% |
| Seconds without a model job per guide | 2.08 | 6.26 | +200.2% |
| Merge time without a model job | 2m 16.54s | 5m 52.82s | +158.4% |
| Between review passes | 2m 05.07s | 4m 58.11s | +138.4% |
| Assisted query batch | 3m 32.93s | 4m 49.89s | +36.1% |
| Validation | 2m 24.66s | 2m 03.94s | -14.3% |

The [timings](metrics.json) use the original [P03 checkpoint](../paypal-new-campaign-03/metrics.json) and [P04 events](events.jsonl). The ingestion clock starts at activation and stops at installation. Input volume counts each primary and assigned comparison once. It excludes repeated review copies, other supporting guides and model outputs. Query checks and validation overlap after installation. Closing includes the linked evidence check. The repository setup and pre-activation baseline checks are outside both ingestion clocks.

## Coordinator and merge review

The wall time with no active model role is a proxy for coordinator overhead. It includes local work, waiting and recovery. The time between review passes grew by 173.04 seconds. The first correction interval alone took 243.60 seconds, covering reconciliation of 53 reports across 30 distinct pages plus rebuilding the dependent orders. The second took 54.50 seconds. Local page assembly across all passes took 18.29 seconds. These times overlap.

| Pass | Fresh decisions | Reused | Approved groups | Reports | Seconds | Previous gap in seconds |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 17 | 0 | 5 | 53 | 345.23 | — |
| 2 | 13 | 4 | 12 | 12 | 121.34 | 243.60 |
| 3 | 7 | 10 | 17 | 0 | 82.52 | 54.50 |

Both rounds reached ten simultaneous jobs and reduced to eight. Four P04 classification calls encountered rate limits. One stacked-button review passed on its identical retry after a 245-second timeout and verified cleanup. During the first merge pass, one unsupported marketplace startup warning held the pool. Eight affected calls were discarded and retried after cleanup. Two completed responses remained valid. A query call also required a retry. [Transport evidence](transports.json) records 14 retries, 0 admission violations and 9 accepted diagnostics. The [local prelaunch trace](prelaunch/events.jsonl) records an initial missing working directory before any process started. Its delay is included in the 28.22 seconds between activation and classification dispatch. No local launch failure was counted as a model response.

## Knowledge checks

| Check | P03 | P04 |
|---|---:|---:|
| First draft approved | 75/84 (89.3%) | 55/63 (87.3%) |
| Verified quote locations | 420 | 315 |
| Independent sample audits | 3/3 | 3/3 |
| Reports across all passes | 27 | 65 |
| Approved final review groups | 10/10 | 17/17 |
| Assisted route and detail checks on first delivery | 168/168 | 125/126 |
| After following linked evidence | 168/168 | 126/126 |

Each report is a finding from one reviewer. They cover 33 distinct targets, with overlaps retained in [reconciliation](merge-review/reconciliation.json). Source edits after the first approval were independently reviewed for 26 guides. The [question audit](query-audit.md) includes both first and follow-up results. The reviewers were given the installed routes and evidence. This measures assisted retrieval on a fixed set per round. It does not measure unaided discovery or guarantee factual completeness on other questions.

- [Payouts](../../../../wiki/concepts/paypal-payouts.md) now distinguishes where senders can originate payouts from where recipients can receive them. Both payout groups reported the direction issue.
- [Payment Links](../../../../wiki/concepts/paypal-payment-links.md) preserves the difference between the links-only API description and the stacked-button guide with embed code. [Subscriptions](../../../../wiki/concepts/paypal-subscriptions.md) retains different retry instructions and payment-event names with dates.
- [Vault](../../../../wiki/concepts/paypal-vault.md) distinguishes purchase-time saving from a setup-token exchange. The v5 Venmo page links the related July raw without claiming the v6 source's evidence a second time.
- Position 56 passed navigation. The first detail check flagged a currency restriction absent from the assigned guide’s prose. The [linked overview](../../../../raw/paypal-new/payouts/use-payouts/overview-2026-12-26.md) explicitly restricts Venmo payouts to US dollars on line 40. One independent follow-up used the same installed entry and the four linked guides. Both the USD and US conditions were verified. The original result remains visible. The follow-up overlapped the last original questions. The initial verifier correctly held closure at 125 passes. The final close includes the time to validate and record the linked answer.

## Controls and recommendation

The [authorization](authorization.json) pins all eleven controls. The first three supplied related evidence, prepared findings on arrival and dispatched the largest ready reviews first. The next two checked startup diagnostics and isolated partner dependencies. Concept comparisons and citation expansion preceded review. Provisional corrections ran throughout every pass and verified same-URL evidence pairs shared identical lines where smaller. The two new controls checked broad eligibility claims through source captions and used predeclared topic ownership with mandatory rechecks on changed shared text.

The [schedule](merge-review/schedule.json) records 37 fresh admissions. Reversible displays saved 586,582 bytes across 77 supporting pairs. All 16 primary comparisons were different URLs and remained separate. The [scope verification](merge-review/scope-verification.json) confirms 14 exact approval transfers across two correction passes. Shared and dependent edits reopened their readers, including the platforms reviewer after vault changes. No approval crossed a change to its full input. These observations do not establish a time saving from narrower reuse on its own.

For a replay, group new reports by exact target plus affected claim and prepare one cited change per shared issue as responses arrive. Preserve all 65 individual dispositions and every affected reviewer. Measure the first 53-report interval separately. Include linked evidence for eligibility qualifications in the initial query order, beginning with position 56. Hold concurrency constant during that comparison.

## Verification

The [verification results](verification.json) and [validation comparison](validation.json) cover the 82 installed files, source ownership, preserved P03 checkpoint, receipts, hashes, quote lines, priority, concurrency and query results. All 80 schema-checked pages passed. The provider index and shared log also received route or installation hash checks. The same 11 global wiki findings and six GitHub registry test failures were present before and after the run of 975 tests. No commit, push, external publication or new collection was performed.

From the repository root, run `python3 -B tracking/ingest/paypal-new/paypal-new-campaign-04/verify.py` and `python3 -B tracking/ingest/paypal-new/paypal-new-campaign-04/verify_scopes.py` at this checkpoint. The [monitor](monitor.md) records the event sequence.

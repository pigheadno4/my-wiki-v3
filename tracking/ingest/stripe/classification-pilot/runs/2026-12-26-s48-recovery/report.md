# Stripe S48 replay of NetSuite checks and timeout recovery

26 December 2026 · [Live S48](../../../stripe-campaign-48/report.md) · [Rules](../../../../../../rules/psp/stripe.md#netsuite-conflicts-and-role-recovery) · [Results](results.json) · [Frozen findings](detection.json)

**Both safeguards passed the replay.** The new checks found both NetSuite conflicts during drafting and located all five source pages and three concepts that eventually needed warnings. If the new deadline handling had bounded the delayed reviewer as it did in the local test, S48 would have finished **62.6 seconds earlier, a 3.8% reduction**. The central estimate credits no faster human or model review.

## Speed and coordinator overhead

The live run used 100 captures, 92 factual contributions and eight navigation links. All estimates keep the original 458 attempts, ten active calls at most, fallback to eight, independent audits, two merge review waves, rebuilds and validation. They use the same activation and installation boundaries as [S48](../../../stripe-campaign-48/metrics.json).

| Same S48 workload | Elapsed | Captures/min | Coordinator alone | Merge and rework | Coordinator plus merge |
| --- | ---: | ---: | ---: | ---: | ---: |
| Measured live | 27m 44.9s | 3.60 | 82.1 s | 115.1 s | 197.2 s |
| Estimated with deadline recovery | 26m 42.2s | 3.74 | 82.1 s | 115.1 s | 197.2 s |
| Also move 25% of eligible work into drafting | 26m 31.5s | 3.77 | 82.1 s | 104.3 s | 186.4 s |
| Also move 50% | 26m 20.7s | 3.80 | 82.1 s | 93.6 s | 175.6 s |
| Upper bound if all eligible work moves | 25m 59.1s | 3.85 | 82.1 s | 72.0 s | 154.1 s |

Coordinator time alone excludes classification, drafting, audits and the entire merge interval. The timeout occurred during classification. Its estimated duration fell from 840.3 to 777.6 seconds. The [timing model](timing.py) adds the measured cost of the new comparisons once during drafting. Across eight paired runs in alternating order after warm-up, the original and revised indexes took median times of 51.1 and 69.5 ms for 92 approvals. The median paired difference was **+18.0 ms**. Draft approval throughput stays at 9.25/min.

The two complete proposals were available 116.4 and 122.4 seconds before drafting closed. The [event log](../../../stripe-campaign-48/events.jsonl) records 58.8 seconds between review waves. Only the 43.1 seconds before the second build are candidates for earlier work. We cannot separate investigation, writing and waiting within that interval. The scenarios use one shared window and protect the later rebuild, validation and review. The 25% and 50% examples illustrate sensitivity. No reduction in coordinator time was measured live.

## Deadline recovery

The [overdue review](../../../stripe-campaign-48/overdue-review.json) ran for 173.125 seconds against a 100-second deadline. Its retry used the same prompt hash, job, model and effort and succeeded in 16.8 seconds. The [local test](timeout.json) used synthetic input of the same size, 39,138 bytes, with a stalled launcher, a helper holding the pipes, partial output and nine other leases. It returned a timeout in **100.003 seconds**, including **1.8 ms** of cleanup.

- The [scheduler](../../../../../../scripts/stripe_ingest_scheduler.py) reduced admission before releasing the lease, reaped the launcher, confirmed the helper was gone, discarded the partial output and left an unrelated process running. Exactly one identical retry completed. The pool returned to ten only after it drained.
- A separate test reproduced a surviving helper under the original scheduler. The [scheduler tests](../../../../../../tests/test_stripe_ingest_scheduler.py) now cover inherited pipes, blocked input, busy output and a persistent hold when cleanup cannot be confirmed. The historical evidence cannot establish what caused the original stall.
- Replaying the logged pool found 447 returns, ten timeouts, one call error, eleven single retries and no admissions above the active limit. All eleven retries used the same order stem with a 390-second retry deadline. The delayed review also has a saved pre-timeout prompt hash for direct comparison.

The retry could move 73.122 seconds earlier within the original occupied slot. The next-to-last classification still required 10.491 of those seconds. Keeping its finish time and all other calls fixed leaves 62.631 seconds on the critical path. Deducting 0.018 seconds of additional indexing gives the 62.613-second estimate. **If the delay occurred outside the scheduler's control, the estimate without timeout savings is 27m 44.9s.** No service performance or recurrence rate was measured.

## Knowledge quality

The [replay](replay.py) screened 113 classification and 97 source attempts. It indexed only independently approved factual drafts in release order and froze the findings before [grading](assess.py) against the [first merge decisions](../../../stripe-campaign-48/source-generation/promotion/first-decisions.json) and the [approved corrections](../../../stripe-campaign-48/source-generation/promotion/reconciled/). The original automatic index raised neither conflict. Independent reviewers caught both later.

| Finding | Evidence checked against November 7 captures | First full proposal before merge |
| --- | --- | ---: |
| NetSuite Price precedence | Custom payment application L77 and Prices and Coupons L48 give price matching priority. Invoice Automation L180 and L184 gives `netsuite_service_sale_item_id` metadata priority. L54 of Prices and Coupons also conflicts with the one-time metadata guidance. All three sources and both concepts were included. | 142.4 s |
| Won dispute reversal | Payouts L19 assigns the reversal to Cash Back. Disputes L25 and L29–30 list the reversal and fee refund separately under Other Deposit. Both sources and the reconciliation concept were included. | 148.5 s |

Both discrepancies remain unresolved. Draft warnings are review inputs. The [reconstruction](reconstruct.py) used the original approved corrections for the final pages.

- **2/2 conflicts, 8/8 affected pages, no extra groups.** A later approval superseded one early proposal. Four withdrawals and five baseline changes invalidated the affected versions. [Negative cases](../../../../../../tests/test_stripe_netsuite.py) cover mismatched fields, products, scopes, unsupported claims and fee refunds.
- **106/106 first-plan and 106/106 final page hashes matched.** The original review chain passed under its original rule hashes, including eight page rechecks, nine reused decisions and fourteen other cross-guide comparisons. All eight navigation-only inputs stayed out of the factual index.
- All 210 handoff checks matched. Original first-pass approvals remained 87/100 for classification and 87/92 for drafts. The six fixed audits passed. The replay retained all four S47 issues and all six S46 merge issues.
- [Validation](validation.json) passed 64 Stripe tests and four wiki validator tests. The full suite ran 928 tests with the same six GitHub registry failures recorded by S48. The replay used the exact S48 log in a temporary view so later Braintree edits stayed intact.

These are regression checks on known examples and byte comparisons against saved approvals. They establish earlier detection and preservation of reviewed knowledge. They do not measure performance on unseen wording, new answers or query latency.

## Reproduction and next round

At the S48 checkpoint, run these commands from the repository root. The main replay uses the saved full-duration probe. The last command repeats that probe locally and takes about 100 seconds.

```sh
run=tracking/ingest/stripe/classification-pilot/runs/2026-12-26-s48-recovery
python3 -B "$run/replay.py" --detect | cmp - "$run/detection.json"
python3 -B "$run/replay.py"
python3 -B "$run/recovery.py" --seconds 100
```

The [manifest](manifest.json) pins the original campaigns, progress, rules and findings. Two runs reproduced the same findings, page hashes, admission counts and critical-path calculation. Local timings vary. The recorded replay took 3.42 seconds excluding the separate process probe and tests. No new model calls, campaign writes, wiki edits, collection or publication occurred.

**S49 remains [paused](../../../remaining-ingestion/progress.json) with 65 captures.** For a future approved run, retain ten slots with fallback to eight and the independent reviews. Log cleanup, lease release, retry and warning preparation separately to measure how much work actually moved into drafting.

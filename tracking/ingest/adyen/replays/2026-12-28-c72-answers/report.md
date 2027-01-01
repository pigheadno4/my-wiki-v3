# Adyen C72 replay · December 28, 2026

**All 47 source reports and 12 merge returns had a matching early prompt.** The replay matched 86 source requests and 16 merge requests individually. Rendering the corrected Markdown before review reproduced all 100 installed source pages byte for byte. This would let the original full reviewer inspect the final formatting in one pass.

The local checks added **350 ms per 100 guides** plus **54 ms per CLI startup check**. The timing model estimates **38–104 seconds less elapsed time** if the late formatting reviews disappear. The larger figure also assumes that the first close and the wait before rechecking disappear. No savings are assumed from fewer semantic corrections, fewer startup failures or a higher concurrency limit.

[Original run](../../adyen-campaign-72/results.md) · [Updated rules](../../../../../rules/psp/adyen-ingest.md) · [Item-by-item evidence](detection.csv) · [Extra prompts](additional.json) · [Timings and counts](results.json)

## What changed

1. **Answer and merge completeness.** Read each fixed answer in isolation against the dated captures. Test the actor, qualifying condition, operation, sequence, consequence and alternative case. Compare claims across the current chapter, earlier summary, caption and concept. Inspect related guides together, including unchanged definitions. For a single contributing source verify the complete numbered evidence in the first merge packet. Keep semantic decisions with the independent reviewer.
2. **Execution and formatting.** Verify local read-only role options before admission and after recovery. Disable optional plugins and apps in the role process only. Generate blank callout lines as `>` before hashing the candidate and submitting it for review. Any subsequent change still needs the applicable independent check. No global settings, saved receipts, raw documents or wiki pages were edited by this replay.

## Speed and coordinator overhead

| Scenario for the same 100 guides | Dispatches | Elapsed | Pages/min | No active call | Seconds/page without a call |
|---|---:|---:|---:|---:|---:|
| C72 measured | 350 | 29m 37s | 3.38 | 200.69 s | 2.01 |
| Estimated with every recorded call retained | 350 | 29m 37s | 3.38 | 201.09 s | 2.01 |
| Estimated without the 19 late formatting reviews | 331 | 28m 59s | 3.45 | 200.99 s | 2.01 |
| Also avoid the duplicate close and its wait | 331 | 27m 52s | 3.59 | 134.66 s | 1.35 |

Use the third row for planning. Throughput rises **2.2%** in this scenario. Eliminating time when reviewers were running leaves coordinator overhead nearly unchanged. The final row gives **6.2%** higher throughput and **32.9%** lower time without a call only if the preceding 66.33-second interval also disappears. Neither scenario measures a fresh model run.

- **Measured local work.** Eleven warmed pairs alternated execution order over the same in-memory evidence, candidates and proposals. The original checks took a median 288.20 ms, the updated checks 638.20 ms. The median paired increase was 350.43 ms, or 3.50 ms per guide. CLI feature and option verification took 53.54 ms per check. [Individual trials](benchmark.json) exclude disk reads, archive verification, model service, shared writes and reporting. The common page scaffold was retained. Only construction and inspection of the generated callout were replayed.
- **Timing boundaries.** The [schedule calculation](timing.py) uses the union of [recorded dispatch-to-release intervals](../../adyen-campaign-72/events.jsonl). Time without an active call includes waits, scheduling and validation. It excludes coordinator work overlapping calls. The headline starts at first dispatch and ends at installed validation. The first CLI probe is charged to preflight and a second to recovery. The calculation charges the full incremental check time serially. Including preflight the measured 30m 31s becomes an estimated 29m 53s or 28m 46s in the two formatting scenarios.
- **Recovery.** Both scenarios retain 142 original dispatches under the ten-job cap and the subsequent eight-job cap, including the 5.42-second drain, one discarded transport and the 76.67-second host gap. The local check confirmed the process options. It cannot establish whether the service would have avoided the retry or fallback. The final assembly, installation and validation remain in both estimates.
- **Opportunity.** The 47 source corrections consumed 3,570.95 summed call-seconds across 94 extra drafts and reviews. Twelve merge retries consumed another 244.65 summed call-seconds. Calls overlapped. Subtracting those totals from wall time would overstate the benefit. The observed 57 first-pass approvals remain the baseline for a future live comparison.

## Knowledge quality

| Check | Original C72 | Replay |
|---|---|---|
| Source work | 147 drafts and independent reviews for 100 guides | All 43 first returns and four later returns flagged on the relevant submission |
| Requested source changes | 86 items | 86 matched, including 49 with an answer-specific prompt |
| Combined work | 33 proposals for 21 concepts | Ten wording returns and two requests for evidence flagged |
| Merge requests | 14 wording items and two incomplete packets | All 16 matched |
| Approved evidence | 100 source approvals, 21 concept approvals, 500 exact quotes, 200 fixed answers, three passing audits | Preserved and checked against the original records |
| Rendering | 19 approved pages required a separate formatting review | All 44 affected separators reproduced within their first full review inputs in the simulation |

The [checker](../../../../../scripts/adyen_refresh.py) reads the two captures, candidate fields, prior context and proposed edits. The [qualification rules](../../../../../scripts/adyen_qualifiers.py) were developed using known C72 failure patterns. The [replay](replay.py) computes findings for all attempts before loading review decisions and the separate [scoring key](score.py). Neither job IDs nor approved replacements select production rules. Each scored request requires the corresponding issue and field, or the specific missing evidence. The issue must clear on the approved version or its independently approved concept correction. Deleting each required flag in turn caused the [negative controls](negative_controls.py) to reject its match.

These results show regression coverage on familiar cases. A matching prompt identifies where to check. It does not prove the proposed answer is correct, that a worker would avoid the retry, or that different wording will trigger the same rule. No fresh blind questions or model reviews ran. All 200 fixed answers are the original ingestion checks.

### Cases that distinguish the checks

- The [Capital reconciliation guide](../../../../../raw/adyen/docs/capital/reporting-and-reconciliation/2026-12-27.md#L44) places payouts at least an hour **after** the sales day closes. The first answer stated separation without direction. The original chapter could not supply that missing condition for the standalone answer.
- The payment-method variant source still depended on an old concept definition at final source approval. The warning cleared only after the [combined correction](../../adyen-campaign-72/merge-review/adyen-payment-method-variants/2/proposed.diff) distinguished the setup type from the returned transaction variant. The two [tokenization](../../adyen-campaign-72/merge-review/adyen-tokenization/2/input.json) and [variant](../../adyen-campaign-72/merge-review/adyen-payment-method-variants/2/input.json) evidence returns cleared on verified full pairs with identical proposed wording.
- The Capital merge compared full and partial returns on a declined buy-back. The webhook merge compared acknowledgement deadlines with retry timing. The checks also inspected definitions the first proposed edit had left untouched. Each issue and locator is recorded in the [review ledger](detection.csv).

### Additional prompts and remaining risk

The original checker generated 11 preliminary cues on nine guides and no further draft or merge flags. The new checks generated 228 preliminary cues across 82 guides. A cue is a review question tied to a passage. Longer prompts could add model time. Track the prompt count, median service time, first-pass approvals and rework on the next live round.

The [additional findings](additional.json) include eight prompts across five approved source submissions. One was the concept dependency resolved above. Seven wording prompts remain on four guides.

| Approved guide | Point to verify before any wiki edit |
|---|---|
| [How SCA works](../../../../../wiki/sources/adyen/source-adyen-docs-business-accounts-how-sca-works.md#L22), [Device registration](../../../../../wiki/sources/adyen/source-adyen-docs-business-accounts-register-sca-devices.md#L20), [Transaction history](../../../../../wiki/sources/adyen/source-adyen-docs-business-accounts-sca-for-transaction-history.md#L22) | In each takeaway and first answer, attribute `SCA_UNAVAILABLE` to the SDK availability check when the browser lacks support. See the respective [first](../../../../../raw/adyen/docs/business-accounts/how-sca-works/2026-12-27.md#L168), [second](../../../../../raw/adyen/docs/business-accounts/register-sca-devices/2026-12-27.md#L128) and [third](../../../../../raw/adyen/docs/business-accounts/sca-for-transaction-history/2026-12-27.md#L132) passages. |
| [Capital collateral](../../../../../wiki/sources/adyen/source-adyen-docs-capital-marketing-user-communication.md#L22) | Distinguish the mandatory predominant disclosure size, readability and contrast from recommended sizes in the [dated text](../../../../../raw/adyen/docs/capital/marketing-user-communication/2026-12-27.md#L81). |

One approved platform-components merge would have required a complete pair under the updated process. Four further source prompts and one merge prompt occurred on already-returned submissions. They add no credit to the score. The original 19 approved formatting corrections covered 44 spaces. Across all drafts including retries, 34 candidates had 75 affected separators. No source quote failed preflight.

## Verification

All [2,478 original artifacts](control-hashes.json), 200 raw hashes and 349 successful sessions were reconciled. The installed hashes matched for the 124 unchanged files. The root log gained a later Braintree entry above C72. The original header and entire suffix starting at C72 still match its installed hash. The [queue](../../refresh-2026-12-27/progress.json) remains at 141 of 631 completed. No C73 ingestion or publication occurred.

All 29 Adyen tests passed, including 13 [new tests](../../../../../tests/test_adyen_refresh.py). The full suite had the same six GitHub registry failures before and after the change. Test counts rose from 1,017 to 1,030. The failures concern repository policy, release tracks and collection cadence.

Run from the repository root with Python 3.12. Both commands check the frozen inputs without rewriting them. A later wiki change can invalidate an installed-page check. Use `--measure` on the first command only to refresh the derived outputs and rerun the local CLI checks.

```sh
python3 -B tracking/ingest/adyen/replays/2026-12-28-c72-answers/replay.py
python3 -B tracking/ingest/adyen/replays/2026-12-28-c72-answers/negative_controls.py
```

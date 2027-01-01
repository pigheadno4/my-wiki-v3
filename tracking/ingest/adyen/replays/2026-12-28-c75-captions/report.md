# Adyen C75 replay · December 28, 2026

**Rotating priority among large shared pages saved an estimated 70–123 seconds per 100 guides in two scheduling scenarios.** The new checks caught all three captions that caused a guide to reopen. The replay preserved all 75 source reports, 16 shared-page returns and 200 approved answers. It also found one ambiguous Salesforce caption that remains in the live wiki.

This is an offline comparison on [the original C75 batch](../../adyen-campaign-75/results.md). All 402 model calls, including every review, correction, reopening and audit, were retained with their recorded durations. No new model calls were made. The live pages, immutable captures, original campaign and [190 remaining entries](../../adyen-campaign-75/queue-after/progress.json) are unchanged. C76 has not started.

## What changed

1. [Check each caption in context](../../../../../rules/psp/adyen-ingest.md#verify-captions-before-accepting-a-source). The [checker](../../../../../scripts/adyen_captions.py) supplies the prior row, heading, neighboring lines, proposed text and evidence questions for each destination. Review the actor, object, channel and sequence against the guide. Include secondary links in the initial audit. Check the assembled page again for displaced version-specific fixes.
2. [Start outstanding contributors earlier](../../../../../rules/psp/adyen-ingest.md#prioritize-outstanding-contributors). The [queue](../../../../../scripts/adyen_priority.py) opens the largest guides first. At ten slots a shared page qualifies once at least half of its five or more contributors have started and the remaining ones are eligible. Rotate turns across qualifying pages, allowing at most two promotions before the next ordinary turn. The shared cap, fallback to eight, correction limits, independent review and order of final assembly are unchanged.

## Speed and coordinator overhead

| Measure | Recorded C75 | Original queue replay | Updated queue replay |
|---|---:|---:|---:|
| First dispatch through validation | 30m 36.8s | 30m 45.7s | 28m 42.7s |
| Guides per minute | 3.27 | 3.25 | 3.48 |
| Time until all guides had an initial approval | 26m 22.4s | 26m 31.3s | 27m 03.7s |
| Time remaining after that point | 254.4s | 254.4s | 99.0s |
| Time without an active call | 24.2s | 33.7s | 40.7s |
| Share without an active call | 1.32% | 1.82% | 2.36% |
| Calls / peak concurrency | 402 / 10 | 402 / 10 | 402 / 10 |

**The shorter finish came from earlier shared reviews.** Initial approvals finished 32.4s later in the paired replay. The subsequent interval shrank by 155.4s. The [new order](priority.csv) made 34 priority selections. Guide 2128 moved from position 100 to 83 and guide 2261 moved from 93 to 74. [Terminal API and Mobile POS](schedule.csv) began combined review 163s and 215s earlier respectively. All six qualifying shared reviews started earlier. No job was dropped. Time with no active call increased by 7.0s. That measure includes waiting and final validation and misses coordinator work that overlaps calls.

The [simulation](timing.py) replays the same dependency graph twice. Dispatch order uses capture sizes, eligible owners and frozen destinations. The simulator uses recorded durations only to finish calls and release dependent work. Source threads retain their correction chains. The fourth attempt for guide 2192 retains the separate authorization delay. The model uses the measured 24.3 ms median admission delay and retains the observed time from last release to validation. The ten-job cap applies across all roles. C75 never triggered fallback.

- The primary model removes time already spent waiting at capacity from recorded handoff delays, preserving merge preparation. The shared queue generates its own waits. Its original-order result was 8.9s slower than live C75. **The paired saving was 123.0s (6.66%).**
- A second model retains the full recorded dependent-call delays, even where a queue could charge some waiting twice. Its control was 8.0s faster than live. The paired result went from 30m 28.9s to 29m 18.8s, **saving 70.1s (3.83%)**. Time without a call grew from 22.4s to 55.5s.

These are two scenarios on the same saved data. An early experiment prioritizing the largest group on alternating turns left Mobile POS late. The rotation and burst limit were selected on C75. A different workload, model latency or time to settle overlapping reviewer requests could change the result. The range is not a confidence interval. No savings were assumed from preventing corrections.

### Measured local checks

[Eleven paired trials](trials-ns.json) alternated execution order with identical in-memory inputs. Each trial reproduced both scans. Archive reads, scoring, report generation and verification were outside the timer.

| Median per 100 guides | Original | Updated | Median paired change |
|---|---:|---:|---:|
| Local checks and ordering | 1,272.3 ms | 1,363.4 ms | +90.3 ms |
| Before dispatch | 1,098.6 ms | 1,174.6 ms | +76.7 ms |
| Queue and reviews | 174.1 ms | 188.8 ms | +15.1 ms |

The [paired increases](summary.json) ranged from 80.7 to 100.5 ms. Separately timed new work consumed a median 78.2 ms before dispatch and 14.3 ms during dispatch, including 0.55 ms for queue selection. The model charges these incremental operations serially, including preflight only in the preflight comparison. Medians were computed independently. The recorded C75 close included 8.16s preparation, 0.25s installation and 2.92s validation. These remain fixed.

## Knowledge quality

| Evidence | Original C75 | Replay |
|---|---:|---:|
| Independently returned source reports / individual requests | 75 / 175 | 75 / 175 verified |
| Shared-page returns / individual requests | 16 / 47 | 16 / 47 verified |
| Approved guides / shared pages | 100 / 24 | 100 / 24 verified |
| Fixed answers / exact quotations | 200 / 500 | 200 / 500 verified |
| Final reciprocal links / secondary links | 113 / 13 | 113 / 13 verified |
| Independent audit samples passed | 3/3 | 3/3 retained |
| Source requests fully flagged by automation | 1/175 | 4/175 |
| Shared requests fully flagged by automation | 0/47 | 4/47 |
| Later caption reopenings flagged during source review | 0/3 | 3/3 |

The [222-row ledger](findings.csv) matches each original request to the saved reviewer decision, correction feedback, changed submission and final approval hash. The 75 reports concern 64 owners. The 16 returns concern 14 destinations. The [answer ledger](answers.csv) checks the original question, exact answer, owner, URL, both evidence hashes and independent approval against the [reviewed text](../../adyen-campaign-75/queries.csv). These checks establish preservation. They cannot measure new model behavior, first-pass acceptance or blind query accuracy.

### What automation found earlier

Both passes scanned 179 source submissions, 202 proposed links and 40 shared proposals before loading the [grading labels](score.py) and reviewer decisions. The number of evidence questions increased from 129 to 135 across the 100 initial orders. A matching issue must appear on every affected field and destination to receive full credit. Known C75 examples informed these rules.

- Three additional source requests were flagged. Guide 2028 conflated capture with funds availability. Guide 2098 omitted three secondary product routes. Guide 2192 confused closing a store with closing the API, in both the chapter and caption.
- Three later merge findings now also appear on the first source submission and the superseded approval. Guide 2076 confused payment methods with the merchant account, 2267 obscured who starts Pay at table, and 2325 placed tip entry during authorization. The fourth new shared flag identified the lost Cegid 2.1.12 issue and 2.1.13 fix. All seven newly matched requests cleared on the corresponding approved revisions.
- The existing report-retention prompt on 2192 still matched. Three other partial warnings received no full-item credit. Across all issues automation fully covered only one entire source report and no entire shared return. Independent review remains essential, including the [Android expiry conflict](../../adyen-campaign-75/superseded/adyen-2249/replacement.json).
- The firmware audit for 2220 originally lacked its Mobile POS placement. The new packet requires both destinations and matches the existing [full audit](../../adyen-campaign-75/audit-verification.json). The model preserves all four audit calls across three samples.

### One correction recommended before C76

[Guide 2115 on the Salesforce Commerce Cloud page](../../../../../wiki/concepts/adyen-salesforce-commerce-cloud.md#L63) says “requests for merchant accounts and selected stores.” The [December evidence](../../../../../raw/adyen/docs/plugins/salesforce-commerce-cloud/supported-payment-methods/2026-12-27.md#L30) makes payment methods the object. [Lines 39–42](../../../../../raw/adyen/docs/plugins/salesforce-commerce-cloud/supported-payment-methods/2026-12-27.md#L39) specify where they apply.

I recommend this wording for independent review. “Merchants can request payment methods for the whole merchant account or, if it has stores, for one or more selected stores.” Keep the existing SFRA and Composable version comparison. [Both answers](../../adyen-campaign-75/attempts/adyen-2115/2/answers.json) already make the distinction. The source and shared warnings identify this same issue. The existing credential prompt on 2192 was resolved by its fourth independent review. No new edit was installed.

## Reproduction

Run `python3 -B tracking/ingest/adyen/replays/2026-12-28-c75-captions/replay.py` from the wiki root to verify without writing. Use `--archive-only` after later wiki updates. Use `--measure` to regenerate the derived replay outputs while the installation still matches.

The replay checked [3,142 archived files](control-hashes.json), 200 captures and 128 installed outputs. For the shared root log it verified every byte from C75 onward in the original file, excluding newer entries above C75. [All 60 focused tests passed](tests.json). The full suite ran 1,061 tests and reproduced the same six GitHub registry failures, with identical tracebacks, as the 1,052-test baseline.

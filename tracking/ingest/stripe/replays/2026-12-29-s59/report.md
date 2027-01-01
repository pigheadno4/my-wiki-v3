# Stripe S59 replay · Standalone answers and earlier correction evidence

**All 29 source returns and 5 combined review returns were flagged on the versions sent back. All 200 saved answers retained their approvals.** The extra checks took 0.38 seconds locally across the batch. Whether they save elapsed time depends mainly on how often a worker fixes a problem before the first review.

The [live S59 control](../../refresh-2026-12-29/S59/results.md) covered 100 Stripe pages, including 86 guides and 14 REST references with existing summaries. This offline replay reused all 303 calls, both dates of each source, the saved decisions and every revision. It made no new model calls and did not change the live wiki, evidence, queue or S59 records. S60 has not started.

## What changed

- [Check each answer before first submission](../../../../../rules/psp/stripe.md#check-each-answer-before-first-submission). Give the worker and independent reviewer the same dated evidence and prompts. Read each answer independently. Check who can act, on what, through which channel, under which conditions and exceptions, and with what result. Compare both dates. Check the caption, definition and quote selection separately.
- [Prepare correction evidence during review](../../../../../rules/psp/stripe.md#prepare-evidence-for-corrections-before-review-returns). Index each version's affected passages, linked pages and contributor chapters while the independent review runs. On return, verify the report and all dependencies again, then suggest every occurrence of the likely decision. Keep every request open until checked. The existing full reviews, queue, concurrency limits and installation gates remain in force.

## Quality

| Check | Saved S59 decisions | Replay result |
| --- | ---: | ---: |
| Source returns across 28 sources | 29 | 29 flagged |
| Changes requested in those returns | 39 | 39 matched across 46 fields |
| Combined returns across four groups | 5 | 5 flagged |
| Changes requested in those returns | 16 | 16 matched across 22 locations |
| Accepted source and combined versions | 102 + 32 | 0 alerts on accepted versions |
| Final answers with independent source review | 200 | 200 verified |
| Answers also checked by a separate route auditor | 6 | 6 verified |
| Exact quotes and installed file hashes | 309 and 137 | All matched |

**How scoring worked.** The [source scan](first-source-scan.json) and [topic scan](first-topic-scan.json) used each submitted version’s text and dated evidence. The [scorer](score.py) then compared those findings with the [saved reports](../../refresh-2026-12-29/S59/returns.json). Every [request match](findings.json) needs the right diagnosis on the original version, the specified fields or lines, supporting evidence and a correction in the next version. Returning a report from the archive alone earns no credit. The older topic checks reproduced 2,582 locations across 40 page versions with zero automatic warnings. Independent reviewers found the historical issues.

- There were 132 worker calls and 131 full source reviews. The original local validator caught a bad quote in S3164 before review. That rejection is separate from the 29 reviewer returns. Two earlier source approvals were revised during combined review, accounting for 102 approved source versions across 100 final sources.
- Two warnings appeared one revision early. S2748 omitted the effect of later invoice metadata edits on the fee. The first S2970 submission omitted fraud challenge eligibility. Each counted once, on the version where the reviewer requested the change. The later appeal-channel issue was checked on S2970’s second submission.
- The combined check located both the pricing topic and S2747’s chapter. It covered the linked general disputes page across all three versions. For each of the 16 requests the first suggested decision contained all required locations. No suggestion automatically settled a request.
- [All answers](answers.json) match the saved [questions, approved text and routes](../../refresh-2026-12-29/S59/answers.md). Six had additional independent audits. These checks establish preservation of reviewed knowledge. They do not measure fresh search, answer generation or the effect of a new prompt on a worker.

**Limit on generalization.** The patterns and scoring criteria were developed with the S59 findings known. The [source helper](../../../../../scripts/stripe_refresh_review.py) had document-specific cues for 28 of the 100 guides or references. The other 72 used general instructions and condition locators. The [combined helper](../../../../../scripts/stripe_correction_prep.py) also uses selected decision patterns. Treat these results as regression coverage. Novel omissions can still escape pattern checks.

## Speed and coordinator work

The [recorded schedule](../../refresh-2026-12-29/S59/events.jsonl) peaked at ten concurrent calls. Fallback was unused. The [reconstructed schedule](schedules.json) retains 132 workers, 131 source reviews, 37 combined reviews and three audits. No retry was assumed to disappear. Setup and installation are outside the first-dispatch to final-release interval.

| Measure | Recorded live S59 | Add all measured checks serially | If 25% of eligible gaps is saved |
| --- | ---: | ---: | ---: |
| Elapsed | 14m 22.68s | 14m 23.06s | 14m 12.74s |
| Pages per hour | 417.3 | 417.1 | 422.2 |
| Time with no active call | 84.11s | 84.48s | 74.16s |
| Time with at least one active call | 778.58s | 778.58s | 778.58s |
| Total individual call time | 6,749.06s | 6,749.06s | 6,749.06s |

The last two columns are **scenarios**. Time with no active call includes waiting and scheduling, and misses coordinator work that overlaps a call. The log does not separate reasoning, editing, evidence lookup and other delays.

### Measured local overhead

In [11 alternating paired trials](measurements.json), local verification took a median 0.475s with the original checks and 0.855s with the additions. The added work timed directly took 0.377s. The medians below are calculated separately.

| Added work | Median per batch |
| --- | ---: |
| Prepare answer cues and check 131 submitted versions | 301.4 ms |
| Prepare evidence across 37 combined revisions | 67.7 ms |
| Recheck dependencies and attach five returns | 8.3 ms |

With the same new code, waiting until each return to prepare its evidence took 34.1 ms across five returns. Earlier preparation cut the local work after receipt by **25.7 ms** while spending more time overall to prepare all versions. The original process did not log this operation separately. The comparison measures the new code in two placements. It cannot show that earlier preparation removes seconds of editing.

### Where elapsed time could change

The [original queue](../../refresh-2026-12-29/S59/coordination.json) took a median **60.25s from return to verification** and **0.32s from verification to dispatch**. The median from recording a correction to verification was 0.11s. Processing five overlapping returns means their individual waits cannot be added together.

| Corrected group and attempt | Return to verified | Verified to dispatch | Eligible idle time |
| --- | ---: | ---: | ---: |
| S0586 / 2 | 19.61s | 0.267s | 0 |
| S1153 / 2 | 60.25s | 0.258s | 0 |
| S2970 / 2 | 107.24s | 0.537s | 24.01s |
| S2745 / 2 | 133.87s | 0.319s | 5.91s |
| S2970 / 3 | 26.77s | 0.513s | 11.36s |

Only **41.28s** remained in idle intervals immediately preceding a corrected review after the final source release and shared-log reconciliation, ending when the correction was recorded. Six reviews interrupted by the independent Adyen log entry retained identical packets, responses and outputs. No recovery, verification or dispatch time is treated as removable.

If preparation shortened those intervals by 10%, 25% or 50%, estimated net savings would be 3.75s, 9.94s or 20.26s after charging the full added cost. These are sensitivity tests. There is no observed live speedup. With no reduction the cost is 0.38s, about 0.04% of the round. New prompt length and human or model review effort remain unmeasured.

## Recommendation for S60

Keep ten shared jobs with fallback to eight and the same independent checks. Measure first-pass returns on unseen routes separately. Of 29 source reports, 21 explicitly mention answers. The immediate follow-up drafts and reviews for those 21 took 42 calls and 1,197.8 call-seconds, 17.7% of summed call time. Some reports included other issues and many calls overlapped. Reducing those retries is the strongest opportunity to test. Track any increase in initial draft or review time alongside the retry count, time before correction and separate audit results.

## Reproduction

From the repository root, Python 3.12 verified these files without requiring the temporary live run.

```sh
python3 -B tracking/ingest/stripe/replays/2026-12-29-s59/replay.py
python3 -B tracking/ingest/stripe/replays/2026-12-29-s59/test_replay.py
python3 -B -m unittest discover -s tests -p 'test_stripe*.py'
```

The first command checks [input and output hashes](pins.json), [235 control files](control.json), the retained baseline and the [quality summary](quality.json). The one-time export checked the original prompt and response bytes for 303 calls and all 37 complete review packets. The default replay checks the archived call records, packet fingerprints and reconstructed versions. Use `--measure` only to regenerate local replay results and timing samples.

All 100 Stripe tests and eight replay tests passed. The negative tests remove evidence from each of the 39 source requests and a required location from each of the 16 combined requests individually. They also substitute wrong versions, change a linked capture, alter a saved answer or audit and exceed the concurrency limit. The S58 replay separately passed its nine returns and 200 answers using its own frozen provider rules.

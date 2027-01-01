# S63 replay · Independent chapters and retry checks

**Four simultaneous Account Sessions chapters would have saved an estimated 155.5 seconds on S63.** A fifth did not help. The useful change was reducing the time spent waiting for one source file. Time with no active model call fell by only 0.4 seconds.

This was an offline replay of the [100-page live round](../../refresh-2026-12-29/S63/results.md). No new answers or model reviews were generated. The new checks preserved the reviewed page and all 200 approved answers. A live run is still needed to measure the effect of changed prompts on draft quality and retry frequency.

## Speed and coordination

The [measured control](../../refresh-2026-12-29/S63/timing.json) and [projected schedules](schedules.json) use first dispatch through final release. Setup and installation are outside the interval. The serial reconstruction reproduces every call start and duration.

| Metric | Live S63 | Four chapters, estimated |
| --- | ---: | ---: |
| Elapsed | 23m 41.5s | 21m 06.0s |
| Pages per hour | 253.3 | 284.4 |
| Initial work through audits | 1,171.45s | 1,015.92s |
| Only Account Sessions left in initial work | 203.18s | 47.65s |
| Wait before combined review | 8.93s | 8.93s |
| Combined review and corrections | 241.13s | 241.13s |
| No active call | 41.11s (2.89%) | 40.70s (3.21%) |
| One or two active calls | 352.00s | 172.72s |
| Average active calls | 7.17 | 8.05 |
| Peak calls | 10 | 10 |
| Calls and summed runtime | 398 / 10,191.82s | 398 / 10,191.82s |

Elapsed time falls **10.94%** and throughput rises **12.29%**. The idle share rises because the whole round is shorter. This measure includes coordinator work and waiting whenever no role was running. It cannot isolate coordinator CPU time.

| Maximum simultaneous chapters on this file | Projected elapsed | Seconds saved |
| ---: | ---: | ---: |
| 1 | 23m 41.5s | 0.0 |
| 2 | 21m 50.6s | 111.0 |
| 3 | 21m 50.0s | 111.5 |
| 4 | 21m 06.0s | 155.5 |
| 5 | 21m 06.0s | 155.5 |

The [scheduler](timing.py) keeps all work fixed through the last admission for another destination at 897.3 seconds. The first six chapters stay on their original schedule. Five remaining chapters can take unused slots as other reservations end. Payout details waits for Balances and Payouts list. Payout reconciliation waits for Balance report. Tax settings follows Tax registrations because the guides link to one another. The fourth slot starts that two-step sequence early enough to change the finish time. Manifest order still determines assembly.

The original 10-job limit never fell back. A separate sensitivity check drains the existing pool to eight at 897.3 seconds and then permits at most eight active reservations. That projects **21m 15s**, about 146.5 seconds faster than the original. It does not simulate an eight-job start.

Every call keeps its measured duration, including failed attempts and their full rechecks. Each moved job keeps the time inside its reservation and its recorded admission delay. The combined phase moves intact. Estimates assume comparable service latency and no extra review cycles. No time is credited for preventing retries.

### Measured local work

In [11 alternating warm pairs](measurements.json), the median serial reconstruction and validation took 61.0 ms. Adding the frozen projections, assembly, retry checks, evidence comparisons and 98 placement checks took the total to 210.0 ms. The median paired increase was **147.9 ms**. This is the cost of one local replay pass with loaded records. It excludes model time, loading the common index, live dispatch and repeated checks at runtime. Charging the full difference once outside the scheduled work leaves 155.4 seconds of estimated savings.

## What the checks caught

The [new rules](../../../../../rules/psp/stripe.md#draft-independent-account-sessions-chapters) keep one coordinator in charge of each physical file. The [helper](../../../../../scripts/stripe_section_review.py) permits read-only chapter work only after all routing and dependency checks pass. A changed predecessor, disputed anchor or shared prose edit requires rechecking the affected work. The assembled owner still requires independent combined review.

| Original case | Replay result |
| --- | --- |
| S2980, Smart Disputes | Both requests for missing evidence block automatic retry. Neither subsequent role pair had the requested lines. Rebuilt both pairs offline with 13 verified lines from three S59 and S61 captures. The saved approval still covers the narrower statement about evidence preparation. The combined page retains the disagreement about timing. |
| S3009, expanding responses | The initial scan found one collision in 98 titles. The guide and API reference differed only in capitalization. The replacement guide anchor is distinct and the original reference remains. The superseded second approval remains in the record. |
| S2730, onboarding | Four local failures matched “fill in” inside “prefill information.” Feedback now includes the substring and surrounding text. All four original failures remain. The fifth draft passed the original validator, independent review and answer audit. |
| S2718, migration | The original worker and reviewer received the same verified S2661 evidence once each. Missing, altered and duplicated versions were rejected in both roles. |

See the [retry records](feedback.json), [chapter comparisons](chapters.json) and [negative tests](test_replay.py). The new checks directly identified three reviewer requests and four local blocks. The other returns relied on the original independent judgments.

## Knowledge quality and custody

- Rebuilt 15 attempts for the 11 chapters from worker fields. Checked private candidates against one frozen owner and matched every original serial candidate. Assembling the approved chapters in manifest order reproduced the exact installed owner. The comparison uses archived content and conveys no new approval for a changed prompt.
- Matched [26 source returns and 8 combined returns](corrections.json) to 34 source requests and 13 combined requests. Checked the affected answer, chapter, caption or file changed, the return reached the next role, and the approved version survived. Also verified nine classification returns and three reopened sources. The four local validator blocks are counted separately.
- Verified [128 full handoffs](handoffs.json), 40 combined review versions across 32 groups, 495 exact quotes, 98 approved placements, 96 before-and-after pairs and all four new captures. The original first-pass results remain 72/98 source drafts and 25/32 combined groups.
- Rebuilt the [answer record](../../refresh-2026-12-29/S63/answers.md) byte for byte. [All 200 answers](answers.json) retained their approvals, including 196 factual answers and four direct lookups. Eight additional checks on four pages remained intact. No blind query benchmark was run.
- Matched all 113 installed files and validated 111 typed pages. Kept prior raw attachments in order across 55 existing sources. Both documented disagreements remain visible. No affected routing conflict was found. The 65 unrelated duplicate catalog keys remain outside scope. See [quality checks](quality.json).
- Verified 363 archived inputs and the live checkpoint before and after the replay. The [export](capture.py) checked original prompt, answer and packet hashes before the rule edits. The [snapshot](snapshot.json.gz) stores frozen text, packets, evidence blocks and selected control prompts. Future runs use the repository archives. No private runtime directory is needed.

## Reproduction and next decision

Run from the repository root with Python 3.12. The first command also checks the current installed files, rules and queue. Omit `--live` once the wiki advances. Add `--measure` to time another local comparison without replacing the recorded measurements.

```sh
python3 -B tracking/ingest/stripe/replays/2026-12-29-s63/replay.py --live
python3 -B tracking/ingest/stripe/replays/2026-12-29-s63/test_replay.py
python3 -B -m unittest discover -s tests -p 'test_*stripe*.py'
```

All 154 Stripe tests and eight replay tests passed. The repository suite had the same six pre-existing failures in `test_github_registry` before and after the change, across 1,172 and 1,179 tests respectively.

Use up to four independent chapters **when this owner qualifies** within the existing shared budget. Keep unrelated owners serial within each file. Track the time left on the last owner, the number of blocked retries and first-pass acceptance on the next approved round. S64 remains queued. No wiki, raw, campaign status or Git publication changes were made.

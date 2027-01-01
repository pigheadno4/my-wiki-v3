# Adyen C77 approval replay · December 29, 2026

**The replacement review can follow the ordinary recording path.** With all 337 historical calls retained, the replay projects **60.84 seconds less elapsed time**. Directly validating and persisting the replacement took a median of **2.16 ms** in local tests. A live campaign has yet to measure the full handoff under load.

The [Adyen rules](../../../../../rules/psp/adyen-ingest.md) now require [verification of the rendered packet](../../../../../scripts/adyen_evidence.py) before dispatch and [advisory comparisons](../../../../../scripts/adyen_crosscheck.py) for the chapter, caption, answers and combined claims. The [recording helper](../../../../../scripts/adyen_approval.py) handles completed full reviews, including explicitly authorized replacements. The coordinator checks current reservations and holds, records an existing approval once, then queues the affected contributions. An identical notification can reconcile a missed event. It cannot create a second decision. The live wiki, queue, earlier pilot and C77 campaign files were left unchanged.

## Speed and coordinator work

| Measure | [Original live C77](../../adyen-campaign-77/results.md) | Replay on the same schedule |
|---|---:|---:|
| First dispatch through validation | 29m 23.86s | 28m 23.02s |
| Sources per minute | 3.061 | 3.171 |
| No call active | 110.20s | 49.35s |
| At least one call active | 1653.66s | 1653.66s |
| From replacement release to validation | 159.31s | 98.46s |
| Model calls / peak shared slots / fallback events | 337 / 10 / 0 | 337 / 10 / 0 |

**Projected change** is 3.45% less elapsed time and 55.2% less time without an active call. The idle measure includes waiting, final preparation, installation and validation. It cannot measure CPU use. The projection would move the final Platforms review from 28m 26.76s to 27m 25.92s after the start.

### Where the delay came from

In the original event log, the 107 ordinary approvals had a median release-to-record interval of 0.84 ms and a maximum of 3.46 ms. The replacement script for 3071 checked the authorized fourth submission and returned the verdict. The ordinary source handler also recorded a decision and started preparing the approved contribution. The replacement decision was recorded in a separate step **86.192s** after release. The log does not identify every activity in that interval.

Two related reviews were still running. The last completed call released 61.822s before 3071 was recorded. To preserve the dependency order the replay waits for the Internal Transfers and Webhooks decisions, which took the first **24.384s** after replacement release. The remaining **61.809s** can affect completion. The replay keeps the original 10.532s from the last prerequisite to the Platforms proposal and the rest of the 16.014s through dispatch, including packet preparation and admission. It retains the original duration of the final call, installation and validation.

The two schedules have the same call dependencies, durations, slot cap, audits, retries, withdrawals, reopenings and replacement. The release callback moves the private decision earlier. Only the final proposal, dispatch and close can move earlier on the model timeline. Original elapsed time is reproduced within 0.093 ms. The [previous pilot](../2026-12-29-c77-evidence/report.md) illustrated an alternative with one fewer call. Both estimates address the same period. Their savings cannot be added together.

### Local measurement

Across [11 alternating paired trials](trials-ns.json), the common hash and stored precheck comparison took 32.32 ms at the median. With the live helpers the median was 999.64 ms. The median paired addition was **967.66 ms** for all 90 sources, ranging from 958.45 to 1081.76 ms. Component medians were 361.05 ms for the evidence index, rendered packet checks and review bindings, 424.88 ms for cross-page checks and 181.89 ms for the recording path. Medians need not sum.

The replacement validation and atomic file write took 1.95–4.93 ms. This is a local operation after release. It excludes any future queue wait, human deliberation, model latency and response to additional prompts. Inputs were preloaded and expected packet sections prepared outside the timed loops. Timing includes the new binding checks and temporary decision writes. The model charges the paired extra work serially, retaining existing costs on ordinary approvals. It counts the replacement write once inside the interval covered by the other two reviews. If the coordinator cannot service the release promptly, savings shrink.

## Knowledge quality

| Check | Original C77 | Verified in replay |
|---|---:|---:|
| Source returns / individual changes | 37 / 58 | 37 / 58 |
| Combined returns / individual changes | 19 / 44 | 19 / 44 |
| Reopened approvals / affected sources | 18 / 17 | 18 / 17 |
| Approved sources / shared pages | 90 / 24 | 90 / 24 |
| Reviewed answers / located quotes | 180 / 450 | 180 / 450 |
| Independent sample passes / reciprocal placements | 3 / 93 | 3 / 93 |

The [replay](approval_replay.py) scanned all 144 drafts and 45 combined proposals before scoring. It verified each of the [102 original requests](../2026-12-29-c77-evidence/findings.csv), subsequent decisions and [180 exact question and answer bindings](../2026-12-29-c77-evidence/answers.csv). All [108 temporary approval records](decision-hashes.json) matched their final or superseded original in every field except the new recording timestamp. Repeated callbacks produced no duplicate decisions. The replay reused existing reviews and answers. It cannot test fresh answer accuracy.

**Packet validation** rejected the same two of [337 dispatches](contracts.json). Guide 3071’s fourth worker and its original reviewer received both POST `/transfers` captures twice instead of the two dated `balancePlatform.transfer.updated` captures. This accounts for one historical return. The replacement had all four required captures, a separate independent reviewer and explicit permission for the unchanged fourth submission. Both rejected packets, the failed review and all 36 other source returns remain recorded. The new checks would stop faulty messages before dispatch. This comparison credits no avoided calls or faster corrections.

**Advisory checks** reproduced the [pilot’s 72 prompts](../2026-12-29-c77-evidence/prompts.csv) across 37 inputs, including 15 field comparisons across 11 pairs of then-approved contributions. Matching issues appeared on all [18 reopened approvals](../2026-12-29-c77-evidence/reopenings.csv). All items were covered in only **3 of 37 source returns** and **7 of 19 combined returns**. There was at least one signal in 15 combined returns. Three source requests and 22 combined requests received full early coverage, another two combined requests received partial coverage. The remaining 75 individual changes were preserved through reviewer decisions alone. Of 27 prompts without a matched request, four appeared on an input approved at some point and none survived on the final inputs. The single final-source date question was settled by historical placement evidence in the combined reviews. These rules were developed with known C77 examples. Keep independent review.

## Verification and reuse

All 2,910 C77 archive files and the [previous pilot](../2026-12-29-c77-evidence/checksums.json) matched. Live checks covered all 631 selected source hashes, the earlier two guide repairs, queue files and 117 complete installed files. The shared log retains three newer Stripe Android entries. Its original header and complete C77 section through the end of the file match the installed hash.

[Tests](tests.json) passed for all 85 Adyen cases. The full suite grew from 1,071 to 1,086 tests and reproduced the six existing GitHub registry failures with identical failure text. [18 negative controls](negative-controls.json) on temporary copies of the replacement verified refusal on changed evidence, missing permissions, stale sessions, a hold or a withdrawn order.

Run from the repository root with Python 3.12. The default check uses the archived packet receipts, current helper pins and the installed wiki. Use `--archive-only` after wiki or queue changes. Add `--calls` with the original temporary message directory to reverify all rendered bytes. The `--measure` option additionally requires those originals and rewrites this replay’s measurements. Existing [results](results.json) and [checksums](checksums.json) allow inspection without rerunning any model.

```sh
round=tracking/ingest/adyen/replays/2026-12-29-c77-approval
python3 -B "$round/approval_replay.py"
python3 -B "$round/negative_controls.py"
```

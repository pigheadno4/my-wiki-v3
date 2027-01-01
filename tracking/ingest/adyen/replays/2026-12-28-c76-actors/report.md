# Adyen C76 replay · December 28, 2026

**Keep the actor check and prepare shared contributions early.** The updated checks flagged all six sources later reopened by shared review. Preparing evidence incrementally reduced the local work remaining at assembly by 77.6%. Elapsed time stayed near 30m 56s excluding the approval hold. Measure the wait for the first proposal in the next live round.

This [offline replay of C76](../../adyen-campaign-76/results.md) reused 29 guides, 71 API Explorer references and every original review. The live wiki, all captures, the control archive and [the remaining 90 entries](../../adyen-campaign-76/queue-after/progress.json) stayed unchanged. C77 has not started.

## Knowledge quality

| Check | Original C76 | Replay |
|---|---:|---:|
| Source reports / requested changes | 70 / 143 | 70 / 143 verified |
| Shared returns / requested changes | 15 / 29 | 15 / 29 verified |
| Reopened approvals / replacements | 6 / 6 | 6 / 6 verified |
| Approved sources / shared pages | 100 / 22 | 100 / 22 verified |
| Fixed answers / quoted passages | 200 / 499 | 200 / 499 verified |
| Independent samples passed / reciprocal placements | 3 / 104 | 3 / 104 verified |
| Reopened approvals with a matching early signal | 0 / 6 | 6 / 6 |
| Specific actor assignments flagged on the superseded submissions | 0 / 14 | 14 / 14 |

The [actor rule](../../../../../rules/psp/adyen-ingest.md#check-who-is-named) separates the party addressed by a passage from an account in a path and the credential holder. The [checker](../../../../../scripts/adyen_actors.py) indexes the dated evidence and checks every overview, detail section, change, caption and answer independently. The rendered warning must agree with the change. A prompt goes to the same independent reviewer. It cannot accept or reject work.

The [six reopenings](reopenings.csv) involved eight manual-capture assignments, five refund-loss assignments and one Afterpay support responsibility. All 14 matched on the affected approved versions and cleared on the replacements. All six owners showed a relevant concern on attempt one. **11 of the 14 specific assignments appeared on attempt one.** The remaining assignments appeared later in 2821 answer one, 2822's change and 2857 answer two. Repeat the check after every correction. The two fourth attempts and the authority extension belong to C76 only.

### What automation caught

Both scans processed all 176 source drafts and 37 shared submissions before [scoring](score.py). C76 examples informed rule design. These results measure regression coverage. They do not predict first-pass acceptance on unseen examples.

| Early coverage | Original checks | Updated checks |
|---|---:|---:|
| Whole source reports with every item flagged | 0/70 | 2/70 |
| Source requests fully / partly flagged | 0 / 0 | 5 / 1 |
| Whole shared returns with every item flagged | 0/15 | 2/15 |
| Shared requests fully / partly flagged | 0 / 0 | 3 / 1 |

The [172-item ledger](findings.csv) checks every request against the original verdict, next correction and final independent approval. The 70 source reports concern 56 owners. Four source reports and three shared returns had at least one matching signal. Evidence in a shared packet counted only if its exact affected source receipt was present. The account-structure diff stayed the same when the source and evidence changed. Its new review was required. The shared payment-method claim was detected in the proposed text itself.

On 2853, the checker flagged both answers but missed a separate omission in the chapter about the same-terminal requirement. On terminal management, the attribution warnings left a historical scope correction for the reviewer. The other 137 source requests and 25 shared requests received retention credit only. Historical review preserved all findings. No improvement in first-pass acceptance, avoided calls or fresh query accuracy was assumed.

The [prompt ledger](prompts.csv) contains 50 added prompts across 18 submissions. Of these, 24 matched a scored target and 26 were outside those labels. Of the 26, 23 occurred on earlier versions, including repeated concerns before the affected approval. Three reached final versions. The three existing passenger-format prompts were preserved separately. The [200 answer bindings](answers.csv) verify questions, answers, owners, URLs, both captures and independent approvals. These are the original answers.

### Two records to review before C77

1. **2821, Afterpay support.** The [dated change and comparison answer](../../adyen-campaign-76/attempts/adyen-2821/4/worker/answer.json) assign the contact and monitoring obligation to the merchant. [December line 59](../../../../../raw/adyen/api-explorer/Management/latest/get/merchants/%28merchantId%29/paymentMethodSettings/2026-12-27.md#L59) addresses the reader. The [2822 correction](../../adyen-campaign-76/attempts/adyen-2822/3/worker/answer.json) already keeps the role open. Suggested wording is “Use a real customer support address you monitor. Afterpay uses it as your support contact.” Retain the prohibited address types and the prior description.
2. **2857, tipping app.** The [comparison answer](../../adyen-campaign-76/attempts/adyen-2857/4/answers.json) uses “the caller’s own tipping app.” [Lines 155 and 430](../../../../../raw/adyen/api-explorer/Management/latest/patch/merchants/%28merchantId%29/terminalSettings/2026-12-27.md#L155) address the reader. “Caller” may be shorthand for that reader, but it can also mean the credential holder. Prefer “Set it to true only when your own app that handles tipping is installed on that terminal. Set it to false if your app is absent.” The first answer already makes that distinction.

These are review recommendations. No revised wording was installed.

## Speed and coordinator work

The [preparation rule](../../../../../rules/psp/adyen-ingest.md#prepare-each-approved-contribution) stages private evidence, conflict notes and proposed rows for each independently approved contributor. [The helper](../../../../../scripts/adyen_preparation.py) binds the route, baseline, dependencies, receipt, answers, review and capture hashes. The coordinator waits for a full set of current approvals before combining or dispatching. Every reopened receipt invalidates its provisional work.

[Rebuilding all 37 orders](proposals.csv) required 178 contributor preparations on demand and 110 when staged. Of those 110, 83 were available before the final contributor and six were discarded on reopening. All 37 matched their original evidence, supplements, projected rows, proposal and output hashes, including all 22 final pages. Additional evidence selected by an order was expanded only when that order was available. Coordinator-written cross-source prose was reused at final assembly.

### Measured local work

| Median across 11 paired trials | On demand | Updated |
|---|---:|---:|
| Preparation before assembly, including discards | 0 | 63.6 ms |
| Preparation remaining at assembly across 37 requests | 109.4 ms | 24.5 ms |
| Total evidence preparation | 109.4 ms | 87.9 ms |
| Median per assembly / 95th percentile | 2.18 / 9.13 ms | 0.33 / 2.40 ms |
| Checks, scheduling and all evidence preparation | 1,379.8 ms | 1,392.6 ms |

The new actor checks took 37.2 ms, including 17.2 ms before dispatch. The median paired change for all timed work was +15.3 ms, ranging from +0.9 to +78.5 ms. Medians are calculated independently. The [trials](trials-ns.json) alternate execution order using the same in-memory inputs and evidence policy. Both paths use the same preparation helper, with fresh construction at assembly for the control. Archive reads, independent hash verification, scoring and reporting were outside these timers. The recorded C76 preparation phase was broader and took 1.676 seconds summed across requests.

### End-to-end timing

| Dispatch through validation | Recorded schedule | With measured work | 25% earlier proposal work | 50% earlier proposal work |
|---|---:|---:|---:|---:|
| Including hold | 36m 24.7s | 36m 24.7s | 36m 12.8s | 36m 06.1s |
| Excluding hold | 30m 56.0s | 30m 56.0s | 30m 44.1s | 30m 37.4s |
| Pages/min excluding hold | 3.23 | 3.23 | 3.25 | 3.27 |
| No active calls excluding hold | 63.48s | 63.48s | 58.60s | 59.97s |
| Median wait to first proposal across 22 topics | 26.70s | 26.70s | 20.83s | 14.58s |
| Median wait for a prepared review to start | 3.76s | 3.76s | 9.24s | 10.87s |

The [schedule](schedule.csv) retains all 392 durations, dispatch order, dependencies, review delays, six reopenings, three audits, two exceptional corrections, final validation and the 328.713s approval hold. The pool peaked at ten. Fallback to eight remained available and was never triggered. The control reproduces every dispatch and finishes within 0.001s of recorded C76. The small discrepancy comes from rounding. Time without a call is computed from the union of all active intervals. It misses coordinator work that overlaps model calls.

The [primary model](timing.py) keeps the observed interval between the last approval and the first proposal. It charges each actor check before review, accounts for private preparation at approval and limits any reduction in packet preparation to the recorded time for that order. Preflight cost is reported separately. The projected change in elapsed time was under 0.01s. There is no measurable throughput gain here.

**The last two columns are hypothetical.** If private work moved 25% or 50% of the first proposal delay for each of 18 multi-source topics into the interval between first and last approvals, the batch would finish 11.9s or 18.6s earlier. The simulation caps the shift at the available interval, keeps single-owner and retry delays and enforces the same dispatch order. Earlier readiness can increase queue wait. The recorded gaps include other coordinator work and waiting. The replay cannot establish how much of that time can actually move.

## Verification and next step

Keep ten shared jobs with fallback to eight. Resolve the two wording concerns before C77. In the next authorized live round, measure the interval from final approval to first proposal separately from evidence preparation and dispatch wait. Monitor late source reopenings and the number of genuinely new warnings.

The replay checked [3,168 C76 files](control-hashes.json), 200 captures and 126 installed outputs. The shared log contains a later Stripe entry. The checker verified the exact C76 log suffix with the original header, plus every other file in full. [All 70 focused tests passed](tests.json). The full suite ran 1,071 tests and reproduced the same six GitHub registry assertion failures as the 1,061-test baseline, with identical tracebacks.

From the repository root, run `python3 -B tracking/ingest/adyen/replays/2026-12-28-c76-actors/replay.py` for a read-only check. After later wiki or queue updates, add `--archive-only`. Use `--measure` to replace derived timing results only while the installation matches. See the [summary](summary.json), [scan](scan.json) and [checksums](checksums.json).

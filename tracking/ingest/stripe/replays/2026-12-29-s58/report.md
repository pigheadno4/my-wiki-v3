# Stripe S58 · Corrected reviews and recurring instructions

**The replay caught all nine historical returns. All 200 previously approved answers passed the reuse checks.** Applying the two [Stripe rules](../../../../../rules/psp/stripe.md#check-the-same-decision-across-the-whole-topic) to the recorded schedule would save about eight seconds on this batch. The larger benefit is finding related issues in the first review.

The [S58 control](../../refresh-2026-12-29/S58/results.md) covers 100 Stripe sources, 34 concept pages and 33 review groups. The replay used the same 46 imported drafts and 230 completed calls, made no new model requests and changed no control, wiki, raw or queue files. S59 has not started.

## Timing and coordinator work

| Measure | Recorded S58 | Dispatch after each saved validation batch | Dispatch each verified group |
| --- | ---: | ---: | ---: |
| First dispatch through final release | 27m 51.5s | 27m 43.5s | 27m 43.5s |
| Pages per hour | 215.4 | 216.4 | 216.4 |
| Time with no active call | 624.2s | 616.4s | 578.7s |
| Time with at least one active call | 1,047.3s | 1,047.0s | 1,084.8s |
| Sum of individual call intervals | 6,667.3s | 6,667.3s | 6,667.3s |
| Combined reviews including corrections | 42 | 42 | 42 |

The last two columns are **estimates**. The [schedule replay](schedules.json) kept all 234 dispatches, including four timeouts and their retries, the ten-to-eight fallback, two reconciled warnings and the 127.6-second recovery gap. It held the first 225 dispatches fixed, then changed only when the nine corrected versions could start. The S55 work done before S58, initial setup and final installation are outside every column.

- The saved control has a 386.0-second gap before corrected reviews. Most of it preceded the first recorded edits. Counting the entire gap as removable would overstate the benefit.
- Dispatching immediately after the original batch checks would save almost the same elapsed time as dispatching each group independently. Five groups could start roughly 77 seconds earlier with individual release. The final subscription correction still determined the finish, with only 8.3 seconds available after its checks.
- With separate releases, elapsed time without an active call falls by **45.5 seconds (7.3%)**. Reviews overlap one another less, so occupied wall time increases while total call work stays the same. The net saving is **8.0 seconds (0.48%)**. Intervals without calls include preparation, scheduling and waiting. They do not measure coordinator CPU.
- In [11 alternating local trials](measurements.json), the median control verification took 0.137s and the expanded replay took 0.459s. The added work measured directly took 0.322s, including 0.303s for the topic checks and 0.019s for binding and scheduling. Both modeled schedules charge the entire increment serially. Eight extra seconds of review or correction effort would erase the projected gain.

### Scheduling assumptions

The original process logged group edits to whole seconds and emitted successful validation markers for each wave. It did not record individual validation completion times. The batch estimate uses the [saved preflight logs’ last-write times](validation-times.json) as proxies for completion. The per-group estimate uses the end of the second containing the last saved edit for each group, plus the full observed interval from the last edit in its wave to the wave’s validation marker. Both retain every recorded correction, review duration and dependency, including the earlier attempt budgets. No earlier drafting, avoided review, reduced prompt size or faster service is assumed. The figures are conditional on those timestamps and on independent verification being possible at the assumed times.

## Knowledge quality

Each detection had to identify the exact assembled version, decision, original claim location and supporting raw owner and lines. The scanner received complete reconstructed topics, source chapters and evidence. It did not receive the review verdicts, correction instructions or accepted pages as an answer key. [Scoring](score.py) matched the resulting [findings](findings.json) to the saved requests separately.

| Combined topic | Returns detected | Requests matched | Decision checked |
| --- | ---: | ---: | --- |
| Subscriptions | 2/2 | 3/3 | Initial collection exceptions, delayed fulfillment in webhook rows and entitlements |
| Pricing table | 1/1 | 1/1 | Links to the exact variable and currency testing instructions |
| Dynamic payment methods | 1/1 | 2/2 | Redirect settings and version-independent update safeguards |
| Surcharge | 1/1 | 2/2 | Capture amount boundary and receipt responsibilities |
| Radar | 1/1 | 1/1 | Screening scope for supported setup methods |
| Wero | 1/1 | 3/3 | Amount limit, app flow, confirmation and bank-dependent disputes |
| Stripe Tax | 2/2 | 6/6 | Calculation inputs, address replacement and precedence, recording, warnings and sourcing |
| **Total** | **9/9** | **18/18** | **30/30 graded locations** |

The [first scan](initial-scan.json) covered 8/9 complete returns and 17/18 requests. It missed the Illinois ship-from preview and raised four prompts on approved pages. After adjusting scope for historical text, navigation, versioned instructions and preview language, the revised checks found all 30 locations with zero prompts on the 33 approved versions. There were four additional prompts on returned versions. Two identified the later entitlements and saved-address issues in the first versions. The others flagged an additional access instruction in both subscription versions.

This is a **retrospective regression test**. The patterns were refined on S58. Their ability to find unfamiliar mistakes and the time needed to resolve new prompts remain unmeasured. The [live rule](../../../../../rules/psp/stripe.md#dispatch-each-corrected-topic-when-ready) keeps full independent review and the single installation gate. It grants no new campaign authority.

### Answer and installation checks

All 200 [question and answer pairs](answers.json) matched the exact saved question, accepted worker response, distinct full reviewer, evidence hashes and published answer record. The 14 independently sampled answers passed their existing audits, including the recovered linked passage for S1157. The replay also checked 306 verbatim quotations, all 100 raw pairs and diffs, reciprocal routes, 42 combined versions and 138 historical output hashes. It used archived versions, preserving later shared edits. There was no fresh answer generation, grading or blind retrieval benchmark.

## Recommendation for S59

Keep the 10/8 limit and use the two safeguards. Record each return, correction start, final edit, verification completion and dispatch separately. Track how often the first review catches related mistakes, how many second corrections remain and how much review time the extra prompts consume. The largest remaining opportunity is getting the last correction ready sooner.

## Reproduce

From the repository root, run the following offline checks.

```sh
python3 -B tracking/ingest/stripe/replays/2026-12-29-s58/replay.py
python3 -B tracking/ingest/stripe/replays/2026-12-29-s58/test_replay.py
```

The first command checks the 234 saved control files, reconstructs the original packets’ topic changes and verifies the results without writing. Add `--measure` to replace the local timing estimates with eleven new paired trials. The one-time [export](capture.py) checked all 276 prompt and response records, including 46 earlier workers, and the full 42 review packets before preserving the missing historical topic baselines, shared outputs and edit times. The replay does not require the temporary run directory.

All 89 Stripe tests and seven replay tests passed. The full 1,123-test suite reported the same six GitHub registry failures as the original S58 run. See [test results](tests.json), [quality checks](quality.json), [control hashes](control.json) and [implementation hashes](pins.json).

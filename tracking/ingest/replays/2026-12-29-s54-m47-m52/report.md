# Stripe S54 and Metronome M47–M52 replay

December 29, 2026 · [Pilot rules](../../../../rules/psp/stripe-metronome-pilot.md) · [Comparison](comparison.json) · [Audit and correction records](verification.json)

**The pilot freed an estimated 427 model seconds and left the projected finish times unchanged.** The 19 removable checks were extra route audits on Metronome pages that had already passed full independent review. The last reviews in M51 and M52 still set each round’s finish time. The saved evidence supports a 5.7% reduction in model work on the 58 completed Metronome pages. The earlier 33% estimate assumed that many corrections could be avoided. This replay found no basis to claim those savings.

Live ingestion remains paused. The pilot covers 169 distinct December 29 captures, including all eight M48 jobs and three held M50 jobs. The 11 open cases remain outside installed throughput and quality totals. No fresh calls, live rule changes, wiki edits, queue transitions or approvals were made.

## Speed

Model seconds sum the time each call occupied a slot, including unsuccessful transports. Parallel calls overlap. The proposed figures remove only eligible additional route audits. They assign zero savings to faster corrections, early evidence, reviewer changes or disputed reports.

| Cohort | Pages | Recorded model seconds | Projected model seconds | Seconds per page, recorded → projected | Reduction |
|---|---:|---:|---:|---:|---:|
| S54 installed | 100 | 7,804.8 | 7,804.8 | 78.05 → 78.05 | 0% |
| Metronome installed | 58 | 7,447.5 | 7,020.5 | 128.41 → 121.04 | 5.73% |
| All installed | 158 | 15,252.4 | 14,825.4 | 96.53 → 93.83 | 2.80% |
| Open work to date | 11 | 3,890.3 | 3,890.3 | 353.66 spent per open job | 0% |
| All recorded work | 169 | 19,142.6 | 18,715.6 | Mixed completion states | 2.23% |

The [timing comparison](comparison.json) includes 706 dispatches, 701 completed calls and five capacity failures. The M50 row below reunites its eight installed jobs and three held jobs. The window runs from first dispatch through final recorded release, excluding startup and installation. Rounds overlap with other work. Their windows cannot be added together.

| Round | Installed / selected | Original window | No active call in this round | Additional route calls removed | Model seconds freed |
|---|---:|---:|---:|---:|---:|
| [S54](../../stripe/refresh-2026-12-29/S54/results.md) | 100/100 | 24m 42s | 85s | 0 | 0 |
| [M47](../../metronome/refresh-2026-12-29/M47/results.md) | 8/8 | 20m 41s | 262s | 0 | 0 |
| [M48](../../metronome/refresh-2026-12-29/M48/manifest.json) | 0/8 | 106m 06s to date | 4,852s | 0 | 0 |
| [M49](../../metronome/refresh-2026-12-29/M49/results.md) | 12/12 | 27m 07s | 721s | 0 | 0 |
| [M50](../../metronome/refresh-2026-12-29/M50/installation-scope.json) | 8/11 | 32m 23s to date | 874s | 0 | 0 |
| [M51](../../metronome/refresh-2026-12-29/M51/results.md) | 12/12 | 12m 17s | 147s | 6 | 138.0 |
| [M52](../../metronome/refresh-2026-12-29/M52/results.md) | 18/18 | 17m 51s | 336s | 13 | 289.0 |

The schedule replay first reproduced every original M51 and M52 interval to microsecond precision. For each alternative it allowed a retained call to move earlier only if the round had a continuous free slot for its entire duration. It preserved dispatch order, same-job dependencies, retry delays, source and audit completion before merge, and observed merge preparation intervals. It never borrowed another round’s capacity or exceeded three Metronome jobs. The shared fallback remained eight. Under these constraints both windows were unchanged. Freed slots could help a different ready job in a live run. That effect remains unmeasured.

## Coordinator overhead

[Local measurements](metrics.json) use seven alternating runs after warm-up. The control repeated raw identity and hash checks, quote verification, prior-body reconstruction and receipt checks on every saved draft. The pilot added schema comparisons, literal warnings, paired passages and audit selection. Archive loading, independent model work, grading, logging and installation are outside the timer.

| Local checks | Original checks, median | With pilot checks, median |
|---|---:|---:|
| S54 installed | 23.1 ms | 87.6 ms |
| Metronome installed | 15.5 ms | 35.1 ms |
| Held work | 6.4 ms | 21.2 ms |
| All 169 together | 45.9 ms | 144.1 ms |

The new preflight added about **98 ms** across the whole set. The in-round gaps above include approval waits, other active rounds and preparation. The event log cannot isolate live coordinator CPU or prove a reduction in approval latency. M48’s long window is especially misleading as a measure of coordinator effort.

### Where the last few minutes went

The [M52 events](../../metronome/refresh-2026-12-29/M52/events.jsonl) show two separate disputes after all initial drafts were in. The following intervals run from the first review release to the second release for the same role and item.

| Review | Wait before recheck | Recheck | Total interval |
|---|---:|---:|---:|
| [M0246 quote at line 78](../../metronome/refresh-2026-12-29/M52/reviews/M0246.json) | 60.2s | 35.1s | 95.3s |
| [M0228 combined review of staging links](../../metronome/refresh-2026-12-29/M52/reviews/M0228.json) | 70.3s | 18.1s | 88.4s |

Together they occupied **183.7 seconds**. The second quote audit used the identical route packet. Both staging links already pointed to the approved heading and the second merge produced identical output hashes. Supply the exact quote and heading comparisons on the first pass, then measure whether these disputes recur. The replay credits no time savings for them. In M51 the last work was a different pair of corrections to the threshold and custom-field guidance, both requiring semantic checks.

## What the five changes did

1. **Literal and history checks.** Verified 824 located quotations across 252 submissions, including 232 comparisons with earlier source bodies. Four early submissions preserved the body but omitted the comparison capture from the evidence list. The saved final versions of M0080 and M0143 include those links. Ten prompts on nine drafts surfaced possible identical-value mistakes. No final installed candidate triggered those prompts. A repeated term in a reviewer response is a request to inspect the evidence, never a reason to dismiss the whole response.
2. **Risk-based audits.** Kept the original three fixed samples per round and all initial reviews, source audits, combined reviews and corrections. The initial policy would remove 24 route checks. Expansion restored two in M49 and three in M50. M48 stays fully in scope, including the incomplete checks. M52’s disputed first quotation on M0246 matched line 78 exactly and passed independent recheck on the identical route packet. That narrow exception enables 13 of the 19 skips. With expansion on every first nonpass, only M51’s six skips survive, freeing **138 model seconds** or **1.85%** of completed Metronome work. The pilot made no change to S54’s original audit coverage.
3. **Reviewer comparison.** The archives contain four same-draft source escalations and three same-packet audit escalations. Sol High’s first matching decisions used 236.9 seconds in total. Astra High used 170.4 seconds. All seven prompts differed, and all seven cases were selected after difficulty. Astra passed six and returned M0079’s misleading integer-limit comparison. Subsequent checks still found a false GCP contradiction on M0258 and a cross-guide gap on M0195. These data cannot establish a reviewer win rate. There were **zero matching Astra Medium Metronome reviews**. A fair future test would give both reviewers the same frozen packets, including clean cases, and independently adjudicate disagreements.
4. **Bounded corrections.** Compared all 83 consecutive draft changes across the seven rounds. Three changed just one answer. Two had an explicit full-review order and the third was reopened by a downstream audit. No correction qualified for a narrower review under the recorded orders. Preserve all prior decisions and use the diff to focus the reviewer’s attention.
5. **Linked evidence before merge.** The retrospective checks prepared both sides of all six later Stripe companion requests, the spend-tracker contract schema, and both rollover and access-type comparisons. The checks supplied relevant evidence or exact anchor comparisons for each of the 21 historical merge returns. This measures evidence availability. The original independent reviewers made the semantic decisions. The rules were informed by these cases and need testing on an unseen round.

## Knowledge quality

| Check | S54 installed | Metronome installed | Open cases |
|---|---:|---:|---:|
| Independent full first reviews present | 100 | 58 | 11 |
| Installed sources with exact hashes and approved merge dependencies | 100/100 | 58/58 | None counted |
| Original answer checks verified from saved approvals | 200/200 | 116/116 | None counted |
| Original extra route answer checks | 6/6 | 116/116 | None counted |
| Extra route answers retained in proposed workflow | 6 | 78 | Keep all pending work |
| Recorded nonpasses retained | 35/35 | 47/47 | 46/46 |

Every omitted route check had passed on its first attempt. All 316 installed answers match their original approved source results and answer books. The archived 122 additional route decisions on individual answers were checked as controls. The proposed workflow would repeat 84 of them. These checks reconstruct existing approvals. Blind retrieval accuracy remains unmeasured.

All **128 nonpass reports** remain visible, comprising 83 source returns, five replacement returns, one final-resolution return, four source-audit returns, 14 route-audit returns and 21 combined returns. Reports include repeated and disputed judgments. Keeping them demonstrates that the sampling change would not have dropped these historical findings. It does not show that automation can independently detect 128 different knowledge errors.

### Difficult cases

| Case | Evidence or decision preserved |
|---|---|
| M0079, invoice pagination | Both schemas have an integer limit of 1–100. Both captures use `next_page` in the response and query. The fourth and fifth drafts trigger separate checks. |
| M0256, AWS | The second draft repeats the same IAM action in a spelling warning. The fourth reviewer repeats the same heading from line 23 as a discrepancy. Keep the review open for independent resolution. |
| M0258, GCP | The fourth draft labels matching delivery fields and values a contradiction. The fifth draft removed this warning. Its separate review remains unresolved. |
| M0214, token billing | Lines 105 and 599 use the same Adaptive Pricing name. Preserve the separate collection-method and settlement requirements. |
| M0195 and M0201, credits | Pair the ordinary prepaid example with the rollover tier. Separately compare the fiat-only postpaid rule with the tie-breaker list. Keep the usage-applicability question open. |
| M0018, historical invoices | The second draft described `preview` as its own predecessor. The prompt clears on the next draft. M0018 and the other four M48 jobs with source and route approvals still await collective closure. |
| S4544, Stripe Apps | Pair the CLI guide with the upload guide’s local-manifest and custom-object version thresholds. The later attachment return and successful recheck are retained. |

The scoped wiki validator passed all 228 source and topic files. Metronome capsule validation passed. The ten new tests passed. The full suite ran 1,105 tests with the same six pre-existing GitHub registry failures as the earlier run.

## Recommendation

Keep full first reviews. Use paired evidence and precise disagreement checks on the first pass. Retain the extra route checks for disputed or reopened sources. Adopt selective sampling only with the evidence and expansion gates above. Keep the existing reviewer assignment until a matched test is available. The 11 pending jobs already spent 3,890 model seconds, about 70% of it on corrections, retries and rechecks. Preventing repeated reviews on those difficult cases is the best next speed experiment.

## Reproduction

Run from the repository root while the paused checkpoint is intact. The recorded benchmark used Python 3.12.

```sh
python3 -B tracking/ingest/replays/2026-12-29-s54-m47-m52/replay.py
python3 -B -m unittest tests.test_refresh_pilot
```

[Inputs](inputs.json) pin the original round records. [The snapshot](paused.json.gz) holds the temporary M48 handoffs and pre-round source and topic text, with the original digests checked on load. [Preflight](preflight.json) records submitted-draft checks before grading. [Verification](verification.json) binds findings, audit selections, decisions, linked evidence and answer hashes. The script rejects unexpected changes to frozen results or the live checkpoint. The optional `--bench` flag repeats the timed local passes and refreshes only [metrics](metrics.json).

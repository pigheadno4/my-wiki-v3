# Adyen C74 · December 28, 2026

**C74 is live. It took 31.9 seconds longer than C73 for 100 guides.** Time with no active model call fell by 19.3 seconds. Time with at least one active call rose by 51.2 seconds. All 116 reciprocal links reached the intended section without a heading correction. Independent reviewers still requested substantial corrections to earlier summaries and fixed answers.

C74 covered [positions 242–341](manifest.json) of the December 27 shortlist. The coordinator installed 14 shared concepts, 100 existing guides, two catalogs and two logs. [341 of 631 entries are complete](queue-after/progress.json). The [remaining 290](queue-after/remaining.csv) include 129 changed guides, 107 changed API Explorer entries and 54 new guides. C75 has not started.

## Three repairs before the clock started

- [Afterpay, guide 775](prior-corrections/adyen-775/answers.json) now cites line 1878 immediately beside the manual-capture prerequisite in the first answer. The live chapter already stated the requirement correctly.
- [Alipay+, guide 787](../../../../wiki/sources/adyen/source-adyen-docs-payment-methods-alipay-plus.md) now identifies the API credential as the holder of the payment-methods read and write role. The earlier answer already named the credential.
- [Cash App Afterpay, guide 1029](../../../../wiki/sources/adyen/source-adyen-docs-payment-methods-cash-app-afterpay-api-only.md) now explains that merchants may cancel an uncaptured payment. After capture they must refund if they want to return funds. The dated correction and [reviewed answer](prior-corrections/adyen-1029/answers.json) carry the same distinction.

All three [corrections](prior-corrections/installed.json) passed independent review in four review calls. Two answer texts supersede the archived versions. The earlier [C73 archive check](control-checks.json) covers all 2,556 files pinned in the replay. The repair work is separate from C74 timing.

## Speed and coordination

| Live measure | [C73](../adyen-campaign-73/results.md) | C74 |
|---|---:|---:|
| First dispatch through installed validation | 24m 05.9s | 24m 37.8s |
| Guides per minute | 4.15 | 4.06 |
| Preflight through installed validation | 25m 25.1s | 25m 36.8s |
| Earlier and current raw, decimal MB | 13.43 | 7.46 |
| At least one call active | 1,411.9s | 1,463.2s |
| No active call | 33.9s (2.35%) | 14.6s (0.99%) |
| Final preparation / installation / validation | 9.28 / 0.24 / 3.02s | 9.55 / 0.25 / 2.91s |
| Local checks on drafts and shared proposals, summed | 3.22s | 6.41s |
| Source review handoff, median / 95th percentile | 0.029 / 20.39s | 0.026 / 13.71s |
| Prepared shared review wait, median / 95th percentile | 8.16 / 38.61s | 3.22 / 31.64s |
| Overlap of source calls and shared review | 351.8s | 349.6s |
| Draft / full review / sample audit / shared review calls | 161 / 161 / 3 / 25 | 167 / 167 / 3 / 22 |
| Total dispatches | 350 | 359 |
| Median draft / full review | 44.7 / 25.8s | 44.0 / 25.1s |
| Source correction calls, summed | 4,795.6s | 5,275.5s |

**End-to-end time rose 2.2% and throughput fell 2.2%.** The [comparison](comparison.json) uses [live C73 measurements](../adyen-campaign-73/metrics.json), excluding the offline replay estimates. Both runs reached ten simultaneous jobs without a fallback to eight or a transport failure. The preflight interval includes local startup and event log initialization. A first initialization stopped before any dispatch. The measured live interval excludes the later queue write and report.

The [event log](events.jsonl) gives an observable measure of coordinator overhead. Take elapsed time and subtract the union of all model-call intervals. That remainder fell **57.0%**. It includes waiting and validation and omits coordinator work during calls. The summed checks and call durations overlap with other work and cannot be added to elapsed time. The [handoff distributions](quality-comparison.json) also show a longer maximum wait for one prepared shared review, 61.9s versus 42.0s.

### Where the time went

| Consecutive intervals from the [timeline](timeline.json) | C73 | C74 |
|---|---:|---:|
| First approval of every distinct guide | 1,332.2s | 1,319.0s |
| From that point until every replacement had approval | 0.0s | 122.3s |
| From final source approval until the last call ended | 100.4s | 22.3s |
| Through installed validation | 13.3s | 14.2s |

The first 100 approvals came 13.3s earlier. Two combined reviews reopened approved captions. [Transfers, 1819](superseded/adyen-1819/replacement.json) distinguished initiating a transfer through the API from monitoring it through webhooks or Customer Area. Its 80.5s recheck overlapped other source work. [Online banking Slovakia, 1394](superseded/adyen-1394/replacement.json) attributed a platform conflict to the wiki analysis. Its 62.2s recheck came after the first 100 approvals. The 122.3s interval also includes waiting for the initial shared review, handling the request and other overlapping calls. The interval cannot be assigned entirely to the recheck. Only the captions changed in both replacement submissions. Each received full independent review and a new shared review.

The batches have different content. C74 processed 44.5% fewer raw bytes. Both had 27 pairs of at least 100,000 bytes. First submissions that held through final review rose from 8 to 11 in that group and fell from 39 to 33 among the other 73. C74 had 14 shared pages versus 18, with only four single-contributor pages versus 13. Online payments combined 46 contributions and Platforms combined 29. These differences limit conclusions about the effect of either optimization alone.

## Knowledge quality

| Review outcome | C73 | C74 |
|---|---:|---:|
| Approved guides by final attempt, first / second / third | 47 / 45 / 8 | 44 / 45 / 11 |
| Returned source reports / individual requests | 61 / 120 | 65 / 124 |
| Reopened source approvals after shared review | 0 | 2 |
| Returned shared reviews / individual requests | 7 / 13 | 8 / 13 |
| Approved shared pages | 18 / 18 | 14 / 14 |
| Approved guides / fixed answers | 100 / 200 | 100 / 200 |
| Verified verbatim quotations | 498 | 500 |
| Independent sample passes | 3 / 3 | 3 / 3 |

**Placement checks.** The coordinator verified 115 [existing entries](heading-pins.json) before dispatch, 112 under Sources and three under Related. One new entry for guide 1945 was reviewed under Sources in Platforms. All [116 placements](final-routes.json) matched the installed headings, captions and owners, including 16 secondary destinations. Heading corrections fell from nine reports across five guides to zero. The [C73 configuration](../replays/2026-12-28-c73-routing/report.md) had eight rows that diverged from the generic heading. C74 had three. A draft shared note citing a guide outside the destination was stopped locally before dispatch. Its UPI Autopay evidence remains with the approved Tokenization contribution.

**Completeness checks.** The rules ran against individual answers, chapters, dated comparisons, earlier summaries, captions and combined changes. The [pre-draft questions](first-pass.json) and the [checks after drafting](review-findings.json) serve different purposes. There were eight specific post-draft warnings on seven submissions. Only four of the 65 returned submissions had any such warning. Three warned submissions were approved. The only shared warning occurred on a proposal that passed. A warning on a submission does not demonstrate that it identified every requested change. The complete coverage on known C73 issues did not generalize to these new guides. Independent review remains essential.

| [Requested fields per source report](report-fields.json) | C73 | C74 |
|---|---:|---:|
| Correct a fixed answer | 42 | 45 |
| Clarify an older wiki statement in the visible correction | 12 | 25 |
| Both answer and earlier statement | 7 | 14 |
| Either or both | 47 | 56 |
| Revise a caption | 2 | 5 |
| Move an entry to a different heading | 9 | 0 |

These are overlapping report counts. I used the saved C73 replay labels and classified the C74 requests by what needed editing. For example, the [Czech payout](attempts/adyen-1825/1/reviewer/answer.json) and [financial UI](attempts/adyen-1892/1/reviewer/answer.json) reviews mention answers but request chapter corrections. Caption changes discovered later by combined reviews are counted separately.

Review resolved consequential differences. The [multi pay-in revision](merge-review/adyen-multi-pay-in/2/proposed.diff) distinguishes payment allocation from the refund split logic pilot and identifies when Adyen applies the fallback. [Financial products](merge-review/adyen-financial-products/2/proposed.diff) separates the general Capital description from UK merchant cash advance wording. [Platforms](merge-review/adyen-platforms/2/proposed.diff) identifies the balance account as the object being changed and the applied payout schedule as the constraint.

The [200 fixed answers](queries.csv) received full source review, with a [separate sample](source-audit.json) covering the transfer statement, platform structure and API management of split configurations. All three passed without expansion. The approval counts establish review completion. We did not run a fresh blind query benchmark, so independent retrieval accuracy and query latency remain unmeasured.

## Verification and next steps

[Installed validation](validation.json) checked all 118 paths, 200 snapshot hashes, 100 unique owners, and 3,206 distinct entries in each catalog. [Schema validation](validator-scoped.txt) passed for all 116 typed pages. The index and root log passed separate reconstruction and link checks. [Whitespace](whitespace.txt) passed. The [backlink check](link-audit.json) accounted for 619 earlier references. The [review records](verification.json) cover 359 distinct sessions and all 167 source submissions. One [large pair](packed/adyen-1870.json) used a losslessly reconstructed shared passage. Prior captures, earlier chapters and original receipts are retained.

The coordinator transcribed the comparison round as C72 in the original dispatch receipt. The [correction](authorization-correction.json) preserves the original hash and records the requested C73 baseline. The [dispatch contract](dispatch-contract.md), [actual C73 comparison](comparison.json) and C74 scope agree.

Before C75, replay two checks on these saved results.

1. **Check retained claims against both dates before drafting the answers.** Flag a change in who acts, when a rule applies, what must happen and what remains optional. Use the same evidence to verify each answer separately. Start with [platform onboarding](attempts/adyen-1866/1/reviewer/answer.json), [reserve coverage](attempts/adyen-1954/1/reviewer/answer.json) and [capture dates](attempts/adyen-1113/1/reviewer/answer.json). Score the 56 reports requiring an answer or historical correction and measure extra warnings on accepted work.
2. **Review caption attribution and action scope before releasing the source.** Check who identified a conflict, which object is changing and which channels initiate, track or cancel an operation. Use the five returned captions and both later reopenings, especially [1394](merge-review/adyen-online-payments/1/answer.json) and [1819](merge-review/adyen-platform-internal-transfers/1/answer.json). Keep independent combined review and verify that all 65 source reports and eight shared returns are still covered by the review process.

The estimates for a future replay must keep the 80.5s and 62.2s rechecks separate from possible wall-clock savings. No further batch, commit or push was started.

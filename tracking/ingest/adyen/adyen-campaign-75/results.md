# Adyen C75 · December 28, 2026

**All 100 guides are live. C75 took 30m 37s, up 5m 59s from C74.** Both campaigns reached ten simultaneous jobs with no transport failures or fallback to eight. The increase in time with no active call explains just 9.6 seconds of the difference. More guides needed corrections, independent reviews took longer and the guides touched ten more shared pages.

C75 covered [positions 342–441](manifest.json) of the December 27 shortlist. The [installation](promotion/installed.json) updated 24 shared concepts, 100 existing guides, two catalogs and two logs. All 200 dated captures remain intact. [Validation](validation.json) found 3,206 unique Adyen sources and no duplicate owners.

## Six repairs completed before C75

Eight independent reviews cleared [six earlier guides and eight replacement answers](prior-corrections/installed.json). The [archive check](control-checks.json) verified all 2,747 pinned C74 files.

- [1171](prior-corrections/adyen-1171/answers.json) separates gift card cancellation from expiry when a balance remains unpaid.
- [1184](prior-corrections/adyen-1184/answers.json) identifies who confirms the returning shopper payment and who generates its cryptogram. It separates merchant-initiated payments and corrects the earlier handler citation.
- [1428](prior-corrections/adyen-1428/answers.json) and [1429](prior-corrections/adyen-1429/answers.json) keep the configured Canadian PAD disclaimer when the merchant hides the default button and submits with its own button.
- [1809](prior-corrections/adyen-1809/answers.json) flags the Czech CZK discrepancy on both dates. The support table lists Regular only. Wire appears in cutoff and test data, which alone cannot establish availability.
- [1908](prior-corrections/adyen-1908/answers.json) clarifies that the next available payout priority is tried automatically only when the first is unavailable.

## Speed and coordinator overhead

| Live measurement | [C74](../adyen-campaign-74/results.md) | C75 |
|---|---:|---:|
| First dispatch through installed validation | 24m 37.8s | 30m 36.8s |
| Guides per minute | 4.06 | 3.27 |
| Preflight through installed validation | 25m 36.8s | 32m 04.6s |
| Both captures, decimal MB | 7.46 | 7.47 |
| No active call | 14.6s (0.99%) | 24.2s (1.32%) |
| Local draft and merge checks, summed | 6.41s | 8.37s |
| Preparation / installation / validation | 9.55 / 0.25 / 2.91s | 8.16 / 0.25 / 2.92s |
| Draft to review wait, median / 95th percentile | 0.026 / 13.71s | 0.018 / 18.37s |
| Prepared shared review wait, median / 95th percentile | 3.22 / 31.64s | 1.15 / 47.06s |
| Draft / independent review / audit / shared review calls | 167 / 167 / 3 / 22 | 179 / 179 / 4 / 40 |
| Total calls | 359 | 402 |
| Median draft / independent review | 44.0 / 25.1s | 46.8 / 31.0s |

The [live comparison](comparison.json) excludes the six repairs, queue updates and reporting. Elapsed time rose **24.3%** and throughput fell **19.5%**. Preflight includes startup retries before dispatch. The interval without a model call measures gaps in activity. Coordinator work can also overlap active calls, so this measure cannot establish total coordinator CPU time.

[Event timing](timeline.json) places 263.4 of the extra 359.1 seconds before every guide had received its first approval. [Average concurrency](concurrency.json) over that interval was 9.56 jobs in C75. During the remaining 254.4 seconds it averaged 1.97. Time from the last call to validation fell from 14.2 to 12.7 seconds.

[Repeat drafts and reviews](workload.json) consumed about 1,340 additional seconds of combined job time, just over half the increase across all calls. Shared reviews used about 526 additional seconds. These calls ran concurrently. The two batches had similar total bytes but different subjects and review requirements, so the timing difference cannot isolate the effect of the new checks.

## Knowledge quality

| Reviewed outcome | C74 | C75 |
|---|---:|---:|
| Initial approvals before shared review | 46 | 36 |
| Final approvals on attempt 1 / 2 / 3 / 4 | 44 / 45 / 11 / 0 | 34 / 54 / 11 / 1 |
| Source reports / requested changes | 65 / 124 | 75 / 175 |
| Shared pages approved | 14 | 24 |
| Shared reviews returned / requested changes | 8 / 13 | 16 / 47 |
| Reopened guides | 2 | 4 |
| Approved guides / reviewed answers / exact quotes | 100 / 200 / 500 | 100 / 200 / 500 |
| Independent audit samples passed | 3 of 3 | 3 of 3 |

Both checks ran on the live batch. [Advisory results](check-coverage.json) show where independent review added value.

1. **Earlier claims and dated evidence.** The checker flagged the report availability and data retention distinction in guides 2191 and 2192. Independent reviewers requested both corrections. Only [2192](attempts/adyen-2192/4/reviewer/answer.json) used the [authorized fourth attempt](exception.json). The full independent review confirmed that reports remain available after closure and past data is retained. The guide does not promise access to all historical data.
2. **Standalone captions and all destinations.** Automated checks raised no shared-page warning. Independent reviewers reopened [2076](superseded/adyen-2076/replacement.json) for the object of the request, [2267](superseded/adyen-2267/replacement.json) for who starts Pay at table and [2325](superseded/adyen-2325/replacement.json) for when tipping occurs. [2249](superseded/adyen-2249/replacement.json) also needed the Android SDK card-reader exception separated from the Tap to Pay-only app. All [113 installed placements](final-routes.json) were verified, including 13 secondary links.

The first firmware audit lacked an already reviewed secondary link. A [fresh independent audit](audit-verification.json) passed both placements with unchanged source and answers. This accounts for four audit calls across three samples. All findings were resolved. The [200 reviewed answers](queries.csv) measure ingestion acceptance. A fresh blind query benchmark would be needed to compare retrieval accuracy.

## Next decision

[441 of 631 entries are complete](queue-after/progress.json). The [190 remaining](queue-after/remaining.csv) comprise 29 changed guides, 107 changed API Explorer entries and 54 new guides. C76 has not started.

Before changing concurrency, replay C75 with two changes. Check the actor, object and timing of each caption against its surrounding shared page earlier. Schedule the last outstanding contributors to large shared pages sooner. For audit completeness, include every projected link in the initial review packet. Keep the 75 source reports, 16 shared returns and 200 approved answers as controls. Use the [verification script](verify_results.py) from the wiki root to reproduce the current checks, or pass `--archive-only` after later wiki updates.

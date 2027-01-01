# Adyen C76 · December 28, 2026

**Installed and verified.** C76 refreshed 29 guides and 71 existing API Explorer references in the [live Adyen wiki](../../../../wiki/adyen-index.md). Positions 442–541 of the December 27 [shortlist](../refresh-2026-12-27/shortlist.csv) keep their earlier chapters and both dated captures. The [queue](queue-after/progress.json) now has 90 entries remaining, comprising 36 revised API references and 54 new guides. Items 1054 and 1059 remain separate.

The [guide 2115 repair](prior-corrections/installed.json) preceded dispatch. The Salesforce Commerce Cloud caption now says merchants can request payment methods for the whole merchant account, or for one or more selected stores when the account has stores. Its chapter and answers were already accurate. The [two catalog copies](prior-corrections/catalogs.json) were updated during the hold. The repair and its independent review were recorded separately.

## Speed and coordinator work

C76 took **36m 24.7s** from first dispatch through installed validation. Excluding the recorded **5m 28.7s** approval hold leaves **30m 56.0s**, 19.2 seconds longer than C75. The job limit reached ten in both runs, with no fallback or transport retries.

| Live measurement | [C75](../adyen-campaign-75/results.md) | C76 |
|---|---:|---:|
| Sources, guides / API Explorer | 100 / 0 | 29 / 71 |
| Current and prior raw bytes | 7,471,405 | 6,487,498 |
| First approval for all 100 owners | 26m 22.4s | 26m 09.1s |
| First dispatch through installed checks | 30m 36.8s | 36m 24.7s |
| Excluding recorded hold | 30m 36.8s | 30m 56.0s |
| Pages per minute excluding hold | 3.27 | 3.23 |
| Time without active calls, including hold | 24.16s | 392.19s |
| Time without active calls, excluding hold | 24.16s | 63.48s |
| Time with at least one call running | 1,812.66s | 1,792.56s |
| Local draft and shared checks, summed | 8.37s | 2.41s |
| Draft to review handoff, median / 95th percentile | 0.018 / 18.37s | 0.019 / 12.67s |
| Prepared shared review wait, median / 95th percentile | 1.15 / 47.06s | 3.76 / 21.73s |
| Final preparation / installation / validation | 8.16 / 0.25 / 2.92s | 13.25 / 0.96 / 3.02s |
| Draft / full review / audit / shared calls | 179 / 179 / 4 / 40 | 176 / 176 / 3 / 37 |

The [event comparison](comparison.json) includes the full pause. The [independent timing check](independent-verification.json) subtracts only the interval from the recorded review hold to the authority extension. The gap between model calls around that hold was 364.27 seconds. The other 35.56 seconds of that gap remain in the adjusted result. No-call time measures inactivity across all model slots. Coordinator work can overlap calls, including the independent catalog reconstruction. Summed local checks and overlapping wait intervals cannot be added to elapsed time. Preflight through validation was 32m 04.6s for C75 and 37m 41.6s for C76, including the hold. Reporting and queue updates follow validation.

## What the two changes did

**Prioritizing contributors.** The scheduler gave 28 assignments priority across ten shared topics. Replaying all 100 recorded decisions reproduced the order. Selection took 5.44 ms in total. The 95th percentile wait for an assembled page fell 54%, although median wait rose. By the time every source had an initial approval, 15 of 22 C76 topics had passed, compared with 19 of 24 in C75. Median time from initial contributor approvals to a first proposal rose from 19.0 to 26.7 seconds. The [topic timeline](coordination.json) includes waiting and concurrent work in that interval.

**Checking captions in context.** Reviewers received each proposed caption with its own source, previous row, heading and destination. The checks covered 187 projections over 176 submissions and verified 104 final placements. All three preselected audits passed on the first call. C75 took four audit calls for three approvals. Three C75 reopenings changed a caption. None of the six C76 reopenings changed a caption, though shared review still needed supporting catalog evidence for SFO1. The deterministic caption check raised no flags on C76. Independent reviews caught the remaining actor errors in source text and answers.

The captures were 13.2% smaller overall. On C76, 7 of 29 guides and 35 of 71 API references retained their first approval. The mix and task sizes differ from C75, so these measurements cannot attribute gains to either rule alone. The first approval milestone improved 0.84%. After the hold adjustment, total elapsed rose 1.05%.

## Knowledge quality

| Observed outcome | C75 | C76 |
|---|---:|---:|
| First review approved, before later reopenings | 36 | 45 |
| Approved on first attempt after all challenges | 34 | 42 |
| Source reports / requested changes | 75 / 175 | 70 / 143 |
| Shared returns / requested changes | 16 / 47 | 15 / 29 |
| Approved sources reopened | 4 | 6 |
| Approved fourth attempts | 1 | 2 |
| Final source / shared approvals | 100 / 24 | 100 / 22 |
| Located quotations | 500 | 499 |
| Reviewed answers verified | 200 / 200 | 200 / 200 |
| Independent sample passes | 3 / 3 | 3 / 3 |

The [six reopened records](timeline.json) concern who performs manual capture, whose tipping app is installed or who bears losses from fraudulent or duplicate unreferenced refunds. The merchant ID in an API path identifies settings scope. It does not by itself identify the responsible party. At the [checkpoint](checkpoint/results.md) two sources had reached the three-attempt limit. The [C76 exception](exception.json) allowed one further correction per exhausted item. Both answer pairs changed, both full reviews passed, and the affected shared pages passed with the replacement receipts. The [resolution](review-resolved.json) links those approvals to installed validation. Other shared fixes included the SFO1 LAN connection order, settlement currency and report timing qualifications, and different skipped-event catalogs.

All [200 fixed answers](queries.csv) were checked against the current receipts and both snapshots. This round did not run a fresh blind query benchmark. [Scoped validation](validation.json) checked 124 typed pages within 126 installed files, with separate checks for the index and root log. Both catalogs contain 3,206 unique owners, comprising 3,190 website sources and 16 repository sources. The website sources now point to 3,731 unique captures. All 3,142 pinned C75 files matched their archived hashes.

## Before C77

Keep the shared ten-job ceiling and fallback to eight. First test an actor check on the six reopened sources and on correctly qualified examples. Compare each answer in isolation with its source passage, especially when the text says “you” and the path identifies a merchant or store. Measure how many late returns that catches and how often it challenges a supported claim. No C77 work has started.

[Review findings](review-findings.json) · [Source comparisons](reviewed-changes.csv) · [Scope and evidence](manifest.json) · [Quality and timing distributions](quality-comparison.json) · [Read-only verification script](verify_results.py)

Run `python3 tracking/ingest/adyen/adyen-campaign-76/verify_results.py` from the repository root. After later changes to the wiki or rolling queue, use `--archive-only` for the archived checks.

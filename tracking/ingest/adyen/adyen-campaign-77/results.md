# Adyen C77 · December 28, 2026

**Installed and verified in the [live wiki](../../../../wiki/adyen-index.md).** C77 processed the final 90 selected pages, comprising 36 revised API Explorer references and 54 new guides. The shared pool reached ten jobs. No fallback to eight, timeouts or transport retries occurred. Drafts, independent reviews, sample audits, corrections and combined reviews all used the same pool.

C77 finished **7m 01s sooner** than C76 on the clock. After excluding C76’s documented approval hold, the difference was **1m 32s** on ten fewer sources. Throughput after that adjustment **fell 5.3%**. First approvals were faster, but resolving conflicts across pages took much longer.

## Repairs before dispatch

- **2821.** The [payment method settings comparison](../../../../wiki/sources/adyen/source-adyen-api-explorer-management-latest-get-merchants-merchantid-paymentmethodsettings.md) and its second answer now say that you monitor the real customer support email address that Afterpay uses to contact you. The earlier wording assigned that role to the merchant.
- **2857.** The [terminal settings chapter](../../../../wiki/sources/adyen/source-adyen-api-explorer-management-latest-patch-merchants-merchantid-terminalsettings.md) already stated the condition correctly and is byte-for-byte unchanged. The second answer now says `skipTipConfirmationOnTerminal` may be true only with your own tipping app installed on that terminal. Otherwise it must be false. The prior answer attributed ownership to the API caller.

Two independent full reviews passed. Only the second answer in each pair changed. The [replacement pairs](prior-corrections/queries.csv) supersede those in C76. The [repair evidence](prior-corrections/installed.json) and its validation are separate from C77’s 90 sources and timing. All 3,168 C76 control files matched their archived hashes.

## Live timing

| Measure | [C76](../adyen-campaign-76/results.md) | C77 |
|---|---:|---:|
| Sources | 100 revisions | 36 revisions, 54 additions |
| Documentation guides / API references | 29 / 71 | 54 / 36 |
| Current and earlier raw bytes | 6,487,498 | 3,084,877 |
| First independent approval for every source | 26m 09s | 19m 03s |
| First approvals per minute | 3.82 | 4.72 |
| First dispatch through installed validation | 36m 25s | 29m 24s |
| Recorded full stop for permission | 5m 29s | None deducted |
| Elapsed excluding the recorded stop | 30m 56s | 29m 24s |
| Pages per minute, all elapsed time | 2.75 | 3.06 |
| Pages per minute excluding the recorded stop | 3.23 | 3.06 |
| Time after first approvals excluding the stop | 4m 47s | 10m 21s |
| From preflight start through validation, all elapsed time | 37m 42s | 32m 07s |
| Model calls including any repeated reviews | 392 | 337 |

The main clock starts at first dispatch and ends at successful validation of the installed wiki. C76 recorded a 328.713-second stop between its limit and authorization events. C77 continued other work during approval requests and includes all elapsed time, including the replacement review. No time was subtracted for planning or corrections. C77 had 52.4% fewer raw bytes. C76’s 29 documentation guides were updates. All 54 C77 guides were new and required one capture each. These different batches cannot isolate the effect of either optimization.

## Coordinator work

| Observation | C76 | C77 |
|---|---:|---:|
| At least one active model call | 1,792.56s | 1,653.66s |
| No active call, all elapsed time | 392.19s | 110.20s |
| No active call excluding the recorded stop | 63.48s | 110.20s |
| Median from last contributor’s first approval to first proposed topic edit | 26.70s | 40.61s |
| Median / 95th percentile from prepared topic review to dispatch | 3.76s / 21.73s | 1.47s / 34.53s |
| Median / 95th percentile from draft to reviewer | 0.019s / 12.67s | 0.029s / 20.59s |
| Summed local draft and shared checks | 2.41s | 4.82s |
| Summed assembly of shared review evidence | 1.68s | 2.67s |
| Final preparation / installation / validation | 13.25s / 0.96s / 3.02s | 8.56s / 0.23s / 3.24s |
| Topics dispatched before every source had a first approval | 19 of 22 | 23 of 24 |
| Average active jobs before every source had a first approval | 9.71 | 9.61 |

Time without an active call includes coordination, waiting, installation and checks. It measures elapsed time between calls and after the last call. Preparation, review and model calls overlap. The rows cannot be added. The longest C77 interval without a call was **77.84s** before the last Platforms review. It included recording the replacement approval, rebinding evidence and preparing the final topic. The major delay occurred after the queue had narrowed to a few interdependent pages. More slots would have had little effect then.

**Preparing each approved contribution early** produced 116 preparations. Review invalidated 23 of them and two previous combined approvals. All 93 final placements matched their current receipts. Of those, 60 were already prepared while another contributor to the same topic was pending. Median preparation latency was 6.2 milliseconds. The median wait after preparation fell, while the 95th percentile and the wait for a first proposal grew. The measurements distinguish dispatch delays from time spent resolving cross-page disputes.

**Checking who performs an action** supplied 11 evidence prompts across six owners. The checks ran on all 90 owners and 144 submitted drafts. They produced no automated draft flags. Reviewers still found attribution issues outside those narrow patterns, including the direction of US payouts to smaller local banks and who supplies mobile browser fields. Retain independent review.

## Knowledge quality

| Evidence | C76 | C77 |
|---|---:|---:|
| Final independent source approvals | 100/100 | 90/90 |
| First drafts initially approved | 45/100 | 56/90 |
| First drafts still approved at installation | 42/100 | 46/90 |
| API first drafts retained | 35/71 (49.3%) | 15/36 (41.7%) |
| Documentation first drafts retained | 7/29 (24.1%) | 31/54 (57.4%) |
| Source review returns / individual requests | 70 / 143 | 37 / 58 |
| Distinct sources reopened after approval | 6 | 17 |
| Combined reviews / returns / individual requests | 37 / 15 / 29 | 45 / 19 / 44 |
| Final shared topics approved | 22/22 | 24/24 |
| Additional independent full-read audits | 3/3 passed | 3/3 passed |
| Verified current quotations | 499 | 450 |
| Reviewed answers bound to the approved source | 200/200 | 180/180 |

C77 issued 144 drafts, 145 source reviews, 3 sample audits and 45 shared reviews in 337 independent sessions. It had 18 reopenings affecting 17 distinct sources. One of the 37 source returns concerned the evidence packet. The others concerned submitted content. Review reports measure correction workload. These are ingestion checks on source-specific questions. No fresh blind query benchmark was run, so downstream retrieval accuracy and latency remain unmeasured.

The [approved exception](exception.json) covered fourth attempts on sources 3071 and 3152 and on the 3D Secure and Internal transfers topics. For 3071 the coordinator supplied the two POST `/transfers` captures twice in the fourth review packet. The [reviewer caught the missing webhook evidence](attempts/adyen-3071/4/reviewer/answer.json). With separate approval, the [replacement reviewer](attempts/adyen-3071/4/reviewer-replacement/answer.json) checked the unchanged draft, both dated POST captures and both dated transfer-updated captures. The coordinator verified each distinct capture occurred exactly once. Both decisions and their time are retained. The failed review took 34.70s and the replacement 31.45s, overlapping other work.

### Findings that changed the wiki

- [Transfers](../../../../wiki/concepts/adyen-platforms.md) and [Webhooks](../../../../wiki/concepts/adyen-webhooks.md) now distinguish the outgoing bank-payout debit from the incoming ordinary internal credit. Booking alone does not prove beneficiary receipt. The [historical commit](supplements/webhook-date.txt) confirms when the two earlier Webhooks captions were added.
- [3D Secure](../../../../wiki/concepts/adyen-3d-secure.md) separates the initiating browser request from its continuations and preserves the distinction between a general web condition and an instruction to resend browser data.
- [Issuing](../../../../wiki/concepts/adyen-issuing.md) identifies conflicting dispute dates, encodings and conditional fields across the POST reference and the creation guides. The wiki leaves unresolved differences explicit.
- [Online authentication](../../../../wiki/concepts/adyen-online-authentication.md) qualifies passkey reuse and liability shift against the specific Google SPA and scheme passkey guides.
- The other new retrieval topics cover [meal vouchers](../../../../wiki/concepts/adyen-meal-vouchers.md), [US FSA/HSA payments](../../../../wiki/concepts/adyen-fsa-hsa.md) and [Managed Risk](../../../../wiki/concepts/adyen-managed-risk.md).

## Coverage and next steps

The [selection check](shortlist-check.json) reconciled C71–C77 to all 631 shortlist positions, unique URLs and wiki owners. All 631 current raw files and 577 earlier captures matched their recorded hashes. Both catalogs have exactly one entry per owner. This cross-round coverage check did not regrade earlier answers. The [queue](queue-after/progress.json) is empty. Items 1054 and 1059 remain outside the selection.

Installation covered 118 files. All [70 Adyen regression tests](adyen-tests.txt) and the [validator on 116 typed pages](validator-scoped.txt) passed. The provider index and root log passed separate link and content checks. All 126 C77 raw hashes, 93 placements, 24 combined review decisions and 180 answer bindings were verified. The [company](../../../../wiki/companies/adyen.md) and [provider index](../../../../wiki/adyen-index.md) cover 3,244 website sources, 16 GitHub sources and 3,821 website captures. C77 remains local and uncommitted.

**Recommended next tests**

1. Validate the operation, URL, date and digest of each requested evidence file before dispatch. Reject repeated primary documents in a supplemental slot. Include the frozen historical passage and its dated provenance when an answer corrects earlier wording.
2. Check claims that span several topics as soon as their sources are ready. Start with the distinction between transfer creation and update, then compare actor, direction and scope across both answers and every affected topic. Keep a single record of the decision and invalidate dependent approvals if the source changes. Replay C77 with its saved decisions before changing the live rules.

The next quality milestone is a cross-round audit with fresh retrieval questions, emphasizing API changes and disagreements across documents. The two separate review items still need a scope decision.

[Comparison data](comparison.json) · [Coordinator timings](coordination.json) · [Review findings](review-findings.json) · [Source changes](reviewed-changes.csv) · [Answer pairs](queries.csv) · [Validation](validation.json) · [Read-only verification](verify_results.py)

From the wiki root run `python3 -B tracking/ingest/adyen/adyen-campaign-77/verify_results.py`. Use `--archive-only` after later wiki changes to skip the live files and rolling queue.

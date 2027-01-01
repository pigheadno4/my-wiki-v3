# Adyen C77 replay · December 29, 2026

**Adopt the evidence check first. Keep the cross-page prompts advisory for the next independent test.** Checking all 337 original packets caught both copies of the same packing mistake, including the one that forced a replacement review. The two checks together added a median **0.49 seconds** of local work to the 90-source batch. This replay establishes no live speedup.

The [pilot rules](pilot.md) and code here are isolated from active ingestion. The [original run](../../adyen-campaign-77/results.md), wiki, queue and active rules were left in place. No new models, reviews, answer generation or collection were used.

## Knowledge retained

| Verified against the original | Live C77 | Replay |
|---|---:|---:|
| Source returns across 34 owners | 37 | 37 |
| Individual changes in source returns | 58 | 58 |
| Combined returns across 13 topics | 19 | 19 |
| Individual changes in combined returns | 44 | 44 |
| Approved source files / combined pages | 90 / 24 | 90 / 24 |
| Reopened approvals across 17 owners | 18 | 18 |
| Reviewed answers / located quotations | 180 / 450 | 180 / 450 |
| Reciprocal placements / independent sample passes | 93 / 3 | 93 / 3 |

All [102 requests](findings.csv) match the original feedback or the next combined order, the following decision and the final review. Each of the [180 answers](answers.csv) matches its question, source owner, canonical URL, dated raw hashes, exact submitted text and approving review. There are 146 distinct question texts and 180 distinct answers. This tests preservation of the reviewed work. It says nothing about fresh answer accuracy or query latency.

## What could have surfaced earlier

Every scan covered 144 drafts and 45 combined proposals, including withdrawn versions. The source reviews number 145 because one draft received a replacement review. The original prechecks recorded zero automatic findings, zero mechanical failures and zero combined flags. Reviewers made the historical decisions. Known C77 examples informed the [initial checks](consistency.py). We froze that scan before matching individual requests, then added a [second pass](refinements.py) after inspecting the misses. Both are regression results on this batch.

| Early signal on the exact input | Initial pilot | After inspecting misses |
|---|---:|---:|
| Source returns fully covered | 3/37 | 3/37 |
| Source requests fully / partly covered | 3 / 0 of 58 | 3 / 0 of 58 |
| Combined returns with any matching issue | 14/19 | 15/19 |
| Combined returns with every request covered | 4/19 | 7/19 |
| Combined requests fully / partly covered | 15 / 3 of 44 | 22 / 2 of 44 |
| Reopened approvals with a signal for the reason they were reopened | 15/18 | 18/18 |
| Advisory prompts matched / total | 34/60 | 45/72 |

A match requires a warning about the affected field or a missing item in the right evidence packet. For a combined return the affected source version must be bound to that proposal. Full coverage requires each material part of the request. Receipt hashes and the [scoring rules](score.py) keep later repairs out of earlier scans. A signal tells reviewers where to look. It cannot certify their eventual answer.

**The packing error was preventable.** C77 guide 3071 required September 15 and December 27 captures for both POST `/transfers` and `balancePlatform.transfer.updated`. The fourth worker and its original reviewer each got the primary operation twice. Both packets failed the check. The authorized replacement supplied all four correct documents and passed with the same draft, answers and receipt. This accounts for two faulty packets, one source return and one replacement call. The other 335 packets passed the capture checks. The [fingerprints](attachments.json) cover 698 complete capture occurrences, including nine source packets with supplemental evidence. The 45 combined reviews included 178 contributions with full captures and 30 with selective evidence.

**The cross-page checks helped most with late returns.** The first pass caught the mobile redirect attribution, the difference between an outgoing payout deduction and an incoming internal credit, and two missing warnings about duplicate `returnUrl` values within a single Sessions request. The first pass missed the SDK wording in 435, the missing historical correction in 2922’s second answer and the beneficiary-reference conflict in 3152’s second draft. That draft already had a different warning about booking. It receives no initial credit for the reopening. The refined scan matches all [18 withdrawals](reopenings.csv) on their original versions. The relevant drafts were available **48 to 973 seconds** before the first affected proposal, with a median of **260 seconds**. These intervals overlap. They show how early a reviewer could investigate each issue.

For guide 3152, the October 31 update chapter had limited its deduction conclusion to a bank payout. The separate creation chapter generalized it. The final approval supersedes an earlier request attributing the generalization to the update chapter. The replay preserves the original request and later correction. The October 31 caption placements were checked against the two actual additions in Git, independently of the September 15 raw dates.

**Gaps remain.** Even the refined pass left 55 source requests and 20 shared requests entirely to reviewers. Two more shared requests were only partly flagged, involving 3D Secure request stages and the dated transfer correction. Some surviving topic prose and detailed issuing-dispute conditions need independent interpretation. The reporting review also lacked visibility of the Raw Sources section for 3184. Both links were present on the candidate. A selective packet can show the two links without repeating the entire chapter.

The [refined prompts](prompts.csv) include 48 on 26 drafts and 24 on 11 proposals. Of 72 prompts, 27 were outside matched labels, including four on inputs that were approved at some point. One prompt reached a final source version. The dated caption proof in both final shared reviews resolved it. No unmatched prompt remained on a final input. Unmatched prompts are not established false positives. The [first-scan ledger](initial-prompts.csv) is kept separately.

## Speed and coordinator work

| Measure | Recorded C77 | Replay with all calls | If correct evidence went out first |
|---|---:|---:|---:|
| Dispatch through validation | 29m 23.86s | 29m 24.35s | 28m 22.54s |
| Sources per minute | 3.061 | 3.061 | 3.172 |
| No active model call | 110.20s | 110.68s | 67.76s |
| Calls / peak jobs | 337 / 10 | 337 / 10 | 336 / 10 |
| Difference from recorded time | — | 0.49s longer | 61.32s shorter |

**Only the first column is live.** The second retains every original call, retry, audit, approval delay, reopening and combined review. It charges the full median extra local cost serially, with no overlap credit. Ten shared jobs were sufficient. No fallback to eight occurred. The recorded union of active intervals was 1,653.66 seconds. Replay baseline error was under 0.001 seconds. Time with no calls includes waiting, installation and validation, so it cannot be read as coordinator CPU time.

The [11 paired trials](trials-ns.json) alternate order after warming both paths. The common check hashes the same preloaded captures and original prompts and verifies saved precheck inputs. Adding the catalog, packet checks and comparisons raised the local median from 32.68 ms to 519.98 ms. The median paired increase was 486.56 ms, with a range of 485.79 to 508.93 ms. Component medians were 41.09 ms for catalog construction, 234.08 ms for packets and 211.93 ms for comparisons. They are independent medians. The control is a local integrity check over stored inputs. It does not reconstruct the original model or the complete live coordinator. Actual time to read or resolve new prompts is unknown.

**The final column models one possible schedule.** The failed 34.70-second review fully overlapped other work. Deleting it alone saves zero exclusive time. The [timing model](timing.py) places the 31.45-second successful review at the original review start, keeps the 86.19-second approval-recording delay, waits for both other final topics and retains the 16.01 seconds from the last approval to Platforms dispatch. Only the last topic and subsequent installation move. That could recover 61.32 seconds after local cost, about 3.5%, if earlier processing was available. If the coordinator recorded approval at its original time, this benefit disappears. No other avoided calls or review savings were assumed.

## Verification

The [control inventory](control-hashes.json) covers all 2,910 files in the C77 archive. The original archive verifier also checked the 3,168 C76 controls. All 631 live Adyen owner hashes, both pre-C77 repairs and the queue matched. Of 118 installed files, 117 matched in full. Three newer Stripe Android entries were prepended to the shared log during the replay. The original full-file log check therefore fails. The scoped check verifies the exact original header plus every byte from the C77 entry onward. The newer entries were preserved.

All 14 [pilot tests](test_pilot.py) and 70 existing Adyen tests passed. The [test comparison](tests.json) records the same six GitHub registry failures with identical failure text before and after the replay, across 1,071 existing tests.

From the repository root, run the read-only verification and focused tests with Python 3.12.

```sh
pilot=tracking/ingest/adyen/replays/2026-12-29-c77-evidence
python3 -B "$pilot/verify.py"
python3 -B "$pilot/test_pilot.py"
```

Use `--archive-only` for verification after the wiki or queue advances. The portable replay checks the saved attachment inventory against the dispatch hashes and exact raw captures. To check the actual rendered messages again, add `--calls` followed by the original temporary prompt directory when available. Full prompts are excluded from the replay. New timings require the originals. The [quality summary](quality.json), [timing data](timing.json) and [file hashes](checksums.json) preserve this result.

# Adyen C74 replay · December 28, 2026

**The updated checks flagged all 65 source reports and eight merge returns in the saved C74 material.** They covered all 124 source requests and 13 shared-page requests. Both captions that caused a source to reopen raised a warning during source review. The median added cost was **0.437 seconds per 100 guides**. A new live speedup remains unmeasured.

This [C74 control](../../adyen-campaign-74/results.md) includes 100 guides, 200 dated snapshots, 167 submissions with independent reviews, 22 shared proposals and three audits. The replay made no model calls, edited no wiki pages and left [290 shortlisted pages](../../adyen-campaign-74/queue-after/progress.json) pending. It excludes the separate C73 repairs. C75 remains paused.

## What changed

The [Adyen rules](../../../../../rules/psp/adyen-ingest.md) and [coordinator](../../../../../scripts/adyen_refresh.py) now use [evidence-based questions](../../../../../scripts/adyen_claims.py) in the existing review process.

1. Before drafting, compare the retained instruction with evidence on its date and with the new capture. Check who acts, the trigger, the object and any exceptions in each answer. A mistaken older summary needs a visible dated correction even when the raw guidance did not change.
2. Check caption attribution and action scope before accepting a source. Recheck the exact added row against its own contributor during shared review. Distinguish initiation from tracking, an account from its schedule, and a provider statement from a conflict found by the wiki.

The changes added 38 questions across 100 first orders, from 176 to 214. They reuse the normalized evidence already prepared for consistency checks. Reviewers still read both captures, assess every field and resolve warnings independently.

## Speed and coordinator overhead

| Interval | Live C74 | Same calls, estimated | Both caption rechecks avoided, estimated |
|---|---:|---:|---:|
| Dispatch through installed validation | 24m 37.75s | 24m 38.03s | 24m 13.44s |
| Preflight through installed validation | 25m 36.77s | 25m 37.21s | 25m 12.62s |
| Guides per minute | 4.060 | 4.059 | 4.128 |
| Time with no active call | 14.60s | 14.87s | 17.65s |
| Share of dispatch interval | 0.99% | 1.01% | 1.21% |
| Model calls | 359 | 359 | 355 |
| Peak concurrency | 10 | 10 | 10 |

The [schedule calculation](timing.py) uses the union of recorded call intervals. Time with no active call includes waiting and validation and excludes coordinator work during model calls. It can rise when parallel work is removed. Live C74 never fell back to eight.

The conservative scenario retains every call, reviewer, correction, wait and audit. It charges the extra post-dispatch checks serially. The second scenario assumes each caption is correct by its first independent approval. It removes only the two replacement drafts and their two reviews, retains both combined re-reviews and preserves all other calls. Neither scenario models changes to model latency or first-pass behavior.

The [transfer caption](../../adyen-campaign-74/superseded/adyen-1819/replacement.json) was checked while other jobs were running. Avoiding that recheck alone saves no elapsed time in this schedule. For [Android guide 1394](../../adyen-campaign-74/superseded/adyen-1394/replacement.json), the replacement took 62.2s. Advancing its final shared review by that interval leaves the Platforms review as the last call. With both caption fixes, the model removes 126.13 seconds of summed call time and saves **24.31 seconds of elapsed time (1.65%)** after local costs. It assumes no other returns disappear.

### Measured local work

[Eleven paired trials](trials-ns.json) alternated execution order on identical in-memory inputs. Each had to reproduce every saved control finding and the same updated scan. Archive reads, integrity validation, scoring and report writing were outside the timed portions.

| Median per 100 guides | Original | Updated | Median paired difference |
|---|---:|---:|---:|
| Route checks | 7.84 ms | 7.76 ms | −0.07 ms |
| Evidence and pre-draft questions | 964.77 ms | 1,126.50 ms | +158.93 ms |
| Source submissions | 313.15 ms | 590.53 ms | +275.97 ms |
| Shared proposals | 11.73 ms | 12.69 ms | +0.90 ms |
| Total | 1,298.53 ms | 1,736.47 ms | **+436.85 ms** |

The [paired differences](summary.json) ranged from 378.0 to 1,007.7 ms. The medians are computed separately. The total includes preflight. Only 276.9 ms of incremental review work was charged to the dispatch interval. The full unit suite overlapped part of the local measurements.

## Knowledge quality and regression coverage

| Check | Original C74 | Updated replay |
|---|---:|---:|
| Source reports retained through independent review | 65/65 | 65/65 |
| Reports with all requested changes flagged early | 0/65 | 65/65 |
| Individual source requests fully flagged | 0/124 | 124/124 |
| Combined returns with all requests flagged early | 0/8 | 8/8 |
| Individual combined requests fully flagged | 0/13 | 13/13 |
| Later caption reopenings flagged at source review | 0/2 | 2/2 |
| Prompts on final approved source submissions | 3 | 12 |
| Prompts on final approved shared proposals | 1 | 1 |
| Approved guide and shared outputs retained | 100 / 14 | 100 / 14 |
| Verified answer texts and exact quotations | 200 / 500 | 200 / 500 |
| Preselected sample passes retained | 3/3 | 3/3 |

The 65 reports involved 54 distinct owners. A report receives full credit only if every requested edit has the relevant question in every affected field. The original automated checks produced eight source warnings and one shared warning. For example, the GoPay warning covered the answer but missed the same error in the historical summary. The saved reviewers identified the full set.

The [scanner](replay.py) runs on both versions before loading [grading labels](score.py) and reviewer decisions. The [item ledger](detection.csv) links each request to the field or exact proposal line and its approved revision. We required 165 source-field matches and 14 shared matches, including two separate guides for the UK advance definition. A wrong field, absent hit or missing contributor loses credit. None of the targeted issues continued to fire on its final revision. The two superseded source approvals are counted separately from the 100 final approvals.

**These checks were developed with the known C74 examples.** This measures regression coverage on their wording. A prompt asks a reviewer to check a risk. It cannot establish that the model will fix it, that every factual assertion is true or that the next 100 guides will have the same coverage. No new answer generation or blind retrieval evaluation was performed. The live first-pass result remains 44/100.

## Additional findings on accepted guides

[Additional warnings](additional.json) include 27 unmatched prompts on non-final source attempts, nine new prompts on six final sources, three previously recorded final-source prompts and one previously recorded shared prompt. The following are review candidates. The archived approvals remain unchanged.

| Guide | Evidence and recommended review |
|---|---|
| **1809 · Getting paid** | Highest priority. The [support table](../../../../../raw/adyen/docs/payouts/payout-service/getting-paid/2026-12-27.md#L253) lists regular for Czech CZK. The [cutoff](../../../../../raw/adyen/docs/payouts/payout-service/getting-paid/2026-12-27.md#L121) and [test data](../../../../../raw/adyen/docs/payouts/payout-service/getting-paid/2026-12-27.md#L310) also show wire. The previous capture shows the same tension at lines 123 and 255. Add a dated caution without inferring availability. |
| **1184 · Google Pay Web Component** | Both [fixed answers](../../adyen-campaign-74/attempts/adyen-1184/1/answers.json) compress the two actors. The [guide](../../../../../raw/adyen/docs/payment-methods/google-pay/web-component/2026-12-27.md#L280) assigns confirmation to the shopper and cryptogram generation to Google Pay. |
| **1171 · Gift cards Web Drop-in** | The [comparison answer](../../adyen-campaign-74/attempts/adyen-1171/1/answers.json) says shopper cancellation. Specify the [gift-card payment](../../../../../raw/adyen/docs/payment-methods/gift-cards/web-drop-in/2026-12-27.md#L249) and distinguish unpaid-remainder expiry. The first answer already does this. |
| **1428 and 1429 · Canadian PAD** | The [Component](../../../../../raw/adyen/docs/payment-methods/pad/web-component/2026-12-27.md#L107) and [Drop-in](../../../../../raw/adyen/docs/payment-methods/pad/web-drop-in/2026-12-27.md#L109) describe continued display when `showPayButton` is false and the merchant submits from its own button. Qualify the Component answer and Drop-in chapter. The Component chapter only recommends checking the rendered form, so that warning is lower priority. |
| **1908 · On-demand payouts** | The [guide](../../../../../raw/adyen/docs/platforms/custom-payouts/on-demand-payouts/2026-12-27.md#L465) and [earlier capture](../../../../../raw/adyen/docs/platforms/custom-payouts/on-demand-payouts/2026-09-15.md#L473) give the full multiple-priority sequence. The chapter and comparison each describe part. Make the first listed attempt and retry with the next available priority explicit together. |

The three recurring source prompts concern [Irish disclosures](../../adyen-campaign-74/attempts/adyen-1889/2/reviewer/answer.json), [advance pricing](../../adyen-campaign-74/attempts/adyen-1893/3/reviewer/answer.json) and the [Commission example](../../adyen-campaign-74/attempts/adyen-1967/1/reviewer/answer.json). Their earlier reviews addressed those topics. The [card-disbursement review](../../adyen-campaign-74/merge-review/adyen-payouts/1/answer.json) retained the future-date requirement. These four existing prompts bring no additional correction requests.

## Integrity and reproduction

All [2,747 C74 archive files](control-hashes.json) and 200 original raw hashes matched. The replay reconstructed all 22 reviewed shared diffs, verified the original and replacement receipts, and checked all 116 final links, including the new entry and 16 secondary destinations. The 118 installed outputs matched at the initial freeze. Later verification preserved two unrelated Braintree entries prepended to the root log and verified the C74 version byte for byte from its original heading onward. The saved queue still matches.

[All 51 focused tests passed](tests.json). The full suite ran 1,052 tests with the same six GitHub registry failures, including identical assertion messages, as the 1,042-test baseline. No additional failures appeared.

Run `python3 -B tracking/ingest/adyen/replays/2026-12-28-c74-claims/replay.py` from the wiki root to verify without writing. Use `--measure` to refresh only the derived replay outputs. Use `--archive-only` for read-only verification after future changes to the live wiki or queue.

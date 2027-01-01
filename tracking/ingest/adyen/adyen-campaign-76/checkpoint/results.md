# Adyen C76 review checkpoint

**Historical checkpoint.** The extra reviews subsequently passed. See the [completed C76 installation and comparison](../results.md).

**State at the hold.** Guide 2115 is corrected in the live wiki. Independent review approved the distinction between an account-wide request and a request for one or more selected stores when the account has stores. The existing source chapter and its answers were already accurate. The [reviewed caption](../prior-corrections/installed.json) appears in the Salesforce Commerce Cloud concept and [both catalog copies](../prior-corrections/catalogs.json).

C76 covers positions 442–541 of the December 27 shortlist. It refreshed proposals for 29 guides and 71 API Explorer references, all with existing owners. The [selection](../manifest.json), previous chapters, 200 raw captures and original C75 control archive remain intact. No C76 source, shared topic or queue entry has been installed. The [queue](../queue-before/progress.json) remains at 441 of 631, with 190 entries remaining.

## Measured comparison with C75

The matching interval runs from the first dispatch through the first independent approval of every source. Later shared reviews can reopen those approvals. Guide repairs, preflight, final validation and any wait for authorization are outside this interval.

| Measurement at that milestone | C75 | C76 |
|---|---:|---:|
| Sources | 100 | 100 |
| Combined size of both captures per source, summed | 7,471,405 bytes | 6,487,498 bytes |
| Elapsed | 26m 22.4s | 26m 09.1s |
| Sources per minute | 3.79 | 3.82 |
| Average active calls | 9.56 | 9.71 |
| Peak concurrent calls | 10 | 10 |
| Draft to review handoff, median | 17.4 ms | 19.3 ms |
| Draft to review handoff, 95th percentile | 18.37s | 12.67s |
| Prepared shared review wait, median | 7.53s | 6.50s |
| Prepared shared review wait, 95th percentile | 49.06s | 21.73s |
| Shared reviews started, by topic | 23 of 24 | 19 of 22 |
| Shared topics approved | 19 of 24 | 15 of 22 |
| Original first reviews approved | 36 | 45 |
| Source reports requesting correction | 75 | 70 |
| Shared reviews requesting correction | 13 | 13 |

C76 reached the milestone 13.3 seconds earlier, a 0.84% elapsed reduction. The input was 13.2% smaller and the mix changed from 100 guides to mostly API references. Both pools stayed at 10 with fallback to eight available. These live batches cannot isolate the effect of either optimization. The slowest waits improved, but a smaller fraction of shared topics was ready or approved by this point. Neither run spent more than 2 ms without an active call through initial approvals. That measure excludes coordinator work overlapping a call.

## Quality and remaining work

By the hold, the pool had completed 386 calls across 174 drafts, 174 full source reviews, three audits and 35 shared reviews. No transport retry or fallback occurred. Total elapsed to the last completed call was **27m 34.0s**, including 8.57 seconds with no active call. The [C75 full result](../../adyen-campaign-75/results.md) took 30m 36.8s through installed validation. A full C76 speed comparison remains open.

The priority queue expedited 28 assignments across 10 destinations and took 5.44 ms for all 100 selections. Checks verified 185 proposed caption placements across attempts. Three independent audits passed on their first packets, including the longest dispute table. The review of 2115 ran separately. All 3,142 C75 archive hashes, 499 final-draft quotations and 200 answer bindings were checked. The two remaining source findings affect four answers. The other 196 have no open finding. This measures review coverage of fixed answers, without a new retrieval test.

The source reviewers returned 70 reports containing 143 requested changes. Shared reviewers returned 15 reports with 29 requested changes. Twenty topics passed. Four previously approved sources were corrected and independently approved again. The following two reached the [three-attempt limit](../../../../../rules/ingest-roles.md).

- [2821, merchant payment-method settings](../review-limits/adyen-2821.json). The [shared review](../merge-review/adyen-payment-method-variants/1/answer.json) identified an unsupported assignment to the merchant. Manual capture is required for `auth` unless automatic capture is configured for that transaction. The operation does not establish who performs it in every integration model. Both answers repeat the assignment.
- [2857, merchant terminal settings](../review-limits/adyen-2857.json). The [shared review](../merge-review/adyen-terminal-management/1/answer.json) raised the difference between reader-directed guidance and merchant attribution. Both captures warn the reader of full liability for losses from fraudulent or duplicate unreferenced refunds. Neither establishes the split between a platform and its merchant. Both answers assign liability to the merchant.

A fourth correction requires C76 authorization. Preserve all existing attempts, correct both affected answer pairs and source passages, repeat the independent full reviews, then resubmit only the two affected shared pages. Recheck all gates before installing or advancing the queue. Keep approval wait separate in the timing comparison.

For the next preflight, compare the grammatical subject across the chapter, each answer and the combined page when a reference says “you”. A merchant ID in the path identifies scope. It does not by itself identify responsibility. Keep the current job cap pending the complete result.

[Comparison data](comparison.json) · [Checked evidence](verification.json) · [Review findings](review-findings.json) · [Reproduce the checkpoint](verify_checkpoint.py)

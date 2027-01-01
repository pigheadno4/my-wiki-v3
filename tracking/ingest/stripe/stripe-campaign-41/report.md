# Stripe S41 local ingestion

21 December 2026 · [Local scope](dispatch-contract.md) · [Results](source-generation/promotion/results.json) · [Timing](metrics.json) · [Per-capture outcomes](jobs.json)

**All 100 captures at positions 3,401–3,500 are accounted for.** The local wiki gained 35 sources and updated 16 existing sources with 53 factual contributions. Two pairs of captures share source pages. The other 47 captures remain navigation only, with no factual attachments. Twenty sources changed solely for navigation. The Stripe catalog now lists 1,755 sources. The 23 affected concepts include two new ones, [gift cards](../../../../wiki/concepts/stripe-gift-cards.md) and [GoPay](../../../../wiki/concepts/stripe-gopay.md).

## Performance

Elapsed time from activation to local validation was **26m 07s**, including preparation, review, revision, validation and coordinator time. The ten-slot pool was shared by workers and reviewers. Classification finished before drafting began. One incomplete role call and one timeout during classification triggered an eight-slot fallback. Both succeeded on retry. Ten slots resumed at the drafting stage after the triage audits and routing decisions.

| Activity | Observed | Peak calls | Mean busy slots |
| --- | ---: | ---: | ---: |
| Initial classification and review | 10m 05s | 10 | 9.24 |
| Fixed classification audits and related-page checks | 1m 11s | 8 | 5.79 |
| Drafts, revisions and full reviews | 5m 58s | 10 | 9.02 |
| Independent source audits | 0m 25s | 3 | 2.74 |
| Merge review through final recheck | 4m 02s | 10 | 5.68 |

These phases exclude setup, approval intervals and the final installation. [Dispatch events](events.jsonl) record retries and reservations. During drafting, every job held its destination through review. Other destinations were free to proceed. Fifty of the 53 drafts passed the first review. Three passed on the second attempt, after clarifying Adaptive Pricing in the fee coverage preview, who incurs a settlement fee and which fields supply stablecoin deposit instructions.

### Estimated effect of concurrency

| Work included | Measured S41 | Replay with 8 slots | Replay with 10 slots |
| --- | ---: | ---: | ---: |
| Initial classification and review | 10m 05s | 12m 26s | 10m 01s |
| Drafting and review | 5m 58s | 7m 22s | 5m 58s |
| Both phases | 16m 03s | 19m 48s | 15m 59s |

The observed run took about **3m 45s less (19.0%)** for these two phases than the eight-slot replay. This is an estimate for parallel work only. The replay holds each observed job duration and its retry costs fixed, processes larger captures first for classification, and queues each source destination in manifest order. Changing concurrency can change service times and failure rates. No separate eight-slot S41 control ran. The [S40 pilot](../classification-pilot/runs/2026-12-20-s40/report.md) attempted 91 drafts, overlapped phases and excluded live promotion. Its elapsed time cannot isolate the effect of two more slots.

## Quality and coverage

- All 100 classifications have [two answered questions](actual-query-answers.json) and independently reviewed quotations. All 53 factual contributions have separate full reviews. All six preselected [triage](coordinator-audits.json) and [source](source-generation/coordinator-audits.json) checks passed. No expansion was required.
- [Merged page decisions](source-generation/promotion/independent-merge-audit.json) cover 48 review groups. Reviewers requested clearer variant status on three pages and payment-mode captions on the discounts page. The coordinator added the exact query labels and collection status to all 37 selectors across 20 pages and obtained follow-up reviews. Every affected concept and shared destination passed. The coordinator verified 4 further single-link edits mechanically.
- The [variant inventory](variant-gaps.json) records 100 links. The full embedded save-and-reuse guide was collected. The other 99 links point to 97 distinct missing URLs. An embedded save-during-payment URL is itself a selector. Neither of its destinations was collected. Previous implementation guidance remains dated.
- The [destination check](routing.approved.json) retained separate scope for the Checkout and Elements surcharge guides. Five related captures use the gift card, giropay or GoPay parent as their navigation route. All nine previous incoming links to the four already-linked captures survived.
- All 98 changed pages passed their applicable checks. The typed validator covered 96. The coordinator also verified the Stripe index and root log. The same 11 unrelated global findings remain. The 29 pilot tests and five routing tests passed. The full 845-test run retained the same six GitHub registry failures as before S41.

The campaign is paused before S42, with 4,012 of 4,777 captures processed and 765 remaining. This run performed no collection, commit or push. Run [verify.py](verify.py) from this checkpoint to recheck evidence and page ownership before advancing.

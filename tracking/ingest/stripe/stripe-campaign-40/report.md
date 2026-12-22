# Stripe S40 local promotion

20 December 2026 · [Stripe index](../../../../wiki/stripe-index.md#stripe-documentation-s40) · [100 decisions](jobs.json) · [Verification results](source-generation/promotion/results.json)

All 100 captures at queue positions 3,301–3,400 are settled locally. The [original pilot](../classification-pilot/runs/2026-12-20-s40/report.md) remains a historical record of the 95 decisions that cleared its gates. Its elapsed time excludes this transfer and the additional reviews. No new collection or publication occurred.

| Outcome | Count |
| --- | ---: |
| New source summaries | 74 |
| Existing summaries with a dated factual update | 17 |
| Navigation-only captures | 9 |
| Open captures | 0 |

The nine navigation links went to eight existing sources. Three of those sources also received factual updates. They keep navigation separate from factual attachments. The [Stripe catalog](../../../../wiki/companies/stripe.md) now has 1,720 sources. The [campaign](../remaining-ingestion/progress.json) is paused before S41 with 3,912 of 4,777 captures processed and 865 remaining.

## Correcting a rejected route

All six credential guides now use [Stripe API Keys](../../../../wiki/concepts/stripe-api-keys.md), and all six ecosystem guides use [Stripe Partner Ecosystem](../../../../wiki/concepts/stripe-partners.md). Stripe.js tokens retain their single-use token route. Other topic gaps led to dedicated pages for [metadata](../../../../wiki/concepts/stripe-metadata.md), [API pagination](../../../../wiki/concepts/stripe-pagination.md) and [payments analytics](../../../../wiki/concepts/stripe-payments-analytics.md).

The five pilot rejections concerned a fixed destination. The coordinator withdrew those orders and opened five new ones with the corrected concepts. Those five sources were drafted serially with fresh full reviews. Of the 86 drafts approved in the pilot, 61 retained their source approvals and 25 received fresh full reviews for changed destinations. One review caught a client SDK example change in the trial-update guide. All three fixed source audits passed, as did the three original triage audits.

The [ingest rule](../../../../rules/ingest.md#check-the-destination-before-drafting) returns a rejected destination to the coordinator before another attempt. It preserves evidence and findings, checks the new reservation and requires fresh approval. This transfer leaves the standing campaign's drafting limit in place.

## Checking older guides across URLs

The [screen](matches.json) compared factual attachments for all 82 proposed new summaries. It found 25 pairs across 16 proposals, including two same-day pairs beyond the earlier pilot screen. [Decisions and reasons](routing.approved.json) retain the exact URLs. Eight proposals became dated sections on existing pages.

| November guide | Existing summary |
| --- | --- |
| Authentication conversion queries | [3DS Sigma queries](../../../../wiki/sources/source-stripe-3ds-sigma-query.md) |
| Authorization Boost experiment | [Authorization Boost A/B test](../../../../wiki/sources/source-stripe-authorization-boost-ab-test.md) |
| Dynamic shipping | [Checkout dynamic shipping](../../../../wiki/sources/source-stripe-checkout-dynamic-shipping.md) |
| Migrating verified ACH accounts | [ACH migration](../../../../wiki/sources/source-stripe-ach-migrate-from-processor.md) |
| Dynamic line items | [Checkout line items](../../../../wiki/sources/source-stripe-checkout-dynamic-line-items.md) |
| Trial updates | [Checkout trials](../../../../wiki/sources/source-stripe-checkout-dynamic-trials.md) |
| Adjustable quantities | [Checkout quantities](../../../../wiki/sources/source-stripe-checkout-adjustable-quantities.md) |
| Payments page comparison | [Checkout interfaces](../../../../wiki/sources/source-stripe-build-payments-page.md) |

The other eight retain separate pages. Five are distinct web, Android, iOS or React Native payment implementations. The remaining three cover the unsupported PaymentMethod confirmation flow, automatic Checkout surcharges in private preview and the dedicated Elements name-collection integration. A matching heading or text overlap never establishes a redirect.

## Quality checks and limits

- The Sigma source and 3D Secure topic now explain why the printed 59% and 80% examples cannot isolate deduplication. The SQL uses different multipliers.
- [Independent review](source-generation/promotion/independent-merge-audit.json) covered the concept merges, shared sources, navigational separation and catalogs. Four follow-ups clarified invoice preview permissions, funding eligibility, quote-conversion timing and Connect ACH classification. All passed recheck.
- All 129 typed wiki pages passed validation. The two untyped pages received link and catalog checks. The same 11 pre-existing global issues remained. All 29 pilot tests and five new routing tests passed. The 845-test repository run retained the same six GitHub registry failures.
- The synchronous-payment selector points to four uncaptured platform variants. These remain collection gaps. No claims use those missing bodies.

Run `python3 tracking/ingest/stripe/stripe-campaign-40/verify.py` against this checkpoint to verify hashes, approvals, evidence ownership, reciprocal links, counts and the S41 pause. Later edits to pinned pages will deliberately trigger drift checks. The [Stripe routing rule](../../../../rules/psp/stripe.md#stripe-source-routing) describes the reusable preflight.

---
title: "Stripe — Revenue waterfall"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/reports/waterfall"
raw_files:
  - "stripe-revenue-recognition-reports-waterfall-2026-12-29.md"
  - "stripe-revenue-recognition-reports-waterfall-2026-11-07.md"
tags: [stripe, revenue-recognition-reports]
---

## December 29, 2026 · Revenue waterfall

Stripe’s Revenue waterfall guide shows how to reconcile monthly bookings with recognized and remaining revenue through a selected cutoff month. The revised voided-invoice example shows equal and opposite recognized totals on separate booking rows.

- Refunds, disputes, uncollectible invoices and voids can produce negative recognized revenue. In the September 2025 void example, the July and September rows net to zero recognized revenue, with nothing remaining on either row. (L38–55)
- Invoice items count in the month they first appear. The usage example allocates bookings and recognition to June and July despite a single July invoice. (L91–137)
- The Stripe Sigma example uses `revenue_recognition_debits_and_credits` for bookings from November 2022 through November 2023 and recognition through November 2024. Chart of accounts preview users must align `unbilled_ar_accounts` with their general ledger to distinguish unbilled amounts from deferred amounts after the cutoff. (L139–165, L233–241)

On November 7, 2026, the void example showed zero recognized as of September on both the July and September rows, despite monthly entries totaling USD 31 and −USD 31 respectively (L44–55). On December 29, 2026, those row totals read USD 31 and −USD 31, resolving the discrepancy while leaving the combined total and remaining balances at zero (L44–55). The USD 62 invoice line’s service start also moved from June 21 to June 20, 2025, with the June and July recognition amounts unchanged at USD 22 and USD 40 (both captures L107–120). The chart of accounts label changed from beta to preview, with the same mapping instruction and SQL (both captures L139–244). These revisions document examples and terminology without establishing a change in report behavior.

Evidence — [[raw/stripe-revenue-recognition-reports-waterfall-2026-12-29|Revenue waterfall, December 29]] · Negative recognized revenue L38–55, Invoice item L95–120, Replication in Stripe Sigma L139–165 and L233–241

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Revenue Recognition guide explained how to read monthly bookings, subsequent revenue recognition and remaining balances through a selected cutoff month. It illustrated booking timing and adjustments and supplied an example Sigma query for replicating the waterfall.

## Key takeaways and detail locators

- Each row grouped revenue and deferred revenue by booking month. In the April 2025 example, USD 2,000,000 was booked, USD 400,000 was recognized in May and USD 700,000 in June, leaving USD 900,000 unrecognized at June end. (L9–22)
- A USD 31 invoice line finalized July 14, 2025 for service from July 21 through August 20 illustrated USD 11 recognized in July and USD 20 in August. Separate examples excluded USD 4 of inclusive tax from a USD 35 total and retained USD 31 of revenue when a USD 10 customer balance payment reduced the amount due to USD 21. (L24–36, L57–89)
- Refunds, disputes, uncollectible invoices and voids could produce negative recognized revenue. Voiding the USD 31 invoice on September 12, 2025 yielded July bookings of USD 31 and September bookings and recognition of −USD 31. The table showed zero recognized and remaining as of September on both rows without explaining how those row totals reconciled with the monthly entries. (L38–55)
- Invoice items were booked when they first appeared. A USD 31 item created May 14, 2025 retained its May booking when included on a June 19 invoice with a new USD 62 line. In the usage example, three June units and two July units at USD 10 each produced USD 30 and USD 20 of bookings and recognition in their respective months, although all five units were invoiced on July 15, 2025. (L91–137)
- The adjustable Sigma example used `revenue_recognition_debits_and_credits` for bookings from November 2022 through November 2023 and monthly recognition through November 2024. It grouped by currency and booking month, retained unscaled amounts for the currencies listed at L163 and multiplied other amounts by 0.01. It assigned opposite signs to debits and credits, adjusted for account type and subtracted contra-revenue from revenue. The capture supplied SQL without execution results. (L139–143, L154–232, L236–244)
- The query flagged an entry as unbilled if either side matched `unbilled_ar_accounts`, initially mapped to `UnbilledAccountsReceivable`. Chart of accounts beta users were instructed to align that mapping with their general ledger. For accounting periods beginning December 1, 2024 or later, the example classified unbilled changes as `future_billings` and other changes as `deferred`. (L145–152, L164–165, L233–234)

## Related

- [[stripe]]
- [[stripe-revenue-recognition-reports]]

## Raw Sources

- [[raw/stripe-revenue-recognition-reports-waterfall-2026-12-29|December 29, 2026 · Revenue waterfall]]

- [[raw/stripe-revenue-recognition-reports-waterfall-2026-11-07|revenue-recognition/reports/waterfall · 2026-11-07]]

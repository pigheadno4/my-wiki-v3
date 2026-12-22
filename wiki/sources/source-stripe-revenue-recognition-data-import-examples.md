---
title: "Stripe — Revenue Recognition data import examples"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/data-import/examples"
raw_files:
  - "stripe-revenue-recognition-data-import-examples-2026-11-07.md"
tags: [stripe, revenue-recognition-data-import]
---

## Overview

The November 7, 2026 guide illustrated how to use Revenue Recognition CSV imports to adjust Stripe service periods, split payments, import external transactions, correct previous imports, exclude transactions from revenue and record journal adjustments.

## Key takeaways and detail locators

- For an existing Stripe payment, the service-period example supplied the payment ID and recognition dates. For invoice line items, it used the invoice ID as `transaction_id` and the line item ID as `split_transaction_id`. Both examples allowed blank booked dates, amounts and currencies because Stripe already had those values. The invoice booked date came from finalization (L9–37).
- Splitting a Stripe payment required a unique `split_transaction_id` for each component. Stripe checked that component amounts totaled the original payment and that any supplied currencies stayed the same. The booked date and currency could be blank or contain the correct values. Descriptions were optional (L39–57).
- External transactions required every CSV field except the split transaction ID and description. The currency had to be supported on the Stripe account. The example booked a prepaid 100 USD subscription on December 15, 2024 and recognized it from January 1 through December 31, 2025 (L59–71).
- Corrections could be made by deleting the transaction in the Dashboard and reimporting it, or by uploading a replacement row matching `source`, `transaction_id` and `split_transaction_id`. A match replaced the entire previous row. In the `py_1234` example, changing the booked date to March 1, 2026 and leaving both recognition dates blank restored the existing payment’s recognition dates and discarded the previous imported dates (L73–89).
- The Exclusion Import template used a single `transaction_id` column. To exclude only the mistakenly added line item on invoice `in_5678`, the example listed `il_1234` (L91–111).
- The separate Journal Entry Import template illustrated an adjustment for invoice `in_1234` in the accounting period dated July 1, 2026. The entry debited `OtherLoss` and credited `AccountsReceivable` with a positive settlement amount of 0.03 USD (L113–121).

## Related

- [[stripe]]
- [[stripe-revenue-recognition-data-import]]

## Raw Sources

- [[raw/stripe-revenue-recognition-data-import-examples-2026-11-07|revenue-recognition/data-import/examples · 2026-11-07]]

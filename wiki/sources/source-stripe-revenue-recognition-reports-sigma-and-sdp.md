---
title: "Stripe — Revenue Recognition reports in Sigma and SDP"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/reports/sigma-and-sdp"
raw_files:
  - "stripe-revenue-recognition-reports-sigma-and-sdp-2026-11-07.md"
tags: [stripe, revenue-recognition-reports]
---

## Overview

The November 7, 2026 guide described prebuilt Revenue Recognition templates for Sigma and Sigma for Organizations, accounting-period filters and custom SQL in Sigma. Although the title mentioned SDP, the guide provided no separate SDP implementation instructions.

## Key takeaways and detail locators

- The guide directed users to search Sigma in the Dashboard by template name. It listed Period summary, Income statement, Trial balance, Balance sheet, Revenue waterfall, Debits and credits, and AR aging report. Each had variants grouped by customer, product, price, invoice or line item. (L9–23)
- Templates defaulted to the last completed month. Users could change `accounting_period_date` in the `WHERE` clause. The January 2025 and Q1 2025 examples included January 1 and excluded February 1 and April 1 respectively. (L25–47)
- The guide named `revenue_recognition_debits_and_credits` and `revenue_recognition_month_summary` as tables for custom reports. (L49–51)
- The unpaid-invoice example filtered invoices to `status = 'open'` and left joined entries that debited `DeferredRevenue` and credited `Revenue`. It summed `presentment_amount` by `revrec.invoice_id`. The example contained no date filter. (L53–81)
- Users of the chart of accounts beta needed to adjust the example’s `debit` and `credit` mappings to match their general ledger accounts. (L57–66)

## Related

- [[stripe]]
- [[stripe-revenue-recognition-reports]]

## Raw Sources

- [[raw/stripe-revenue-recognition-reports-sigma-and-sdp-2026-11-07|revenue-recognition/reports/sigma-and-sdp · 2026-11-07]]

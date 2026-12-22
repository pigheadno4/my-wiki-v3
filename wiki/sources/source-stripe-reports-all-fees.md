---
title: "Stripe — Fees report"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/reports/all-fees"
raw_files:
  - "stripe-reports-all-fees-2026-11-07.md"
tags: [stripe, financial-reporting]
---

## Overview

The November 7, 2026 guide described how to review fees deducted by Stripe, card networks and other partners from Stripe balances and financial accounts. It covered product totals, transaction-level attribution, balance reconciliation, organization exports and four versioned Reporting API schemas. The guide stated that fee data became available within 96 hours after a fee affected the balance.

## Key takeaways and detail locators

- The report covered most fees paid from a Stripe balance. It excluded Terminal device purchases, Stripe Capital fees, Atlas fees and fees Stripe invoiced after service use (L9–11).
- To identify fees for a charge, refund, payout, transfer or invoice, the guide used **Incurred at date** with a range covering the transaction date. This captured standalone fees applied later. In the itemized CSV, filter `incurred_by` by transaction ID and sum the pretax `amount` and `tax` across matching rows, checking the fee currency. With **Balance transaction date**, extend the range through the date the fee affected the balance (L19–34).
- For comparison with Balance summary or Balance activity, the guide used **Balance transaction date** and matching date ranges. Totals could still differ because Balance summary might omit the revenue-share deduction (L42–44).
- The Fees report CSV was neither a PDF invoice nor a receipt. The guide directed accounts receiving Stripe tax invoices to the Documents page (L38–40).
- The organization view aggregated all accounts by default, with account, time and currency filters. Downloads offered merged totals, a concatenated CSV with account-level data or a ZIP of individual account CSVs. All four schemas restricted `account_id` to concatenated and individual organization reports (L46–62, L91, L121, L135, L165).
- The balance transaction date schemas were `all_fees.balance_transaction_created.summary.2` and `all_fees.balance_transaction_created.itemized.2` (L79–121). The incurred date schemas were `all_fees.incurred_at.summary.2` and `all_fees.incurred_at.itemized.2` (L123–165). The tables documented available and default columns for customizable exports (L75–77).
- Both itemized schemas deprecated `balance_transaction_description` in favor of `fee_description`. They also deprecated `fee_category`, which was no longer maintained and could be incomplete, in favor of `product` and `suite` (L103, L113, L147, L157).

> [!warning] Contradiction
> The coverage statement excluded fees invoiced after service use, yet the itemized schemas listed `invoice` as a possible `settled_via` value and defined `settled_at` for invoices as the date sent. The guide did not explain which invoice settlements fell within report coverage. An invoice could also be the object that incurred a fee (L11, L110–115, L154–159).

## Related

- [[stripe]]
- [[stripe-financial-reporting]]

## Raw Sources

- [[raw/stripe-reports-all-fees-2026-11-07|reports/all-fees · 2026-11-07]]

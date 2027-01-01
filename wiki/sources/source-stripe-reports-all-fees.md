---
title: "Stripe — Fees report"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/reports/all-fees"
raw_files:
  - "stripe-reports-all-fees-2026-12-29.md"
  - "stripe-reports-all-fees-2026-11-07.md"
tags: [stripe, financial-reporting]
---

## December 29, 2026 · Fees report

The December 29, 2026 Stripe guide directs readers to the **Invoice** view to reconcile a Stripe-issued tax invoice. A calendar-month report can give a different total because the invoice groups fees by accounting period and balance-based reports use the date fees affected the balance.

- In **Reports** > **All fees**, choose **Date** > **Invoice** and select the tax invoice. Use **Download** > **Itemized** for transaction details. The CSV is neither a PDF invoice nor a receipt. If Stripe issues tax invoices for the account, download them from **Invoice history** (L38–40, L46–52).
- For transaction attribution, use **Incurred at date** covering the transaction date to include later standalone fees. Filter the itemized CSV by `incurred_by`, check `currency` and sum pretax `amount` plus `tax` across matching rows. For Balance summary or Balance activity comparisons, use **Balance transaction date** and matching ranges. Balance summary might omit the revenue-share deduction (L19–34, L42–44).
- Stripe documented fee data within 96 hours after a fee affected the balance. Coverage excluded Terminal device purchases, Stripe Capital fees, Atlas fees and fees Stripe invoiced after service use (L9–11).

> [!warning] Contradiction
> The guide excludes fees invoiced after service use but says the **Invoice** view displays all fees associated with the selected Stripe tax invoice. Both itemized schemas also list `invoice` under `settled_via` and define invoice `settled_at` as the date sent. The guide does not explain how the exclusion applies to those settlements. An invoice can separately be the object that incurred a fee (L11, L48, L121–126, L165–170).

On November 7, 2026, Stripe directed tax invoice downloads to the Documents page, described balance reconciliation and listed **Reports** > **All Fees** for organization access (L38–48). On December 29, 2026, it named **Invoice history**, added invoice-specific reconciliation and documented a second organization route through **Organization settings** > **Plans and fees** > **Fees** (L38–59). Transaction attribution, balance reconciliation, organization export formats and the four version 2 report schemas stayed the same (November 7 L19–34, L42–44, L56–62, L79–165 and December 29 L19–34, L42–44, L67–73, L90–176).

Evidence — [[raw/stripe-reports-all-fees-2026-12-29|Fees report, December 29]] · December 29, 2026, “Reconcile a Stripe tax invoice” (L46–52), “Fees report for organizations” (L54–73) and “Available columns” (L86–176).

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-reports-all-fees-2026-12-29|December 29, 2026 · Fees report]]

- [[raw/stripe-reports-all-fees-2026-11-07|reports/all-fees · 2026-11-07]]

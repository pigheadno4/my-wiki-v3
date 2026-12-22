---
title: "Stripe — Financial account report"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/reports/report-types/financial-accounts"
raw_files:
  - "stripe-reports-report-types-financial-accounts-2026-11-07.md"
tags: [stripe, financial-reporting]
---

## Overview

The November 7, 2026 guide described how to reconcile starting and ending Financial account balances against categorized transaction activity. It listed run parameters for nine report types and documented CSV columns for three versions.

## Key takeaways and detail locators

- The Balance summary showed opening and closing balances for the selected period. Balance change from activity covered all transactions affecting the balance. Users could download CSVs in the Dashboard and customize columns through the Dashboard or Reporting API (lines 9–13, 27–29).
- All nine report types required `interval_start` and `interval_end` and listed `timezone`, `decimal_separator` and `columns` as optional. Only the three connected-account reports listed `connected_account` and `connected_accounts` as optional filters. The exact report IDs and parameters appear in lines 15–25.
- The table listed optional `currency` for `financial_account_balance_change_from_activity.itemized.1`, `financial_account_balance_change_from_activity.itemized.2` and `financial_account_balance.summary.1`. It omitted that parameter for itemized version 3, activity summary version 1, balance summary version 2 and the connected-account reports (lines 17–25).
- Itemized version 1 included `cash_balance_impact` by default and offered `to_destination_id`. Version 2 included `available_balance_impact` by default and offered `to_payout_method_id`. `financial_account_id` was selectable in version 1 and included by default in version 2. Both schemas expressed amounts and balance impacts in minor units and distinguished `pending`, `posted` and `void` transactions (lines 31–57, 59–85).
- `financial_account_balance.summary.1` included the amount in minor units, `starting_balance` or `ending_balance` category, currency, dated description and financial account ID by default (lines 87–97). The captured column tables covered only this summary and itemized versions 1 and 2 (lines 27–97).

## Related

- [[stripe]]
- [[stripe-financial-reporting]]

## Raw Sources

- [[raw/stripe-reports-report-types-financial-accounts-2026-11-07|reports/report-types/financial-accounts · 2026-11-07]]

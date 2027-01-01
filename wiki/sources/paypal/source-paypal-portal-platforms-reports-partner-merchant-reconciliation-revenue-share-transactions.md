---
title: "PayPal developer portal · Partner reports · Revenue Share Transactions report"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/reports/partner-merchant-reconciliation/revenue-share-transactions"
raw_files:
  - "paypal-new/platforms/reports/partner-merchant-reconciliation/revenue-share-transactions-2026-12-26.md"
  - "paypal-new/platforms/reports/partner-merchant-reconciliation/revenue-share-transactions-2026-07-15.md"
tags: [paypal, partner-reports]
---

## Overview

Partners with PayPal revenue share payouts enabled need SFTP access. PayPal automatically delivers UTF-8 CSV reports after each payout cycle for Net TPV, Net Revenue or Buy-Sell. Reports exceeding one million records span multiple files. Read columns by header name because PayPal may add columns (lines 21–27, 35–42).

Match the summary `Transfer ID` to the payout in the partner’s bank or PayPal account. For each transfer, the summary `Payout Amount` must equal the sum of contributing transactions’ `Revshare Payout` in payout currency. The summary marks both the ID and amount optional (lines 110–115, 181–183).

Line 156 lists `Revshare Payout` as `Numeric(23,2)` but describes rounding to six decimal places.

## Changes since July 15, 2026

The December detail table adds optional `Description` and `Count` columns and changes `Payment Method Type` to `Payment Method Subtype` (July lines 130–137 and 154–156, December lines 134–142 and 159–162). The payout reconciliation rule and conflicting precision specifications remain unchanged (July lines 151 and 176, December lines 156 and 182).

## Related

- Company [[paypal]]
- Topic [[paypal-partner-reports]]

## Raw Sources

- [[raw/paypal-new/platforms/reports/partner-merchant-reconciliation/revenue-share-transactions-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/reports/partner-merchant-reconciliation/revenue-share-transactions-2026-07-15|July 15, 2026 comparison snapshot]]

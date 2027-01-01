---
title: "PayPal developer portal · Balance Reconciliation report"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/reports/balance"
raw_files:
  - "paypal-new/reports/balance-2026-12-26.md"
  - "paypal-new/reports/balance-2026-07-15.md"
tags: [paypal, reconciliation]
---

## Overview

Merchants use the Balance Reconciliation report to match payment activity against internal records and end-of-day PayPal balances. The guide describes website and SFTP access (lines 13–20).

- PayPal generates UTF-8 CSV files daily before noon in the reporting window’s leading time zone. Reports exceeding one million records span multiple files. Read columns by header name for backward compatibility (lines 34–43).
- Sum `Total Net Fees` for fees deducted up front. For periodically billed gross-settled fees, filter by `Merchant Account ID` and sum `Invoiced Fees` (lines 182–203).
- Event fees appear only in the invoicing currency. If currency differences cause a discrepancy, use the exchange rate to convert gross-settled amounts to the invoice currency (lines 205–207).

## Changes since July 15, 2026

Both guides total net-billed fees using `Total Net Fees` and gross-settled fees by merchant account. July names the latter column `Invoiced Fee` at position 59 (July lines 142, 169–190), while December documents `Invoiced Fees` at position 62 (December lines 149, 182–203).

## Related

- Company [[paypal]]
- Topic [[paypal-reconciliation]]

## Raw Sources

- [[raw/paypal-new/reports/balance-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/reports/balance-2026-07-15|July 15, 2026 comparison snapshot]]

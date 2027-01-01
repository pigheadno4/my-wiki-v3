---
title: "PayPal developer portal · Transaction detail report"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/reports/transaction-detail"
raw_files:
  - "paypal-new/reports/transaction-detail-2026-12-26.md"
  - "paypal-new/reports/transaction-detail-2026-07-15.md"
tags: [paypal, reconciliation]
---

## Overview

PayPal’s daily Transaction Detail report covers all account transactions for merchants and payment processing partners, including those that leave balances unchanged. It summarizes debits and credits by currency and details payments for any single day in the preceding 45 days. The guide requires users to be approved merchants. SFTP retrieval also requires an SFTP account. Reports are due by noon in the reporting window’s leading time zone and remain in Secure Dropbox for 45 days after delivery (lines 15–32).

- Files split above one million records. Each section represents one account. Version 001 omits `FH`, `SC`, `RC` and `RF` despite the general layout (lines 94–140).
- Line 265 distinguishes processing `R` pending final settlement confirmation from pending `P` and completed `S`. It lists `F` for partial refunds but also says refunded transactions receive `V`.
- `gift_card_id` is deprecated (line 319). Inline T-code links point to `/api/codes/currency`, while Related content points to `/reports/reference/tcodes/` (lines 256, 260, 263 and 391).

## Changes since July 15, 2026

July line 261 lists five transaction statuses and specifies `V` for a completely refunded transaction. December line 265 adds `R` for processing while awaiting final settlement confirmation from the bank or payment network and drops the complete-refund qualifier for `V` while retaining `F` for partial refunds.

## Related

- Company [[paypal]]
- Topic [[paypal-reconciliation]]

## Raw Sources

- [[raw/paypal-new/reports/transaction-detail-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/reports/transaction-detail-2026-07-15|July 15, 2026 comparison snapshot]]

---
title: "PayPal developer portal · Merchant reports · Disbursement Reconciliation report"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/reports/disbursement-reconciliation"
raw_files:
  - "paypal-new/reports/disbursement-reconciliation-2026-12-26.md"
  - "paypal-new/reports/disbursement-reconciliation-2026-07-15.md"
tags: [paypal, reconciliation]
---

## Overview

The Disbursement Reconciliation Report matches bank payouts to payments, refunds and fees. Merchants need an active PayPal Business account, a valid settlement bank account, automatic settlements for each currency and activity from July 2025 onward. Manual withdrawal and auto sweep users should use the Balance report. Coverage starts with successful payouts initiated in October 2025, with associated pay-ins from July 2025 onward. Earlier pay-ins or no successful payouts may leave reports empty (lines 39–47, 85–87).

Subscribe through Reports or the account team for daily SFTP delivery, or generate reports on demand in Reports. Scheduled payouts occur on T+1 and reports arrive on T+2. The noon deadline uses conflicting leading and account time zones (lines 21, 55–62). Parse UTF-8 CSV by column name. Files split above one million records (lines 70–77).

Partners reconcile each merchant separately. Group by settlement currency and Transfer ID, which the overview describes for every transaction but the schema marks optional. Check that settlement amounts plus applicable net or gross fees total zero, including pending amounts for threshold holds. ACH reversals appear in the next report, with funds credited for the next settlement cycle. Trace the original payout through Related Record ID or Reference ID if it contains the original Transfer ID, then compare with the next successful payout (lines 13, 109–110, 178, 246–252).

## Changes since July 15, 2026

July line 179 checked settlement amounts alone against zero. December line 247 includes net or gross fees, and December lines 175–176 and 249 make the original Transfer ID in Reference ID conditional where July lines 115–116 and 182 described it as present for failed disbursements.

## Related

- Company [[paypal]]
- Topic [[paypal-reconciliation]]

## Raw Sources

- [[raw/paypal-new/reports/disbursement-reconciliation-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/reports/disbursement-reconciliation-2026-07-15|July 15, 2026 comparison snapshot]]

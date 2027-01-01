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

The Disbursement Reconciliation Report matches bank payouts to payments, refunds and fees. Merchants need an active PayPal Business account, a valid settlement bank account, automatic settlements for each settlement currency and account activity from July 2025 onward. Use the Balance report for manual withdrawals, auto sweep or daily reconciliation before payouts (lines 13–15, 39–47, 95–97).

Coverage starts with successful payouts initiated on or after October 2025 and associated pay-ins from July 2025 onward. Earlier pay-ins or no successful payouts may leave reports empty. With a zero or negative balance, transactions appear only once sufficient funds are available and a payout is successfully initiated. Enabling automatic settlements after setup may leave the first day's report unavailable (lines 85–99).

Subscribe through the Reports dashboard or PayPal account team for daily SFTP delivery, or generate reports on demand in the dashboard. For transactions on day T, the scheduled delivery table lists payout on T+1 and report availability on T+2. The introduction specifies delivery before noon in the leading time zone, while the table specifies the account time zone (lines 21, 55–62). Parse UTF-8 CSV by column name because PayPal may add columns. Reports exceeding one million records span multiple files (lines 23–25, 70–77).

Partners reconcile each Merchant Account ID separately. Filter by settlement currency and locate `Withdraw money` records marked `Disbursed` or `Created`. This December reconciliation procedure accepts both subtypes (lines 246–247). The linked [[source-paypal-portal-reports-reference-terminology|merchant terminology reference]] lists `Disbursed` but omits `Created` from its `Withdraw money` subtypes (lines 139–149). Match bank deposits and group transactions by Transfer ID. The overview says each transaction links to one, but the schema marks it optional. Check that settlement amounts plus applicable net or gross fees total zero. Include Pending Settlement Amount for threshold holds (lines 13, 178, 246–252). The December [[source-paypal-portal-platforms-reports-partner-merchant-reconciliation-disbursement-reconciliation-report|embedded partner report]] checks settlement amounts alone (lines 222–225 and 263–265). The guides differ on including fees.

For gross-settled fees, sum `Total Gross Fees` for each merchant account and compare with `Invoiced Fee` in the instructions (line 252). The schema names that column `Invoiced Fees` (line 215).

ACH reversals appear in the next report. PayPal credits returned funds to the available balance for the next settlement cycle. For `Failed disbursement` records marked `Bank reversal`, use Related Record ID to find the original payout's Transfer ID, or use Reference ID if it contains that Transfer ID. Compare the original and next successful payout's Transfer IDs to identify resettled transactions (lines 109–110, 248–249).

## Changes since July 15, 2026

July line 179 checked settlement amounts alone against zero. December line 247 includes net or gross fees in that check, and December lines 175–176 and 249 make use of Reference ID for reversals conditional on its containing the original Transfer ID, which July lines 115–116 and 182 described as present for failed disbursements.

## Related

- Company [[paypal]]
- Topic [[paypal-reconciliation]]

## Raw Sources

- [[raw/paypal-new/reports/disbursement-reconciliation-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/reports/disbursement-reconciliation-2026-07-15|July 15, 2026 comparison snapshot]]

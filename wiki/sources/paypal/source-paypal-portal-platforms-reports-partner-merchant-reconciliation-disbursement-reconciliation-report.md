---
title: "PayPal developer portal · Partner reports · Disbursement Reconciliation report"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/reports/partner-merchant-reconciliation/disbursement-reconciliation-report"
raw_files:
  - "paypal-new/platforms/reports/partner-merchant-reconciliation/disbursement-reconciliation-report-2026-12-26.md"
  - "paypal-new/platforms/reports/partner-merchant-reconciliation/disbursement-reconciliation-report-2026-07-15.md"
tags: [paypal, partner-reports]
---

## Overview

The Disbursement Reconciliation report lets embedded platforms match merchant bank payouts to underlying transactions. It requires automated settlements enabled on the applicable merchant or settlement accounts, a valid bank account configured for settlements and account activity after July 2025. Use the Balance report for manual withdrawals, auto sweep or daily reconciliation without payout delays (lines 13–37).

- Coverage requires successful payouts initiated on or after March 2026 and all associated pay-ins after March. No successful payouts or any pre-March pay-in yields a blank report. The wording leaves March pay-ins unresolved (line 36).
- Transactions await a positive balance and payout initiation. Enabling settlements for a currency after setup day prevents automatic first-day reporting (lines 37–38).
- Ask PayPal’s account team to enable scheduled reports. Then configure your SFTP credentials in the merchant portal. Merchant settlement uses the Partner Organization account. Partner settlement uses the Partner Settlement account. Daily delivery is before noon account time on T+2 following payout initiation on T+1 (lines 41–60).
- Reconcile each `Merchant Account ID` separately. Group all transactions for each payout by `Transfer ID` and settlement currency, including the payout record. This embedded-platform guide checks that `Settlement Amount` values alone total zero (lines 222–225 and 263–265). The December [[source-paypal-portal-reports-disbursement-reconciliation|merchant guide]] includes `Total Net Fees` or `Total Gross Fees` in the zero-balance check and applies the steps to partner accounts too (lines 247 and 250). The guides do not explain the difference. Include the payout’s `Pending Settlement Amount` when a minimum threshold is held (lines 214–231). ACH returns appear in the next report. PayPal credits the available balance and retries settlement on the next payout, described for ACH as the following day (lines 39 and 233–261).

## Changes since July 15, 2026

July lines 225–233 and 266–269 list `Transfer ID` at position 23 and end with cryptocurrency amounts. December lines 144–153 and 186–197 add `Gratuity`, move `Transfer ID` to position 25, rename the payment method columns and extend the table through `Hosted ID` at position 74, reinforcing both versions’ advice to reference columns by name (July line 26, December line 30).

## Related

- Company [[paypal]]
- Topic [[paypal-partner-reports]]

## Raw Sources

- [[raw/paypal-new/platforms/reports/partner-merchant-reconciliation/disbursement-reconciliation-report-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/reports/partner-merchant-reconciliation/disbursement-reconciliation-report-2026-07-15|July 15, 2026 comparison snapshot]]

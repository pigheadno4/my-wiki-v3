---
title: "PayPal developer portal · Payouts frequently asked questions"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/payouts/faqs"
raw_files:
  - "paypal-new/payouts/faqs-2026-12-26.md"
  - "paypal-new/payouts/faqs-2026-07-15.md"
tags: [paypal, payouts]
---

## Overview

The PayPal Payouts FAQ helps senders track payments, cancel unclaimed items and investigate missing payments. The FAQ describes a capped percentage fee per payment. The April 2026 [[source-paypal-payouts-overview|product overview]] also describes flat-rate pricing for Payouts API senders. Recipients pay no fee. The payout total is unlimited. The default individual limit is USD 20,000 or its local equivalent. For higher amounts, contact your account representative or Customer Service (lines 28–32).

Coverage exceeds 156 countries and 23 currencies, with no tier specified. Use separate files per currency. The FAQ lists Argentine pesos, Brazilian real and Malaysian ringgit as excluded from conversion (lines 36–44). Earlier [[source-paypal-payouts-overview|country-specific guidance]] for BRL describes conversion to the recipient’s primary currency for recipients outside Brazil. The captures do not resolve that difference.

Email confirms request completion. Check individual payments in the History log (lines 48–51). Only unclaimed payments can be canceled. They expire after 30 days, and PayPal returns the funds to the sender’s PayPal account (lines 57–67).

## Changes since July 15, 2026

July lines 41–44 pointed both transaction logs and Reporting to the view-transactions page. December lines 50–53 direct Transaction activities to track-payout-item-status and the History log to use-payouts/view-transactions, omitting the separate Reporting link. The unclaimed-only cancellation rule, 30-day expiry and return of funds remain unchanged (July line 50, December line 57).

## Related

- Company [[paypal]]
- Topic [[paypal-payouts]]

## Raw Sources

- [[raw/paypal-new/payouts/faqs-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/payouts/faqs-2026-07-15|July 15, 2026 comparison snapshot]]

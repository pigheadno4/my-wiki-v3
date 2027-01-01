---
title: "PayPal developer portal · PayPal Complete Payments platform overview"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/overview"
raw_files:
  - "paypal-new/platforms/overview-2026-12-26.md"
tags: [paypal, platforms]
---

## Overview

The December 26, 2026 overview compares PayPal Checkout and Expanded Checkout for marketplaces and platforms that onboard sellers and process multiparty payments. Test in the sandbox with a standard developer account. Apply for live credentials and go live after PayPal approves the platform or marketplace (lines 16–26). The platform information form helps PayPal recommend a solution. Sellers and small business owners should skip it (lines 34 and 107–113).

Both packages support client-side and server-side integrations, card payments, one-time sales, authorization and capture, voids and refunds. Venmo is US only. Expanded Checkout adds branded card fields and customizable fraud protection (lines 47–89).

Platforms can charge commissions on transactions they facilitate for sellers. First-party integrations cannot charge platform fees. Fees must match the transaction currency. The payee must link a bank account. PayPal consolidates each day’s completed fee-bearing transactions into one payment and settles it the next day. If the platform receives fees, its live API caller account cannot hold a PayPal balance. PayPal advises using a separate account to sell or collect buyer payments directly (lines 93–100). PayPal must enable partner fee refunds for the partner account (line 105).

## Integration detail

When setting a fee through `/v2/checkout/orders`, omitting `PURCHASE_UNITS.PAYMENT_INSTRUCTION.PLATFORM_FEES.PAYEE` directs the fee to the live API caller account (December line 104).

## Related

- Company [[paypal]]
- Topic [[paypal-platforms]]

## Raw Sources

- [[raw/paypal-new/platforms/overview-2026-12-26|December 26, 2026 website snapshot]]

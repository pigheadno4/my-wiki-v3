---
title: "PayPal developer portal · Integrate PaysafeCard using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/paysafecard/orders-api"
raw_files:
  - "paypal-new/paysafecard/orders-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The PaysafeCard Orders v2 guide covers server-controlled checkout. Browser JavaScript SDK integration is separate and refunds are outside scope. Request seller enablement, check payer country and currency eligibility, and subscribe to webhooks. Partners must onboard sellers before they accept payments. Progressive onboarding is unsupported (lines 15–28).

Create a `CAPTURE` order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` and the payer’s full name and country (lines 32–36, 78–82). Despite line 123’s blanket `PAYER_ACTION_REQUIRED` statement, line 86 distinguishes new orders awaiting approval from same-request-ID retries returning current status. Redirect only when needed. PayPal captures on payer approval. The payer’s return does not confirm payment. Verify webhook signatures and fulfill once on `PAYMENT.CAPTURE.COMPLETED`. Never fulfill on order or capture decline (lines 115–133).

## Integration detail

If a webhook is missed or delayed, poll order details only as a fallback within rate limits. An order marked `COMPLETED` can represent a decline. Require `purchase_units[0].payments.captures[0].status` to be `COMPLETED` for the expected amount before fulfillment (lines 165–173).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/paysafecard/orders-api-2026-12-26|December 26, 2026 website snapshot]]

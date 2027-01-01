---
title: "PayPal · Afterpay · Eligibility and payment lifecycle"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/afterpay"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/afterpay-2027-01-01.md"
tags: [paypal, apm, afterpay, eligibility, webhooks, refunds]
---

## Overview

This limited-release PayPal guide describes Afterpay, branded ClearPay in the UK. Afterpay authenticates the payer and decides which installment plans to show. PayPal handles capture, notifications and refunds (lines 15–17 and 36–45).

## Key takeaways

- Both seller and payer must be in the listed countries, GB or US. The currencies are GBP and USD. The table lists no cross-border pairing rules. Use `CAPTURE` intent and redirect checkout (lines 21–30).
- Onboard sellers before accepting payment. The guide excludes progressive onboarding, vaulting, one-click reuse and later merchant-initiated charges (lines 32 and 76–79).
- Eligible payers can choose four installments. Some also qualify for 6 or 12 monthly payments (line 34).

## Details

### Payment and fulfillment

Create an order with `payment_source.afterpay`. For `PAYER_ACTION_REQUIRED` send the payer to the `payer-action` link. PayPal captures upon approval with no separate authorization or capture request. A browser return alone cannot confirm payment (lines 49–66).

Fulfill on `PAYMENT.CAPTURE.COMPLETED` with capture status `COMPLETED`. A failed capture produces `PAYMENT.CAPTURE.DECLINED` with status `DECLINED`. If the payer cancels, they return to `cancel_url` without a capture (lines 53–68).

### Refunds

Use the capture’s `refund` link for full, partial or multiple refunds within 120 days of capture (line 72).

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-afterpay]], [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/afterpay-2027-01-01|Afterpay · Eligibility and payment lifecycle · January 1, 2027]] — PayPal Developer, limited release

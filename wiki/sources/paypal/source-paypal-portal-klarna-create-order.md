---
title: "PayPal · Klarna · Choose an order flow"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/create-order"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/create-order-2027-01-01.md"
tags: [paypal, apm, klarna, orders-api, authorization]
---

## Overview

The order guide describes two independent choices for the limited-release Klarna integration. The simplest recommended combination is automatic authorization with single-step source submission (lines 16–25, 34–36).

## Key takeaways

- Use `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` for automatic authorization. The guide describes manual authorization as a separate post-approval call and lists `NO_INSTRUCTION` or omission for that route (lines 22–23).
- Include `payment_source.klarna` at creation for single-step checkout. Multi-step checkout defers the details to confirmation or authorization (lines 27–32).

## Details

“Single-step” refers to supplying the payment source. It does not determine who initiates authorization. “Automatic” describes authorization following approval. Capture is a separate operation in the [[source-paypal-portal-klarna-overview|Klarna overview]].

> [!warning] Contradiction · Omitted processing instruction, January 1, 2027
> The order guide assigns omission to manual authorization (lines 22–23). The [[source-paypal-portal-klarna-create-order-auto-authorization|automatic guide]] explicitly sets `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` in both procedures (lines 23 and 260), yet its parameter table also allows omission for automatic authorization (line 468). The default is unresolved. Use an explicit value for the intended flow.

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-klarna]], [[paypal-apm]]
- [[source-paypal-portal-klarna-set-up|Set up Klarna]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/create-order-2027-01-01|Klarna · Choose an order flow · January 1, 2027]] — PayPal Developer, limited release

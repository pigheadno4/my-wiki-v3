---
title: "PayPal · Klarna · Reconcile payment status"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/track-payment-status"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/track-payment-status-2027-01-01.md"
tags: [paypal, apm, klarna, webhooks, capture]
---

## Overview

PayPal recommends server-side webhooks for this limited-release Klarna integration. Poll the order only if webhook delivery is unavailable (lines 16–21).

## Key takeaways

- Subscribe in the dashboard or via the Webhooks API. `PAYMENT.CAPTURE.COMPLETED` indicates success and `PAYMENT.CAPTURE.DENIED` indicates capture failure (lines 27–29).
- Receive, acknowledge and verify the notification before acting on its contents. The events list and individual event lookup can help investigate a missed notification (lines 30–40).

## Details

Line 42 locates the order ID in the webhook’s `resource.links` entry with `rel` equal to `up`. Check the resource type when parsing this link. The separate [[source-paypal-portal-klarna-capture-payment|capture API examples]] show an authorization as the parent in the HTTP response. Preserve the order, authorization and capture IDs for reconciliation.

For the fallback, call `GET /v2/checkout/orders/{id}` with a bearer token and the create-order ID. Respect rate limits. The listed fields include order status, purchase units and payer data (lines 46–61). The [[source-paypal-portal-klarna-authorize-payment|authorization example]] shows why order status alone cannot prove capture.

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-klarna]], [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/track-payment-status-2027-01-01|Klarna · Reconcile payment status · January 1, 2027]] — PayPal Developer, limited release

---
title: "PayPal · Klarna · Redirect and handle buyer approval"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/redirect-buyer"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/redirect-buyer-2027-01-01.md"
tags: [paypal, apm, klarna, checkout, redirect]
---

## Overview

The limited-release redirect guide covers an order that already has a `payer-action` link. That link takes the buyer to Klarna’s hosted payment page (lines 16–18).

## Key takeaways

- On approval the buyer returns to `return_url`. In the manual flow the order becomes `APPROVED`, while PayPal creates the authorization automatically in the automatic flow (lines 20–25).
- On cancellation or error the buyer reaches `cancel_url`. The order remains `PAYER_ACTION_REQUIRED` (lines 27–30).

## Details

Use the returned authorization ID to capture in the automatic flow. For manual authorization call `POST /v2/checkout/orders/{order_id}/authorize` with the Klarna source (lines 32–35).

This guide assumes a payer-action link. For creation without a source, see the `approve` relation in the [[source-paypal-portal-klarna-create-order-manual-authorization|multi-step instructions]]. The printed approval event on line 23 contains a stray space. Check the event spelling against the [[source-paypal-portal-klarna-set-up|production subscription list]].

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-klarna]], [[paypal-apm]]
- [[source-paypal-portal-klarna-create-order-auto-authorization|Automatic authorization]] and [[source-paypal-portal-klarna-create-order-manual-authorization|manual authorization]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/redirect-buyer-2027-01-01|Klarna · Redirect and handle buyer approval · January 1, 2027]] — PayPal Developer, limited release

---
title: "PayPal · Zip · Match webhook results to the Zip order"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/zip/accept-zip-payments/track-payment-status"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/zip/accept-zip-payments/track-payment-status-2027-01-01.md"
tags: [paypal, apm, zip, webhooks, reconciliation]
---

## Overview

The limited-release guide recommends webhooks for Zip payment status. Poll the order only if notifications are unavailable (lines 16–21).

## Key takeaways

- `CHECKOUT.ORDER.COMPLETED` identifies order completion. The capture result is `PAYMENT.CAPTURE.COMPLETED` or `PAYMENT.CAPTURE.DENIED` (lines 27–30).
- Acknowledge and verify the event on the server before acting. Match the capture to the order using the `rel` value `up` in `resource.links` (lines 31–43).

## Details

### Event coverage

The [[source-paypal-portal-zip-set-up|setup page]] recommends the order completion and capture denial events. The status guide also lists the successful capture event, which the [[source-paypal-portal-zip-redirect-buyer|redirect guide]] uses to confirm capture. These signals describe separate resources. To investigate delivery, list event notifications or request an individual event’s details (line 41).

### Fallback lookup

Use an access token to call `GET /v2/checkout/orders/{id}` with the saved order ID. Inspect status, purchase units and payer information. Limit polling while the order is `PAYER_ACTION_REQUIRED`. The active buyer window can last 10 minutes in the US or 168 hours in Australia (lines 47–59).

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-zip]], [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/zip/accept-zip-payments/track-payment-status-2027-01-01|Zip · Match webhook results to the Zip order · January 1, 2027]] — PayPal Developer, limited release

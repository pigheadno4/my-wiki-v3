---
title: "PayPal · Klarna · Capture the full amount or split a shipment"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/capture-payment"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/capture-payment-2027-01-01.md"
tags: [paypal, apm, klarna, payments-api, capture]
---

## Overview

This limited-release guide matches capture timing to fulfillment. Both the complete and partial paths use `POST /v2/payments/authorizations/{authorization_id}/capture` (lines 16–29 and 103–107).

## Key takeaways

- Capture before the stated 28-day expiry. Monitor the actual expiration time if fulfillment is delayed (line 23).
- For a single shipment the guide allows an empty body or `final_capture` set to `true`. Expect `PAYMENT.CAPTURE.COMPLETED` when capture completes (lines 27–29).

## Details

For a split shipment, send `amount.value` and `amount.currency_code` with `final_capture` set to `false` to keep the authorization open. The example also supplies an invoice ID and request ID. The sum of captures must stay within the original authorization (lines 105–124).

The complete and partial examples each return a capture `id`, amount and seller receivable breakdown. The partial example shows `COMPLETED` alongside `final_capture: false`. That status describes this capture. Its `up` link points back to the authorization, and its `refund` link uses the capture ID (lines 44–101 and 128–185).

> [!warning] Contradiction · Capture timing, January 1, 2027
> The [[source-paypal-portal-klarna-handle-errors|error guide]] describes reversal before “auto-capture” (line 21). The [[source-paypal-portal-klarna-create-order-auto-authorization|automatic authorization procedure]] and capture guide still call for a separate capture by authorization ID. The error description alone cannot establish an automatic capture flow.

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-klarna]], [[paypal-apm]]
- [[source-paypal-portal-klarna-authorize-payment|Authorization ID and links]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/capture-payment-2027-01-01|Klarna · Capture the full amount or split a shipment · January 1, 2027]] — PayPal Developer, limited release

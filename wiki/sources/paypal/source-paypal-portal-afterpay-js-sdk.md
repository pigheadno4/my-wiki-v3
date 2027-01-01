---
title: "PayPal · Afterpay · Integrate Afterpay with JavaScript SDK v6"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/afterpay/js-sdk"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/afterpay/js-sdk-2027-01-01.md"
tags: [paypal, apm, afterpay, javascript-sdk-v6, checkout, webhooks]
---

## Overview

This limited-release JavaScript SDK v6 guide combines a PayPal-hosted Afterpay field and button with server-side Orders v2 creation, order retrieval and a webhook listener. The payer approves in a popup (lines 20–37).

## Key takeaways

- Load `/web-sdk/v6/core`, pass a browser-safe client ID and `afterpay-payments` to `createInstance`, then use `findEligibleMethods` for the order currency and `isEligible("afterpay")` before rendering (lines 39–82).
- The hosted field takes only the full name. Collect email and billing address in the merchant form. Send `email_address`, `billing_address` and each purchase unit’s `invoice_id` from the server (lines 122–130).
- The server sets `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. Use `data.orderId` to read the order in `onApprove`. An additional capture can cause `422 ORDER_COMPLETION_IN_PROGRESS` (lines 130–152, 185 and 254).

## Details

### Launch and display

Create the session with `createAfterpayOneTimePaymentSession` and callbacks for approval, cancellation and errors. Mount `createPaymentFields` with type `name`. From the button click validate the field, then call `start` with `presentationMode: "popup"` and the promise from `createOrder()`. Delayed launches risk popup blocking (lines 86–126 and 156–181).

The example shows success only if there are purchase units, every unit has captures and all captures are `COMPLETED`. Otherwise show pending. Cancellation can return to the cart. Unrecoverable errors get a generic message (lines 185–224).

### Server result and release checks

Verify the webhook signature with the registered webhook ID, match `resource.supplementary_data.related_ids.order_id` on capture and deduplicate fulfillment. `CHECKOUT.ORDER.APPROVED` records approval. `CHECKOUT.PAYMENT-APPROVAL.REVERSED` calls for notifying the payer of cancellation and refund. Fulfill on `PAYMENT.CAPTURE.COMPLETED` and withhold on `PAYMENT.CAPTURE.DECLINED` (lines 228–235).

For HTTP 400 check required server fields. For a 422 on creation check onboarding and `processing_instruction`. Before production remove `testBuyerCountry`, use the live client ID and credentials and load `https://www.paypal.com/web-sdk/v6/core` (lines 252–263).

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-afterpay]], [[paypal-apm]]
- [[source-paypal-portal-afterpay-orders-api|Server request and idempotency]] and [[source-paypal-portal-afterpay|Afterpay eligibility]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/afterpay/js-sdk-2027-01-01|Afterpay · Integrate Afterpay with JavaScript SDK v6 · January 1, 2027]] — PayPal Developer, limited release

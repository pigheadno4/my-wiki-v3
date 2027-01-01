---
title: "PayPal · Afterpay · Integrate Afterpay with Orders v2"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/afterpay/orders-api"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/afterpay/orders-api-2027-01-01.md"
tags: [paypal, apm, afterpay, orders-api, idempotency, webhooks]
---

## Overview

The limited-release Orders v2 guide covers a merchant-controlled checkout. Onboard the seller using the Afterpay product and seller country, get sandbox credentials and a token, and subscribe a reachable server to both capture outcomes (lines 15–27).

## Key takeaways

- Send `POST /v2/checkout/orders` with `intent` set to `CAPTURE` and `processing_instruction` set to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. Supply the amount in GBP or USD and `purchase_units[].invoice_id` (lines 31–84).
- Give each order a unique `PayPal-Request-Id`. Reuse it for an interrupted create request. The first success returns `201 Created`, while the retry returns the original order with `200 OK` (lines 81 and 97).
- A verified `PAYMENT.CAPTURE.COMPLETED` permits fulfillment. On `PAYMENT.CAPTURE.DECLINED` withhold fulfillment and offer another attempt or payment method (lines 144–149 and 308).

## Details

### Required payer fields

Under `payment_source.afterpay` provide `name.given_name`, `name.surname`, `email_address` and `billing_address` with `address_line_1`, `admin_area_1`, `admin_area_2`, `postal_code` and `country_code` (US or GB). Set both `experience_context.return_url` and `experience_context.cancel_url` (lines 86–93).

### Correlation and fulfillment

1. Save the order ID from `PAYER_ACTION_REQUIRED`. Redirect to the returned `payer-action` URL as supplied. The example’s redirect token differs from the order ID (lines 97–140).
2. Check the webhook signature server-side with the registered webhook ID. Reject failures. Match `resource.supplementary_data.related_ids.order_id` to the stored order, then deduplicate by event or capture ID. Approval may happen after the browser closes (lines 144–188).
3. The optional, rate-limited order lookup shows `COMPLETED` on both the order and its capture. Notify the payer after successful capture and fulfill once (lines 194–202 and 281–298).

### Troubleshooting

For HTTP 400 `MISSING_REQUIRED_PARAMETER` inspect `details`. For 422, check `NOT_ENABLED_FOR_PAYMENT_SOURCE` against onboarding, check for an omitted processing instruction and offer another method on `PAYMENT_DENIED`. If no webhook arrives check both subscriptions and listener reachability. Production uses the live API host, credentials and access token (lines 304–313).

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-afterpay]], [[paypal-apm]]
- [[source-paypal-portal-afterpay|Payment and refund eligibility]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/afterpay/orders-api-2027-01-01|Afterpay · Integrate Afterpay with Orders v2 · January 1, 2027]] — PayPal Developer, limited release

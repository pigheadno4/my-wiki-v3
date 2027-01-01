<!-- Source URL: https://developer.paypal.com/limited-release/alternative-payment-methods/zip/manage-refunds.md -->
<!-- Fetched: 2027-01-01 -->
<!-- Discovery: paypal-new linked supplement -->

---
title: Manage refunds
badges:
  - type: neutral
    text: LIMITED
---

# Manage refunds (/limited-release/alternative-payment-methods/zip/manage-refunds)



Process full, partial, or multiple partial refunds for captured Zip payments. Unlike other payment methods, Zip refunds have no time restrictions and can be initiated at any time after the original transaction through the [refunds API.](/api/payments/v2/captures-refund)

**Path parameter:** `capture_id` is the unique identifier for the payment capture found in the webhook response after order completion.

## Full refund [#full-refund]

Send a `POST` request to `/v2/payments/captures/{capture_id}/refund` including the full transaction amount.

```javascript lineNumbers
curl -X POST https://api.sandbox.paypal.com/v2/payments/captures/{capture_id}/refund \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <ACCESS_TOKEN>" \
  -H "PayPal-Request-Id: <UNIQUE_REQUEST_ID>" \
  -d '{
    "amount" : {
       "value": "26.10",
       "currency_code": "USD"
   }
}'
```

## Partial refund [#partial-refund]

Send a `POST` request to `/v2/payments/captures/{capture_id}/refund` with the partial amount. You can issue multiple partial refunds as long as the total doesn't exceed the original captured amount.

```javascript lineNumbers
curl -X POST
https://api.sandbox.paypal.com/v2/payments/captures/{capture_id}/refund \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <ACCESS_TOKEN>" \
  -H "PayPal-Request-Id: <UNIQUE_REQUEST_ID>" \
  -d '{
    "amount" : {
       "value": "10.00",
       "currency_code": "USD"
   }
}'
```

> **Note:** **Note:** PayPal tracks cumulative refund amounts automatically. You'll receive a `PAYMENT.CAPTURE.REFUNDED` webhook upon successful completion of each refund.

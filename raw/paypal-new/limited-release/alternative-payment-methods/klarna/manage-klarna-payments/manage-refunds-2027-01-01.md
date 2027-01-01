<!-- Source URL: https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/manage-klarna-payments/manage-refunds.md -->
<!-- Fetched: 2027-01-01 -->
<!-- Discovery: paypal-new linked supplement -->

---
title: Manage refunds
badges:
  - type: neutral
    text: LIMITED
---

# Manage refunds (/limited-release/alternative-payment-methods/klarna/manage-klarna-payments/manage-refunds)



You can refund Klarna payments directly through the [refunds](/api/payments/v2/captures-refund) API.

## Issue a full refund [#issue-a-full-refund]

Use a [valid access token](/api/rest/#3-get-access-token) and send a POST request to `/v2/payments/captures/{capture_id}/refund` with an empty request body.

**Path parameter**: `capture_id` is the unique identifier for the payment capture. The `capture_id` is found in `purchase_units[].payments.captures[].id` from the completed order response.

#### Sample request [#sample-request]

```javascript lineNumbers
curl -v -X POST https://api-m.sandbox.paypal.com/v2/payments/captures/{capture_id}/refund \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ACCESS-TOKEN" \
  -H "PayPal-Request-Id: YOUR-PAYPAL-REQUEST-ID" \
  -H "PayPal-Auth-Assertion: PAYPAL-AUTH-ASSERTION" \
  -H "PayPal-Partner-Attribution-Id: BN-CODE" \
  -d '{}'
```

On successful request processing, PayPal returns the refund details.

## Issue a partial refund [#issue-a-partial-refund]

To issue a partial refund, send a POST request to `/v2/payments/captures/{capture_id}/refund` and include amount in the request. You can issue several partial refunds for a single capture, if the total refunded amount does not exceed the original captured amount.

**Path parameter**: `capture_id` is the unique identifier for the payment capture. The `capture_id` is found in `purchase_units[].payments.captures[].id` from the completed order response.

#### Sample request [#sample-request-1]

```javascript lineNumbers
curl -v -X POST https://api-m.sandbox.paypal.com/v2/payments/captures/{capture_id}/refund \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ACCESS-TOKEN" \
  -H "PayPal-Request-Id: YOUR-PAYPAL-REQUEST-ID" \
  -H "PayPal-Auth-Assertion: PAYPAL-AUTH-ASSERTION" \
  -H "PayPal-Partner-Attribution-Id: BN-CODE" \
  -d '{
    "amount": {
        "value": "10.00",
        "currency_code": "USD"
    }
}'
```

On successful request processing, PayPal returns the refund details.

**Partner-specific information**

* If you are a platform, pass the build notation (BN) code of the partner in the [PayPal-Partner-Attribution-Id](/api/rest/requests/#paypal-partner-attribution-id) header for server-side calls to the Orders API. PayPal uses this information for reporting and tracking purposes. To find your BN code, see [Code and Credential Reference](/platforms/create-account/#bn-code).
* For a merchant on your platform, pass the [PayPal-Auth-Assertion](/api/rest/requests/) header as part of calls to the Orders API. This ensures that the owner of the saved payment method is the merchant, not your platform.

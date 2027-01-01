<!-- Source URL: https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/capture-payment.md -->
<!-- Fetched: 2027-01-01 -->
<!-- Discovery: paypal-new linked supplement -->

---
title: Capture payments for order
badges:
  - type: neutral
    text: LIMITED
---

# Capture payments for order (/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/capture-payment)



Capturing a payment moves funds from the buyer's account to your merchant account and completes the transaction. You can capture the full authorized amount or partial amounts based on your business needs.

Choose the capture approach that matches your fulfillment workflow:

* [Complete capture](#complete-capture): Capture the full authorized amount when shipping the entire order. Use this for single-item orders or when fulfilling complete orders at once.
* [Partial capture](#partial-capture): Capture portions of the authorized amount as you fulfill items. Use this for multi-item orders, backorders, split shipments, or when final pricing varies.

> **Note:** **Important**: Klarna authorizations expire after 28 days. Capture payments before expiration to avoid authorization failures. Monitor expiration dates and use [reauthorization](/checkout) if needed.

## Complete capture [#complete-capture]

Use a [valid access token](/api/rest/#3-get-access-token) and send a POST request to `/v2/payments/authorizations/{authorization_id}/capture` to capture the full authorized amount. You can either send an empty request body or set `final_capture` to `true` to indicate this is the final capture for the authorization.

After capture completes, you'll receive a PAYMENT.CAPTURE.COMPLETED webhook notification with capture details and transaction information.

#### Sample request

```text lineNumbers
curl -X POST https://api.sandbox.paypal.com/v2/payments/authorizations/9RN122029T021534A/capture \
  -H "Content-Type: application/json" \
  -H "PayPal-Request-Id: YOUR-PAYPAL-REQUEST-ID" \
  -H "Authorization: Bearer ACCESS-TOKEN" \
  -H "PayPal-Partner-Attribution-Id: BN-CODE" \
  --d '{}'
```

#### Sample response

```json lineNumbers
{
    "id": "34W41019FH612472T",
    "amount": {
        "currency_code": "USD",
        "value": "1001.00"
    },
    "final_capture": true,
    "seller_protection": {
        "status": "ELIGIBLE",
        "dispute_categories": [
            "ITEM_NOT_RECEIVED",
            "UNAUTHORIZED_TRANSACTION"
        ]
    },
    "disbursement_mode": "INSTANT",
    "seller_receivable_breakdown": {
        "gross_amount": {
            "currency_code": "USD",
            "value": "1001.00"
        },
        "paypal_fee": {
            "currency_code": "USD",
            "value": "60.45"
        },
        "net_amount": {
            "currency_code": "USD",
            "value": "940.55"
        }
    },
    "invoice_id": "invoice_id_1760697237",
    "custom_id": "custom_id_01029",
    "status": "COMPLETED",
    "payee": {
        "email_address": "p4pmp_005d3c52-63ec-414d-b110-a7d2cfa6b0a6@paypal.com",
        "merchant_id": "Z5L44SF58KGQW"
    },
    "create_time": "2025-10-17T10:36:27Z",
    "update_time": "2025-10-17T10:36:27Z",
    "links": [
        {
            "href": "https://api-m.paypal.com/v2/payments/captures/34W41019FH612472T",
            "rel": "self",
            "method": "GET"
        },
        {
            "href": "https://api-m.paypal.com/v2/payments/captures/34W41019FH612472T/refund",
            "rel": "refund",
            "method": "POST"
        },
        {
            "href": "https://api-m.paypal.com/v2/payments/authorizations/9RN122029T021534A",
            "rel": "up",
            "method": "GET"
        }
    ]
}
```

## Partial capture [#partial-capture]

Use a [valid access token](/api/rest/#3-get-access-token) and send a POST request to `/v2/payments/authorizations/{authorization_id}/capture` to capture a portion of the authorized amount. Set `final_capture` to `false` to allow additional captures from the same authorization.

> **Note:** **Note**: The total of all captures cannot exceed the original authorization amount. Track capture amounts to avoid exceeding authorization limits.

#### Sample request

```text lineNumbers
curl -X POST https://api.sandbox.paypal.com/v2/payments/authorizations/6A8715427W114745J/capture \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <ACCESS_TOKEN>" \
  -H "PayPal-Request-Id: <UNIQUE_REQUEST_ID>" \
  -d '{
    "amount": {
        "value": "10.00",
        "currency_code": "USD"
    },
    "invoice_id": "ARG0-1761283036",
    "final_capture": false
}'
```

#### Sample response

```json lineNumbers
{
    "id": "0KM29404HM265115N",
    "amount": {
        "currency_code": "USD",
        "value": "10.00"
    },
    "final_capture": false,
    "seller_protection": {
        "status": "ELIGIBLE",
        "dispute_categories": [
            "ITEM_NOT_RECEIVED",
            "UNAUTHORIZED_TRANSACTION"
        ]
    },
    "disbursement_mode": "INSTANT",
    "seller_receivable_breakdown": {
        "gross_amount": {
            "currency_code": "USD",
            "value": "10.00"
        },
        "paypal_fee": {
            "currency_code": "USD",
            "value": "1.09"
        },
        "net_amount": {
            "currency_code": "USD",
            "value": "8.91"
        }
    },
    "invoice_id": "ARG0-1761283036",
    "custom_id": "custom_id_01029",
    "status": "COMPLETED",
    "payee": {
        "email_address": "p4pmp_005d3c52-63ec-414d-b110-a7d2cfa6b0a6@paypal.com",
        "merchant_id": "Z5L44SF58KGQW"
    },
    "create_time": "2025-10-21T12:24:20Z",
    "update_time": "2025-10-21T12:24:20Z",
    "links": [
        {
            "href": "https://api-m.paypal.com/v2/payments/captures/0KM29404HM265115N",
            "rel": "self",
            "method": "GET"
        },
        {
            "href": "https://api-m.paypal.com/v2/payments/captures/0KM29404HM265115N/refund",
            "rel": "refund",
            "method": "POST"
        },
        {
            "href": "https://api-m.paypal.com/v2/payments/authorizations/6A8715427W114745J",
            "rel": "up",
            "method": "GET"
        }
    ]
}
```

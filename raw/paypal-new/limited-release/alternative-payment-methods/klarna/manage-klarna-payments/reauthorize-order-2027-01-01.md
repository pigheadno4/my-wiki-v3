<!-- Source URL: https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/manage-klarna-payments/reauthorize-order.md -->
<!-- Fetched: 2027-01-01 -->
<!-- Discovery: paypal-new linked supplement -->

---
title: Reauthorize order
badges:
  - type: neutral
    text: LIMITED
---

# Reauthorize order (/limited-release/alternative-payment-methods/klarna/manage-klarna-payments/reauthorize-order)



Use a valid access token and send a POST request to `/v2/payments/authorizations/{authorization_id}/reauthorize` to reauthorize an authorization before it expires. Klarna extends authorizations by 28 days, which is their default period. When reauthorizing, you have the option to increase the authorization amount.

> **Note:** Note: You can set a custom authorization expiration date by including `expiration_time` in the `payment_source.klarna.authorization_context`.

On successful reauthorization, the PayPal server returns a new authorization with a fresh authorization ID for subsequent capture or void operations. The reauthorization also resets the expiration timer to 28 days, starting from the date you trigger the reauthorization.

#### Request example

```json lineNumbers
{
    "amount": {
        "value": "10.99",
        "currency_code": "GBP"
    }
}
```

#### Response example

```json lineNumbers
{
  "id": "8AA831015G517922L",
  "status": "CREATED",
  "links": [
    {
      "rel": "self",
      "method": "GET",
      "href": "https://api-m.paypal.com/v2/payments/authorizations/8AA831015G517922L"
    },
    {
      "rel": "capture",
      "method": "POST",
      "href": "https://api-m.paypal.com/v2/payments/authorizations/8AA831015G517922L/capture"
    },
    {
      "rel": "void",
      "method": "POST",
      "href": "https://api-m.paypal.com/v2/payments/authorizations/8AA831015G517922L/void"
    },
    {
      "rel": "reauthorize",
      "method": "POST",
      "href": "https://api-m.paypal.com/v2/payments/authorizations/8AA831015G517922L/reauthorize"
    }
  ]
}
```

On successful reauthorization, the PayPal server returns a new authorization with:

* A new authorization ID
* Updated expiration time
* New HATEOAS links for subsequent capture or void operations

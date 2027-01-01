<!-- Source URL: https://developer.paypal.com/reference/guidelines/idempotency.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Make idempotent REST API calls
description: Use a unique request ID header to retry failed calls and avoid
  duplicate requests.
badges:
  - type: neutral
    text: API
---

# Make idempotent REST API calls (/reference/guidelines/idempotency)



Make idempotent calls so you can retry a request any number of times without the server creating or completing an action on a resource more than one time. You can retry idempotent calls that fail with network timeouts or HTTP `5xx` status codes for as long as the server stores the ID. Idempotency helps you correlate request payloads with response payloads, eliminate duplicate requests, and retry failed requests or requests with unclear responses.

To enforce idempotency on REST API `POST` calls, use the [`PayPal-Request-Id`](/api/rest/requests/#paypal-request-id) request header, which contains a unique ID that you generate and the server stores for a period of time.

> **Note:** **Note:** Not all APIs support this header. To find out whether your API supports it and how long the server stores the ID, see the reference for your API.
>
> If you use a REST SDK, the SDK handles idempotency and the `PayPal-Request-Id` header for you.

For example, when you include a previously used `PayPal-Request-Id` header in a request, PayPal returns the latest status of the previous request that used that header. When you omit the `PayPal-Request-Id` header from a request, PayPal duplicates the request.

> **Note:** **Note:** When you send two simultaneous API requests with the same `PayPal-Request-Id` header, PayPal processes the first request and might fail the second request.

## Example [#example]

A [capture authorized payment](/api/payments/v2/authorizations-capture) request that includes a `PayPal-Request-Id` header times out but the server captures the payment.

You retry the original request with the same `PayPal-Request-Id` header:

<div className="pl-[1.625rem]" />

```text lineNumbers
curl -v -X POST https://api-m.sandbox.paypal.com/v2/payments/authorizations/0VF52814937998046/capture \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer Access-Token" \
  -H "PayPal-Request-Id: 123e4567-e89b-12d3-a456-426655440010" \
  -d '{
  "amount": {
    "value": "10.99",
    "currency_code": "USD"
  },
  "invoice_id": "INVOICE-123",
  "final_capture": true
}'
```

If this request succeeds, PayPal returns the latest status of the request, which is the HTTP `201 Created` status code and a JSON response body that shows captured payment details. The server does not capture the payment again because the capture succeeded in the first call.

<div className="pl-[1.625rem]" />

```json lineNumbers
{
  "id": "2GG279541U471931P",
  "status": "COMPLETED",
  "links": [
    {
      "rel": "self",
      "method": "GET",
      "href": "https://api-m.paypal.com/v2/payments/captures/2GG279541U471931P"
    },
    {
      "rel": "refund",
      "method": "POST",
      "href": "https://api-m.paypal.com/v2/payments/captures/2GG279541U471931P/refund"
    },
    {
      "rel": "up",
      "method": "GET",
      "href": "https://api-m.paypal.com/v2/payments/authorizations/0VF52814937998046"
    }
  ]
}
```

## Usage notes [#usage-notes]

Consider the following when you set the `PayPal-Request-Id` header:

* The `PayPal-Request-Id` header value needs to be unique for each request and each API call type. For example, an authorize payment call and a capture authorized payment call each need a unique value.
* Use the UUID standard for the `PayPal-Request-Id` header value because it meets the 38 single-byte character limit.
* PayPal provides the current status of a request, not the status of the original request.

## Support, docs, and resources [#support-docs-and-resources]

* [OAuth 2.0](https://oauth.net/2/)
* [Merchant technical support](https://www.paypal.com/mts)
* [Merchant integration and technical support forum](https://www.paypal-community.com/t5/Merchant-Integration-Technical/ct-p/mts)
* [Stackoverflow PayPal forum](https://stackoverflow.com/questions/tagged/paypal)
* [PayPal help center](https://www.paypal.com/cgi-bin/helpweb?cmd=_help)

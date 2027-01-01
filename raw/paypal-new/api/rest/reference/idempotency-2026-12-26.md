<!-- Source URL: https://developer.paypal.com/api/rest/reference/idempotency.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Idempotency
---

# Idempotency (/api/rest/reference/idempotency)



You can make idempotent calls any number of times without concern that the server creates or completes an action on a resource more than once. You can retry idempotent calls that fail with network timeouts or HTTP `5xx` status codes for as long as the server stores the ID. Idempotency enables you to correlate request payloads with response payloads, eliminate duplicate requests, and retry failed requests or requests with unclear responses.

To enforce idempotency on REST API `POST` calls, use the [`PayPal-Request-Id`](/api/rest/requests/#paypal-request-id) request header, which contains a unique user-generated ID that the server stores for a period of time.

> **Info:** **Note:** Not all APIs support this header. To determine whether your API supports it
> and for information about how long the server stores the ID, see the reference
> for your API.
>
> <br />
>
> If you are using a REST SDK, idempotency and the `PayPal-Request-Id` header
> are abstracted for you.

For example, when you include a previously specified `PayPal-Request-Id` header in a request, PayPal returns the latest status of the previous request that used that same header. Conversely, when you omit the `PayPal-Request-Id` header from a request, PayPal duplicates the request.

> **Info:** **Note:** When you send two simultaneous API requests with same `PayPal-Request-Id`
> header, PayPal processes the first request and might fail the second request.

## Example [#example]

A [capture authorized payment](/api/payments/v2/authorizations-capture/) request that includes a `PayPal-Request-Id` header times out but the server captures the payment.

You retry the original request with the same `PayPal-Request-Id` header:

```bash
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

```json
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

* The `PayPal-Request-Id` header value must be unique for both each request and an API call type. For example, authorize payment and capture authorized payment.
* PayPal recommends that you use the UUID standard for the `PayPal-Request-Id` header value because it meets the 38 single-byte character limit.
* PayPal provides the status of a request at the current time and not the status of the original request.

## Support, docs, and resources [#support-docs-and-resources]

* [OAuth 2.0](https://oauth.net/2/)
* [Merchant Technical Support](https://www.paypal.com/mts)
* [Stackoverflow PayPal forum](https://stackoverflow.com/questions/tagged/paypal)
* [PayPal Help Center](https://www.paypal.com/cgi-bin/helpweb?cmd=_help)

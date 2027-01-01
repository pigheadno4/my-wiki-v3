<!-- Source URL: https://developer.paypal.com/platforms/invoicing/test-and-go-live.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Test and go live with invoicing
---

# Test and go live with invoicing (/platforms/invoicing/test-and-go-live)



You can run negative tests on your integration to manage the responses you give to your customers.

## Know before you code [#know-before-you-code]

* Before you trigger a simulation, you'll need to get an access token.
* Use Postman to explore and test PayPal APIs.

> **Info:**
>
> ### Explore PayPal APIs with Postman [#explore-paypal-apis-with-postman]
>
> You can use Postman to explore and test PayPal APIs. Learn more in our [Postman guide](/api/rest/postman).

## Simulation methods [#simulation-methods]

To trigger a simulation for the Invoices API, you can use a [JSON pointer in the request payload](/platforms/invoicing/test-and-go-live/#using-a-json-pointer-in-the-request-payload) or a [path parameter in the request URI](/platforms/invoicing/test-and-go-live/#use-a-path-parameter-in-the-request-uri).

Test values are case sensitive.

### Using a JSON pointer in the request payload [#using-a-json-pointer-in-the-request-payload]

| **Trigger**      | **Test value** | **Simulated Error Response** |
| ---------------- | -------------- | ---------------------------- |
| detail/reference | ERRINV002      | PERMISSION\_DENIED           |

### Request [#request]

```text lineNumbers
curl -X POST \
  https://api-m.sandbox.paypal.com/v2/invoicing/invoices \
  -H 'Authorization: Bearer <Access Token>' \
  -H "PayPal-Partner-Attribution-Id: <BN-Code>" \
  -H 'Content-Type: application/json' \
  -d '{
          "detail":
          {
                    "reference": "ERRINV002"
          }
}'
```

### Response [#response]

```json lineNumbers
{
    "localizedMessage": "No permission for the requested operation. ",
    "name": "PERMISSION_DENIED",
    "message": "No permission for the requested operation. ",
    "details": [
        {
            "issue": "No permission for the requested operation. "
        }
    ],
    "information_link": "https://developer.paypal.com/docs/archive/permissions-service/",
    "debug_id": "6e07326c281c4"
}
```

## Use a path parameter in the request URI [#use-a-path-parameter-in-the-request-uri]

| **Trigger or test value**                       | **Simulated error response** |
| ----------------------------------------------- | ---------------------------- |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0010 | INVOICE\_NOT\_FOUND          |

### Request [#request-1]

```text lineNumbers
curl -X GET \
  https://api-m.sandbox.paypal.com/v2/invoicing/invoices/INV2-ABCD-1234-EINV-0010 \
  -H 'Authorization: Bearer <Access Token>' \
  -H 'Content-Type: application/json'
```

### Response [#response-1]

```json lineNumbers
{
    "name": "RESOURCE_NOT_FOUND",
    "message": "The specified resource does not exist.",
    "debug_id": "98b2b9d2d89cb",
    "links": [
        {
            "href": "https://developer.paypal.com/invoicing/errors/",
            "rel": "information_link"
        }
    ]
}
```

## Test values [#test-values]

Test values are case sensitive.

* [Generate invoice number](/platforms/invoicing/test-and-go-live/#generate-invoice-number)
* [Create invoices](/platforms/invoicing/test-and-go-live/#create-invoices)
* [Get invoice](/platforms/invoicing/test-and-go-live/#get-invoice)
* [Delete invoice](/platforms/invoicing/test-and-go-live/#delete-invoice)
* [Fully update invoice details](/platforms/invoicing/test-and-go-live/#fully-update-invoice-details)
* [Cancel sent invoice](/platforms/invoicing/test-and-go-live/#cancel-sent-invoice)
* [Record payment for invoice](/platforms/invoicing/test-and-go-live/#record-payment-for-invoice)
* [Delete payment](/platforms/invoicing/test-and-go-live/#delete-payment)
* [Record refund for invoice](/platforms/invoicing/test-and-go-live/#record-refund-for-invoice)
* [Delete refund](/platforms/invoicing/test-and-go-live/#delete-refund)
* [Send invoice reminder](/platforms/invoicing/test-and-go-live/#send-invoice-reminder)
* [Send invoice](/platforms/invoicing/test-and-go-live/#send-invoice)
* [Search invoices](/platforms/invoicing/test-and-go-live/#search-invoices)

### Generate invoice number [#generate-invoice-number]

Use the path parameter in the request URI method to simulate the following error responses at POST /v2/invoicing/invoices/generate-next-invoice-number.

| **Trigger** | **Test value** | **Simulated error response** |
| ----------- | -------------- | ---------------------------- |
| reference   | ERRINV066      | INTERNAL\_SERVER\_ERROR      |
| reference   | ERRINV067      | PERMISSION\_DENIED           |

### Create invoices [#create-invoices]

Use the JSON pointer method to simulate the following error responses at POST v2/invoicing/invoices/.

| **Trigger**      | **Test value** | **Simulated positive response**     |
| ---------------- | -------------- | ----------------------------------- |
| detail.reference | ERRINV001      | INTERNAL\_SERVER\_ERROR             |
| detail.reference | ERRINV002      | PERMISSION\_DENIED                  |
| detail.reference | ERRINV003      | UNSUPPORTED\_MEDIA\_TYPE            |
| detail.reference | ERRINV004      | VALIDATION\_ERROR\_EMPTY\_BODY      |
| detail.reference | ERRINV005      | INVALID\_REQUEST\_GENERIC           |
| detail.reference | ERRINV006      | INVALID\_REQUEST\_SCHEMA\_VIOLATION |

### Get invoice [#get-invoice]

Use the path parameter in the request URI method to simulate the following error responses at GET /v2/invoicing/invoices/\{invoice\_id}.

| **Trigger or test value**                       | **Simulated error response** |
| ----------------------------------------------- | ---------------------------- |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0007 | INTERNAL\_SERVER\_ERROR      |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0008 | PERMISSION\_DENIED           |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0009 | UNAUTHORIZED\_ACCESS         |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0010 | INVOICE\_NOT\_FOUND          |

### Delete invoice [#delete-invoice]

Use the path parameter in the request URI method to simulate the following response at DELETE /v2/invoicing/invoices/\{invoice\_id}.

| **Trigger or test value**                       | **Simulated positive response** |
| ----------------------------------------------- | ------------------------------- |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0059 | PAYLOAD WITH 200 RESPONSE CODE  |

Use the path parameter in the request URI method to simulate the following error responses at DELETE /v2/invoicing/invoices/\{invoice\_id}.

| **Trigger or test value**                       | **Simulated error response** |
| ----------------------------------------------- | ---------------------------- |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0055 | INTERNAL\_SERVER\_ERROR      |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0056 | PERMISSION\_DENIED           |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0057 | UNAUTHORIZED\_ACCESS         |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0058 | INVOICE\_NOT\_FOUND          |

### Fully update invoice details [#fully-update-invoice-details]

Use the path parameter in the request URI method to simulate the following error responses at PUT /v2/invoicing/invoices/\{invoice\_id}.

| **Trigger or test value**                       | **Simulated error response**        |
| ----------------------------------------------- | ----------------------------------- |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0060 | INTERNAL\_SERVER\_ERROR             |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0061 | PERMISSION\_DENIED                  |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0062 | UNSUPPORTED\_MEDIA\_TYPE            |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0063 | VALIDATION\_ERROR\_EMPTY\_BODY      |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0064 | INVALID\_REQUEST\_GENERIC           |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0065 | INVALID\_REQUEST\_SCHEMA\_VIOLATION |

### Cancel sent invoice [#cancel-sent-invoice]

Use the path parameter in the request URI method to simulate the following response at POST /v2/invoicing/invoices/\{invoice\_id}/cancel.

| **Trigger or test value**                              | **Simulated positive response** |
| ------------------------------------------------------ | ------------------------------- |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0029/cancel | PAYLOAD WITH 204 RESPONSE CODE  |

Use the path parameter in the request URI method to simulate the following error responses at POST /v2/invoicing/invoices/\{invoice\_id}/cancel.

| **Trigger or test value**                              | **Simulated error response**            |
| ------------------------------------------------------ | --------------------------------------- |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0024/cancel | INTERNAL\_SERVER\_ERROR                 |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0025/cancel | PERMISSION\_DENIED                      |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0026/cancel | UNAUTHORIZED\_ACCESS                    |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0027/cancel | INVOICE\_NOT\_FOUND                     |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0028/cancel | CANT\_CANCEL\_INVOICE\_IN\_DRAFT\_STATE |

### Record payment for invoice [#record-payment-for-invoice]

Use the path parameter in the request URI method to simulate the following response at POST /v2/invoicing/invoices/\{invoice\_id}/payments.

| **Trigger or test value**                                | **Simulated positive response** |
| -------------------------------------------------------- | ------------------------------- |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0037/payments | PAYLOAD WITH 200 RESPONSE CODE  |

Use the path parameter in the request URI method to simulate the following error responses at POST /v2/invoicing/invoices/\{invoice\_id}/payments.

| **Trigger or test value**                                | **Simulated error response**               |
| -------------------------------------------------------- | ------------------------------------------ |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0031/payments | INTERNAL\_SERVER\_ERROR                    |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0032/payments | PERMISSION\_DENIED                         |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0033/payments | UNAUTHORIZED\_ACCESS                       |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0034/payments | INVOICE\_NOT\_FOUND                        |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0035/payments | CANT\_PAY\_AN\_PAID\_OR\_CANCELED\_INVOICE |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0036/payments | CANT\_PAY\_MORE\_THAN\_INVOICE\_AMOUNT     |

### Delete payment [#delete-payment]

Use the path parameter in the request URI method to simulate the following response at DELETE /v2/invoicing/invoices/INV2-ABCD-1234-EFGH-5678/payments/\{transaction\_id}.

| Trigger or test value                                                          | Simulated positive response    |
| ------------------------------------------------------------------------------ | ------------------------------ |
| /v2/invoicing/invoices/INV2-ABCD-1234-EFGH-5678/payments/EXT-ABCDEFGHERRINV042 | PAYLOAD WITH 200 RESPONSE CODE |

Use the path parameter in the request URI method to simulate the following error responses at DELETE /v2/invoicing/invoices/INV2-ABCD-1234-EFGH-5678/payments/\{transaction\_id}.

| Trigger or test value                                                          | Simulated error response         |
| ------------------------------------------------------------------------------ | -------------------------------- |
| /v2/invoicing/invoices/INV2-ABCD-1234-EFGH-5678/payments/EXT-ABCDEFGHERRINV038 | INTERNAL\_SERVER\_ERROR          |
| /v2/invoicing/invoices/INV2-ABCD-1234-EFGH-5678/payments/EXT-ABCDEFGHERRINV039 | PERMISSION\_DENIED               |
| /v2/invoicing/invoices/INV2-ABCD-1234-EFGH-5678/payments/EXT-ABCDEFGHERRINV040 | UNAUTHORIZED\_ACCESS             |
| /v2/invoicing/invoices/INV2-ABCD-1234-EFGH-5678/payments/EXT-ABCDEFGHERRINV041 | PAYMENT\_OR\_INVOICE\_NOT\_FOUND |

### Record refund for invoice [#record-refund-for-invoice]

Use the path parameter in the request URI method to simulate the following response at POST /v2/invoicing/invoices/\{invoice\_id}/refunds.

| **Trigger or test value**                               | **Simulated positive response** |
| ------------------------------------------------------- | ------------------------------- |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0049/refunds | PAYLOAD WITH 200 RESPONSE CODE  |

Use the path parameter in the request URI method to simulate the following error responses at POST /v2/invoicing/invoices/\{invoice\_id}/refunds.

| **Trigger or test value**                               | **Simulated error response**              |
| ------------------------------------------------------- | ----------------------------------------- |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0043/refunds | INTERNAL\_SERVER\_ERROR                   |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0044/refunds | PERMISSION\_DENIED                        |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0045/refunds | UNAUTHORIZED\_ACCESS                      |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0046/refunds | INVOICE\_NOT\_FOUND                       |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0047/refunds | CANT\_REFUND\_A\_CANCELED\_INVOICE        |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0048/refunds | CANT\_REFUND\_MORE\_THAN\_PAYMENT\_AMOUNT |

### Delete refund [#delete-refund]

Use the path parameter in the request URI method to simulate the following response at DELETE /v2/invoicing/invoices/\{invoice\_id}/refunds/\{transaction\_id}.

| **Trigger or test value**                                                     | **Simulated positive response** |
| ----------------------------------------------------------------------------- | ------------------------------- |
| /v2/invoicing/invoices/INV2-ABCD-1234-EFGH-5678/refunds/EXT-ABCDEFGHERRINV054 | PAYLOAD WITH 200 RESPONSE CODE  |

Use the path parameter in the request URI method to simulate the following error responses at DELETE /v2/invoicing/invoices/\{invoice\_id}/refunds/\{transaction\_id}/delete.

| **Trigger or test value**                                                     | **Simulated error response**    |
| ----------------------------------------------------------------------------- | ------------------------------- |
| /v2/invoicing/invoices/INV2-ABCD-1234-EFGH-5678/refunds/EXT-ABCDEFGHERRINV050 | INTERNAL\_SERVER\_ERROR         |
| /v2/invoicing/invoices/INV2-ABCD-1234-EFGH-5678/refunds/EXT-ABCDEFGHERRINV051 | PERMISSION\_DENIED              |
| /v2/invoicing/invoices/INV2-ABCD-1234-EFGH-5678/refunds/EXT-ABCDEFGHERRINV052 | UNAUTHORIZED\_ACCESS            |
| /v2/invoicing/invoices/INV2-ABCD-1234-EFGH-5678/refunds/EXT-ABCDEFGHERRINV053 | REFUND\_OR\_INVOICE\_NOT\_FOUND |

### Send invoice reminder [#send-invoice-reminder]

Use the path parameter in the request URI method to simulate the following response at POST /v2/invoicing/invoices/\{invoice\_id}/remind.

| **Trigger or test value**                              | **Simulated positive response** |
| ------------------------------------------------------ | ------------------------------- |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0023/remind | PAYLOAD WITH 200 RESPONSE CODE  |

Use the path parameter in the request URI method to simulate the following error responses at POST /v2/invoicing/invoices/\{invoice\_id}/remind.

| **Trigger or test value**                              | **Simulated error response**                  |
| ------------------------------------------------------ | --------------------------------------------- |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0017/remind | INTERNAL\_SERVER\_ERROR                       |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0018/remind | PERMISSION\_DENIED                            |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0019/remind | UNAUTHORIZED\_ACCESS                          |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0020/remind | INVOICE\_NOT\_FOUND                           |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0021/remind | CANT\_REMIND\_INVOICE\_IN\_DRAFT\_STATE       |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0022/remind | CANT\_REMIND\_INVOICE\_WITHOUT\_BILLING\_INFO |

### Send invoice [#send-invoice]

Use the path parameter in the request URI method to simulate the following response at POST /v2/invoicing/invoices/\{invoice\_id}/send.

| **Trigger or test value**                            | **Simulated positive response** |
| ---------------------------------------------------- | ------------------------------- |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0016/send | PAYLOAD WITH 200 RESPONSE CODE  |

Use the path parameter in the request URI method to simulate the following error responses at POST /v2/invoicing/invoices/\{invoice\_id}/send.

| **Trigger or test value**                            | **Simulated error response**        |
| ---------------------------------------------------- | ----------------------------------- |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0011/send | INTERNAL\_SERVER\_ERROR             |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0012/send | PERMISSION\_DENIED                  |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0013/send | UNAUTHORIZED\_ACCESS                |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0014/send | INVOICE\_NOT\_FOUND                 |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0015/send | CANT\_SEND\_INVOICE\_WITHOUT\_EMAIL |
| /v2/invoicing/invoices/INV2-ABCD-1234-EINV-0030/send | CANT\_SEND\_ALREADY\_SENT\_INVOICE  |

### Search invoices [#search-invoices]

Use the path parameter in the request URI method to simulate the following error responses at POST /v2/invoicing/search-invoices.

| **Trigger or test value** | **Simulated error response** |
| ------------------------- | ---------------------------- |
| ERRINV068                 | INTERNAL\_SERVER\_ERROR      |
| ERRINV069                 | PERMISSION\_DENIED           |
| ERRINV070                 | INVALID\_REQUEST             |

## Go live [#go-live]

1. Change the base URL for all your REST API calls from [https://api-m.sandbox.paypal.com](https://api-m.sandbox.paypal.com) to [https://api-m.paypal.com](https://api-m.paypal.com).
2. Change the references to your sandbox API credentials to the live credentials. To get live API credentials, [create a live REST API](/platforms/create-account/#create-your-live-api-caller-account).

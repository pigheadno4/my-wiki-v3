<!-- Source URL: https://developer.paypal.com/scalapay/orders-v2-api.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Integrate Scalapay using the Orders v2 API
description: Create and process a Scalapay payment on your server using the Orders v2 API.
---

# Integrate Scalapay using the Orders v2 API (/scalapay/orders-v2-api)



Use the Orders v2 API to create a Scalapay order on your server, redirect the buyer to Scalapay for approval, and confirm the payment from webhook events. Use this guide if you build your own checkout page. If you want PayPal to render the Scalapay button, use the [JavaScript SDK integration](/scalapay/js-sdk/).

## Know before you code [#know-before-you-code]

* Onboard your sellers for Scalapay before they accept payments. Progressive onboarding isn't supported for alternative payment methods. [Start onboarding](https://www.paypal.com/unifiedonboarding/entry?country.x=\&products=scalapay).
* Get a sandbox access token. See [Get started](/api/rest/) for your client ID and client secret.
* Presentment and processing must use `EUR`.
* The buyer is located in Austria, Belgium, Finland, France, Germany, Italy, Netherlands, Portugal, Spain.
* Scalapay captures the payment automatically when the buyer approves the order. Set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`, and don't make a separate capture call.
* [Subscribe to webhooks](/platforms/checkout/apm/reference/subscribe-to-webhooks/) and listen for `PAYMENT.CAPTURE.COMPLETED` and `PAYMENT.CAPTURE.DECLINED`.

The samples in this guide use the sandbox. To go live, replace `api-m.sandbox.paypal.com` with `api-m.paypal.com` and use your live credentials.

## 1. Offer Scalapay on the checkout page [#1-offer-scalapay-on-the-checkout-page]

Show Scalapay as a payment option on your checkout page. Collect the buyer's full name and country code. You send them in the create order request. For icons, see [Payment method icons](/platforms/checkout/apm/reference/method-icons/).

## 2. Create an order [#2-create-an-order]

Make a `POST` call to the [create order endpoint](/api/orders/v2/orders-create). Set `intent` to `CAPTURE`, set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`, and pass a `payment_source.scalapay` object.

### Sample request [#sample-request]

```bash lineNumbers
curl -s -X POST https://api-m.sandbox.paypal.com/v2/checkout/orders \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN' \
  -H 'PayPal-Request-Id: REQUEST-ID' \
  -d '{
    "intent": "CAPTURE",
    "processing_instruction": "ORDER_COMPLETE_ON_PAYMENT_APPROVAL",
    "purchase_units": [
      {
        "reference_id": "d9f80740-38f0-11e8-b467-0ed5f89f718b",
        "amount": {
          "currency_code": "EUR",
          "value": "100.00"
        }
      }
    ],
    "payment_source": {
      "scalapay": {
        "country_code": "FR",
        "email": "payer@example.com",
        "name": {
          "full_name": "Firstname Lastname"
        },
        "phone": {
          "country_code": "33",
          "national_number": "5550100"
        }
      }
    }
  }'
```

### Sample response [#sample-response]

A successful call returns `200 OK` with the status `PAYER_ACTION_REQUIRED`. The buyer hasn't approved the payment yet. Save the `id` to match webhook events later.

```json lineNumbers
{
  "id": "5O190127TN364715T",
  "status": "PAYER_ACTION_REQUIRED",
  "payment_source": {
    "scalapay": {
      "country_code": "FR",
      "email": "payer@example.com",
      "name": {
        "full_name": "Firstname Lastname"
      },
      "phone": {
        "country_code": "33",
        "national_number": "5550100"
      }
    }
  },
  "links": [
    {
      "href": "https://api-m.sandbox.paypal.com/v2/checkout/orders/5O190127TN364715T",
      "rel": "self",
      "method": "GET"
    },
    {
      "href": "https://www.sandbox.paypal.com/payment/scalapay?token=1O230127XN364715T",
      "rel": "payer-action",
      "method": "GET"
    }
  ]
}
```

### Request parameters [#request-parameters]

| Field                                           | Required | Description                                                                               |
| ----------------------------------------------- | -------- | ----------------------------------------------------------------------------------------- |
| `payment_source.scalapay.country_code`          | Yes      | Two-character ISO 3166-1 country code of the buyer, such as `FR`.                         |
| `payment_source.scalapay.email`                 | Yes      | Email address of the buyer. PayPal uses it to send payment instructions and confirmation. |
| `payment_source.scalapay.name.full_name`        | Yes      | Full name of the account holder.                                                          |
| `payment_source.scalapay.phone.country_code`    | Yes      | Country calling code of the phone number, without the leading `+`.                        |
| `payment_source.scalapay.phone.national_number` | Yes      | National part of the phone number, digits only.                                           |
| `payment_source.scalapay.experience_context`    | No       | Settings for the approval flow, such as the authentication methods that you accept.       |

## 3. Redirect the buyer for approval [#3-redirect-the-buyer-for-approval]

Redirect the buyer to the URL in the `payer-action` link from the response. Read the URL from the response. Don't build it yourself.

The buyer authenticates with Scalapay and returns to your site. Confirm the payment with webhook events.

## 4. Listen for webhook events [#4-listen-for-webhook-events]

The buyer can approve the payment after they close your checkout page, so use webhook events for the final status. Match `resource.supplementary_data.related_ids.order_id` to your order ID.

| Event                       | Meaning                                                          | Your action                                      |
| --------------------------- | ---------------------------------------------------------------- | ------------------------------------------------ |
| `PAYMENT.CAPTURE.COMPLETED` | The buyer approved and the capture succeeded.                    | Fulfill the order.                               |
| `PAYMENT.CAPTURE.DECLINED`  | The capture failed.                                              | Tell the buyer and offer another payment method. |
| `CHECKOUT.ORDER.DECLINED`   | The order was declined. See `most_recent_errors` in the payload. | Tell the buyer and offer another payment method. |

### Sample webhook payload [#sample-webhook-payload]

```json lineNumbers
{
  "id": "WH-PCC34013XN258845Y-6UL874594M331671A",
  "event_type": "PAYMENT.CAPTURE.COMPLETED",
  "resource_type": "capture",
  "resource_version": "2.0",
  "summary": "Payment completed for EUR 100.00",
  "resource": {
    "id": "3C679366HH908993F",
    "status": "COMPLETED",
    "amount": {
      "currency_code": "EUR",
      "value": "100.00"
    },
    "final_capture": true,
    "supplementary_data": {
      "related_ids": {
        "order_id": "5O190127TN364715T"
      }
    }
  }
}
```

## 5. Show order details [#5-show-order-details]

If a webhook event is missing or late, call the show order details endpoint to check the order status. Use webhook events as your primary signal, and follow the API rate limits if you poll.

```bash lineNumbers
curl -s -X GET https://api-m.sandbox.paypal.com/v2/checkout/orders/5O190127TN364715T \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN'
```

The response shows the order `status`. The payment succeeded when the status is `COMPLETED`.

## 6. Notify the buyer [#6-notify-the-buyer]

After `PAYMENT.CAPTURE.COMPLETED`, confirm the payment to the buyer, for example by email, and release the goods or service.

## Troubleshooting [#troubleshooting]

| Response                                                                                        | Cause                                                                             | Fix                                                                                  |
| ----------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| `400 BAD REQUEST` with `MISSING_REQUIRED_PARAMETER` for `/payment_source/scalapay/country_code` | The request has no buyer country code.                                            | Add `country_code` to `payment_source.scalapay`.                                     |
| `422 UNPROCESSABLE ENTITY` with `NOT_ENABLED_FOR_PAYMENT_SOURCE`                                | The seller isn't onboarded for Scalapay.                                          | Complete onboarding for Scalapay. See [Know before you code](#know-before-you-code). |
| `422 UNPROCESSABLE ENTITY` with `PAYMENT_DENIED`                                                | The payment was denied.                                                           | Ask the buyer to choose a different payment method.                                  |
| `422 UNPROCESSABLE ENTITY` because `processing_instruction` is missing                          | The request has no `processing_instruction` for this auto-capture payment method. | Set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`.                |
| Order status stays `PAYER_ACTION_REQUIRED`                                                      | The buyer hasn't approved the payment.                                            | Wait for a webhook event. Don't fulfill the order.                                   |

## Next steps [#next-steps]

* [Test your integration](/api/rest/sandbox/) in the sandbox.
* [Integrate Scalapay using the JavaScript SDK](/scalapay/js-sdk/).

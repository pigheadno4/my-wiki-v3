<!-- Source URL: https://developer.paypal.com/pix-international/orders-v2-api.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Integrate Pix International using the Orders v2 API
description: Create and process a Pix International payment on your server using
  the Orders v2 API.
---

# Integrate Pix International using the Orders v2 API (/pix-international/orders-v2-api)



Use the Orders v2 API to create a Pix International order on your server, redirect the buyer to Pix International for approval, and confirm the payment from webhook events. Use this guide if you build your own checkout page. If you want PayPal to render the Pix International button, use the [JavaScript SDK integration](/pix-international/js-sdk/).

## Know before you code [#know-before-you-code]

* Onboard your sellers for Pix International before they accept payments. Progressive onboarding isn't supported for alternative payment methods. [Start onboarding](https://www.paypal.com/unifiedonboarding/entry?country.x=\&products=PIX_international).
* Get a sandbox access token. See [Get started](/api/rest/) for your client ID and client secret.
* Presentment and processing must use `BRL`.
* The buyer is located in Brazil.
* Pix International captures the payment automatically when the buyer approves the order. Set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`, and don't make a separate capture call.
* [Subscribe to webhooks](/platforms/checkout/apm/reference/subscribe-to-webhooks/) and listen for `PAYMENT.CAPTURE.COMPLETED` and `PAYMENT.CAPTURE.DECLINED`.

The samples in this guide use the sandbox. To go live, replace `api-m.sandbox.paypal.com` with `api-m.paypal.com` and use your live credentials.

## 1. Offer Pix International on the checkout page [#1-offer-pix-international-on-the-checkout-page]

Show Pix International as a payment option on your checkout page. Collect the buyer's full name and country code. You send them in the create order request. For icons, see [Payment method icons](/platforms/checkout/apm/reference/method-icons/).

## 2. Create an order [#2-create-an-order]

Make a `POST` call to the [create order endpoint](/api/orders/v2/orders-create). Set `intent` to `CAPTURE`, set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`, and pass a `payment_source.pix_international` object.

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
          "currency_code": "BRL",
          "value": "100.00"
        }
      }
    ],
    "payment_source": {
      "pix_international": {
        "country_code": "BR",
        "email": "payer@example.com",
        "name": {
          "full_name": "Firstname Lastname"
        },
        "tax_info": {
          "tax_id": "22222222222",
          "tax_id_type": "BR_CPF"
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
    "pix_international": {
      "country_code": "BR",
      "email": "payer@example.com",
      "name": {
        "full_name": "Firstname Lastname"
      },
      "tax_info": {
        "tax_id": "22222222222",
        "tax_id_type": "BR_CPF"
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
      "href": "https://www.sandbox.paypal.com/payment/pix_international?token=1O230127XN364715T",
      "rel": "payer-action",
      "method": "GET"
    }
  ]
}
```

### Request parameters [#request-parameters]

| Field                                                   | Required | Description                                                                               |
| ------------------------------------------------------- | -------- | ----------------------------------------------------------------------------------------- |
| `payment_source.pix_international.country_code`         | Yes      | Two-character ISO 3166-1 country code of the buyer. Use `BR`.                             |
| `payment_source.pix_international.email`                | Yes      | Email address of the buyer. PayPal uses it to send payment instructions and confirmation. |
| `payment_source.pix_international.name.full_name`       | Yes      | Full name of the account holder.                                                          |
| `payment_source.pix_international.tax_info.tax_id`      | Yes      | Tax identification number of the buyer.                                                   |
| `payment_source.pix_international.tax_info.tax_id_type` | Yes      | Type of the tax ID in `tax_id`, such as `BR_CPF`.                                         |
| `payment_source.pix_international.experience_context`   | No       | Settings for the approval flow, such as the authentication methods that you accept.       |

## 3. Redirect the buyer for approval [#3-redirect-the-buyer-for-approval]

Redirect the buyer to the URL in the `payer-action` link from the response. Read the URL from the response. Don't build it yourself.

The buyer authenticates with Pix International and returns to your site. Confirm the payment with webhook events.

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
  "summary": "Payment completed for BRL 100.00",
  "resource": {
    "id": "3C679366HH908993F",
    "status": "COMPLETED",
    "amount": {
      "currency_code": "BRL",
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

| Response                                                                                                 | Cause                                                                             | Fix                                                                                           |
| -------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `400 BAD REQUEST` with `MISSING_REQUIRED_PARAMETER` for `/payment_source/pix_international/country_code` | The request has no buyer country code.                                            | Add `country_code` to `payment_source.pix_international`.                                     |
| `422 UNPROCESSABLE ENTITY` with `NOT_ENABLED_FOR_PAYMENT_SOURCE`                                         | The seller isn't onboarded for Pix International.                                 | Complete onboarding for Pix International. See [Know before you code](#know-before-you-code). |
| `422 UNPROCESSABLE ENTITY` with `PAYMENT_DENIED`                                                         | The payment was denied.                                                           | Ask the buyer to choose a different payment method.                                           |
| `422 UNPROCESSABLE ENTITY` because `processing_instruction` is missing                                   | The request has no `processing_instruction` for this auto-capture payment method. | Set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`.                         |
| Order status stays `PAYER_ACTION_REQUIRED`                                                               | The buyer hasn't approved the payment.                                            | Wait for a webhook event. Don't fulfill the order.                                            |

## Next steps [#next-steps]

* [Test your integration](/api/rest/sandbox/) in the sandbox.
* [Integrate Pix International using the JavaScript SDK](/pix-international/js-sdk/).

<!-- Source URL: https://developer.paypal.com/lithuania-banks/orders-v2-api.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Integrate Lithuania Banks using the Orders v2 API
description: Create and process a Lithuania Banks payment on your server using
  the Orders v2 API.
---

# Integrate Lithuania Banks using the Orders v2 API (/lithuania-banks/orders-v2-api)



Use the Orders v2 API to create a Lithuania Banks order on your server, redirect the buyer to Lithuania Banks for approval, and confirm the payment from webhook events. This guide is for developers who build their own checkout page. If you want PayPal to render the Lithuania Banks button, use the [JavaScript SDK integration](/lithuania-banks/js-sdk/).

## Know before you code [#know-before-you-code]

* Onboard your sellers for Lithuania Banks before they accept payments. Progressive onboarding isn't supported for alternative payment methods. [Start onboarding](https://www.paypal.com/unifiedonboarding/entry?country.x=\&products=lithuania_banks).
* Get a sandbox access token. See [Get started](/api/rest/) for your client ID and client secret.
* Presentment and processing must use `EUR`.
* The buyer is located in Lithuania.
* Lithuania Banks captures the payment automatically when the buyer approves the order. Set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`, and don't make a separate capture call.
* [Subscribe to webhooks](/platforms/checkout/apm/reference/subscribe-to-webhooks/) for the events in [Listen for webhook events](#4-listen-for-webhook-events).

The samples in this guide use the sandbox. To go live, replace `api-m.sandbox.paypal.com` with `api-m.paypal.com` and use your live credentials.

## 1. Offer Lithuania Banks on the checkout page [#1-offer-lithuania-banks-on-the-checkout-page]

Show Lithuania Banks as a payment option on your checkout page. Collect the buyer's full name and country code. You send them in the create order request. For icons, see [Payment method icons](/platforms/checkout/apm/reference/method-icons/).

## 2. Create the order [#2-create-the-order]

Make a `POST` call to the [create order endpoint](/api/orders/v2/orders-create). Set `intent` to `CAPTURE`, set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`, and pass a `payment_source.lithuania_banks` object.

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
      "lithuania_banks": {
        "country_code": "LT",
        "name": {
          "full_name": "Firstname Lastname"
        },
        "experience_context": {
          "return_url": "https://example.com/return",
          "cancel_url": "https://example.com/cancel"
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
    "lithuania_banks": {
      "country_code": "LT",
      "name": {
        "full_name": "Firstname Lastname"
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
      "href": "https://www.sandbox.paypal.com/payment/lithuania_banks?token=1O230127XN364715T",
      "rel": "payer-action",
      "method": "GET"
    }
  ]
}
```

### Request parameters [#request-parameters]

| Field                                                          | Required | Description                                                                                                               |
| -------------------------------------------------------------- | -------- | ------------------------------------------------------------------------------------------------------------------------- |
| `payment_source.lithuania_banks.country_code`                  | Yes      | Two-character ISO 3166-1 country code of the buyer. Use `LT`.                                                             |
| `payment_source.lithuania_banks.name.full_name`                | Yes      | Full name of the account holder.                                                                                          |
| `payment_source.lithuania_banks.experience_context.return_url` | Yes      | The URL where PayPal sends the buyer after they approve the payment. Replace `https://example.com/return` with your page. |
| `payment_source.lithuania_banks.experience_context.cancel_url` | Yes      | The URL where PayPal sends the buyer if they cancel. Replace `https://example.com/cancel` with your page.                 |

## 3. Redirect the buyer for approval [#3-redirect-the-buyer-for-approval]

Redirect the buyer to the URL in the `payer-action` link from the response. Read the URL from the response. Don't build it yourself.

The buyer authenticates with Lithuania Banks and returns to your site at the `return_url`, or at the `cancel_url` if they cancel. Confirm the payment with webhook events.

## 4. Listen for webhook events [#4-listen-for-webhook-events]

The create order call returns only `PAYER_ACTION_REQUIRED`, because the buyer still has to approve the payment with their bank. The buyer can approve the payment after they close your checkout page, so use webhook events for the final status. Subscribe to the events in the following table. Match each event to your order ID. For `PAYMENT.CAPTURE.COMPLETED` and `PAYMENT.CAPTURE.DECLINED`, use `resource.supplementary_data.related_ids.order_id`. For `CHECKOUT.ORDER.DECLINED`, use `resource.id`.

Before processing an event, verify its signature on your server using the [Verify webhook signature API](/api/webhooks/v1#verify-webhook-signature) and the webhook ID registered for your listener. Process events only when verification succeeds, and make fulfillment idempotent so repeated deliveries can't fulfill an order more than once.

| Event                       | Meaning                                                          | Your action                                      |
| --------------------------- | ---------------------------------------------------------------- | ------------------------------------------------ |
| `PAYMENT.CAPTURE.COMPLETED` | The buyer approved and the capture succeeded.                    | Fulfill the order.                               |
| `PAYMENT.CAPTURE.DECLINED`  | The capture failed.                                              | Tell the buyer and offer another payment method. |
| `CHECKOUT.ORDER.DECLINED`   | The order was declined. See `most_recent_errors` in the payload. | Tell the buyer and offer another payment method. |

### Sample response [#sample-response-1]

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

### Sample request [#sample-request-1]

```bash lineNumbers
curl -s -X GET https://api-m.sandbox.paypal.com/v2/checkout/orders/5O190127TN364715T \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN'
```

The response shows the order `status`. An order `COMPLETED` status alone doesn't confirm the payment, because it can also represent a declined payment. Fulfill the order only when `purchase_units[0].payments.captures[0].status` is `COMPLETED` for the expected amount.

## 6. Notify the buyer [#6-notify-the-buyer]

After `PAYMENT.CAPTURE.COMPLETED`, confirm the payment to the buyer, for example by email, and release the goods or service.

## Troubleshooting [#troubleshooting]

| Response                                                                                               | Cause                                                                             | Fix                                                                                         |
| ------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| `400 BAD REQUEST` with `MISSING_REQUIRED_PARAMETER` for `/payment_source/lithuania_banks/country_code` | The request has no buyer country code.                                            | Add `country_code` to `payment_source.lithuania_banks`.                                     |
| `422 UNPROCESSABLE ENTITY` with `NOT_ENABLED_FOR_PAYMENT_SOURCE`                                       | The seller isn't onboarded for Lithuania Banks.                                   | Complete onboarding for Lithuania Banks. See [Know before you code](#know-before-you-code). |
| `422 UNPROCESSABLE ENTITY` with `PAYMENT_DENIED`                                                       | The payment was denied.                                                           | Ask the buyer to choose a different payment method.                                         |
| `422 UNPROCESSABLE ENTITY` because `processing_instruction` is missing                                 | The request has no `processing_instruction` for this auto-capture payment method. | Set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`.                       |
| Order status stays `PAYER_ACTION_REQUIRED`                                                             | The buyer hasn't approved the payment.                                            | Wait for a webhook event. Don't fulfill the order.                                          |

## Next steps [#next-steps]

* [Test your integration](/api/rest/sandbox/) in the sandbox.
* [Integrate Lithuania Banks using the JavaScript SDK](/lithuania-banks/js-sdk/).

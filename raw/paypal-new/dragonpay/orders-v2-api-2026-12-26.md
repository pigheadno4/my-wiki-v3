<!-- Source URL: https://developer.paypal.com/dragonpay/orders-v2-api.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Integrate Dragonpay using the Orders v2 API
description: Create and process a Dragonpay payment on your server using the Orders v2 API.
---

# Integrate Dragonpay using the Orders v2 API (/dragonpay/orders-v2-api)



Use the Orders v2 API to create a Dragonpay order on your server, redirect the buyer to Dragonpay for approval, and confirm the payment from webhook events. This guide is for developers who build their own checkout page. If you want PayPal to render the Dragonpay button, use the [JavaScript SDK integration](/dragonpay/js-sdk/).

## Know before you code [#know-before-you-code]

* Request approval to enable Dragonpay using these links. Replace `SELLER-COUNTRY` with the seller's country code:
  * Sandbox: [https://www.sandbox.paypal.com/bizsignup/entry?product=dragonpay\&capabilities=DRAGONPAY\&country.x=SELLER-COUNTRY](https://www.sandbox.paypal.com/bizsignup/entry?product=dragonpay\&capabilities=DRAGONPAY\&country.x=SELLER-COUNTRY)
  * Live: [https://www.paypal.com/bizsignup/add-product?product=dragonpay\&capabilities=DRAGONPAY\&country.x=SELLER-COUNTRY](https://www.paypal.com/bizsignup/add-product?product=dragonpay\&capabilities=DRAGONPAY\&country.x=SELLER-COUNTRY)
* Partners: Onboard your sellers [before they accept payments](/platforms/seller-onboarding/before-payment/). PayPal doesn't support Progressive Onboarding for alternative payment methods.
* Get a sandbox access token. See [Get started](/api/rest/) for your client ID and client secret.
* Presentment and processing must use `PHP`, and the buyer must be in the Philippines (`PH`).
* Dragonpay captures the payment automatically when the buyer approves the order. Set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`, and don't make a separate capture call.
* [Subscribe to webhooks](/platforms/checkout/apm/reference/subscribe-to-webhooks/) and listen for the events in [Listen for webhook events](#4-listen-for-webhook-events).

The samples in this guide use the sandbox. To go live, replace `api-m.sandbox.paypal.com` with `api-m.paypal.com` and use your live credentials.

## 1. Offer Dragonpay on the checkout page [#1-offer-dragonpay-on-the-checkout-page]

Show Dragonpay as a payment option on your checkout page. Collect the buyer's full name, email address, phone number, and country code. You send them in the create order request. For icons, see [Payment method icons](/platforms/checkout/apm/reference/method-icons/).

## 2. Create the order [#2-create-the-order]

Make a `POST` call to the [create order endpoint](/api/orders/v2/orders-create). Set `intent` to `CAPTURE`, set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`, and pass a `payment_source.dragonpay` object.

### Sample request [#sample-request]

```bash lineNumbers
curl -s -X POST https://api-m.sandbox.paypal.com/v2/checkout/orders \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN' \
  -H 'PayPal-Request-Id: REQUEST-ID' \
  -H 'Prefer: return=representation' \
  -d '{
    "intent": "CAPTURE",
    "processing_instruction": "ORDER_COMPLETE_ON_PAYMENT_APPROVAL",
    "purchase_units": [
      {
        "reference_id": "d9f80740-38f0-11e8-b467-0ed5f89f718b",
        "amount": {
          "currency_code": "PHP",
          "value": "100.00"
        }
      }
    ],
    "payment_source": {
      "dragonpay": {
        "country_code": "PH",
        "email": "buyer@example.com",
        "name": {
          "full_name": "John Doe"
        },
        "phone": {
          "country_code": "63",
          "national_number": "5550100"
        }
      }
    }
  }'
```

### Sample response [#sample-response]

A successful call returns `201 Created` for a new order, or `200 OK` when you retry with the same `PayPal-Request-Id`. Both return the status `PAYER_ACTION_REQUIRED`. The buyer hasn't approved the payment yet. Save the `id` to match webhook events later.

```json lineNumbers
{
  "id": "5O190127TN364715T",
  "status": "PAYER_ACTION_REQUIRED",
  "payment_source": {
    "dragonpay": {
      "country_code": "PH",
      "email": "buyer@example.com",
      "name": {
        "full_name": "John Doe"
      },
      "phone": {
        "country_code": "63",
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
      "href": "https://www.sandbox.paypal.com/payment/dragonpay?token=1O230127XN364715T",
      "rel": "payer-action",
      "method": "GET"
    }
  ]
}
```

### Request parameters [#request-parameters]

| Field                                                                | Required | Description                                                                                  |
| -------------------------------------------------------------------- | -------- | -------------------------------------------------------------------------------------------- |
| `payment_source.dragonpay.country_code`                              | Yes      | Two-character ISO 3166-1 country code of the buyer. Use `PH`.                                |
| `payment_source.dragonpay.email`                                     | Yes      | Email address of the buyer. Dragonpay uses it to send payment instructions and confirmation. |
| `payment_source.dragonpay.name.full_name`                            | Yes      | Full name of the account holder, as a single string.                                         |
| `payment_source.dragonpay.phone.country_code`                        | No       | Country calling code of the phone number, without the leading `+`, such as `63`.             |
| `payment_source.dragonpay.phone.national_number`                     | Yes      | Phone number of the buyer, without the country calling code.                                 |
| `payment_source.dragonpay.experience_context.authentication_methods` | No       | Approval flows that you accept, such as `REDIRECT` or `SCAN_CODE`.                           |

## 3. Redirect the buyer for approval [#3-redirect-the-buyer-for-approval]

Redirect the buyer to the URL in the `payer-action` link from the response. Read the URL from the response. Don't build it yourself.

The buyer completes the payment with Dragonpay and returns to your site. Confirm the payment with webhook events.

## 4. Listen for webhook events [#4-listen-for-webhook-events]

The buyer can approve the payment after they close your checkout page, so use webhook events for the final status. Verify the webhook signature on your server before you process an event, and ignore events that fail verification. See [Verify webhook signatures](/api/webhooks/v1#verify-webhook-signature). Make fulfillment idempotent so a redelivered event can't fulfill an order twice.

Match each event to your order ID. For `PAYMENT.CAPTURE.COMPLETED` and `PAYMENT.CAPTURE.DECLINED`, use `resource.supplementary_data.related_ids.order_id`. For `CHECKOUT.ORDER.DECLINED`, use `resource.id`.

| Event                       | Meaning                                                          | Your action                                      |
| --------------------------- | ---------------------------------------------------------------- | ------------------------------------------------ |
| `PAYMENT.CAPTURE.COMPLETED` | The buyer approved and the capture succeeded.                    | Fulfill the order.                               |
| `PAYMENT.CAPTURE.DECLINED`  | The capture failed.                                              | Tell the buyer and offer another payment method. |
| `CHECKOUT.ORDER.DECLINED`   | The order was declined. See `most_recent_errors` in the payload. | Tell the buyer and offer another payment method. |

### Sample response [#sample-response-1]

This is the `PAYMENT.CAPTURE.COMPLETED` webhook payload.

```json lineNumbers
{
  "id": "WH-PCC34013XN258845Y-6UL874594M331671A",
  "event_type": "PAYMENT.CAPTURE.COMPLETED",
  "resource_type": "capture",
  "resource_version": "2.0",
  "summary": "Payment completed for PHP 100.00",
  "resource": {
    "id": "3C679366HH908993F",
    "status": "COMPLETED",
    "amount": {
      "currency_code": "PHP",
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

| Response                                                                                         | Cause                                                                             | Fix                                                                                                                            |
| ------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| `400 BAD REQUEST` with `MISSING_REQUIRED_PARAMETER` for `/payment_source/dragonpay/country_code` | The request has no buyer country code.                                            | Add `country_code` to `payment_source.dragonpay`. Also check that the request includes `email`, `name.full_name`, and `phone`. |
| `422 UNPROCESSABLE ENTITY` with `NOT_ENABLED_FOR_PAYMENT_SOURCE`                                 | The seller isn't onboarded for Dragonpay.                                         | Complete onboarding for Dragonpay. See [Know before you code](#know-before-you-code).                                          |
| `422 UNPROCESSABLE ENTITY` with `PAYMENT_DENIED`                                                 | The payment was denied.                                                           | Ask the buyer to choose a different payment method.                                                                            |
| `422 UNPROCESSABLE ENTITY` because `processing_instruction` is missing                           | The request has no `processing_instruction` for this auto-capture payment method. | Set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`.                                                          |
| Order status stays `PAYER_ACTION_REQUIRED`                                                       | The buyer hasn't approved the payment.                                            | Wait for a webhook event. Don't fulfill the order.                                                                             |

## Next steps [#next-steps]

* [Test your integration](/api/rest/sandbox/) in the sandbox.
* [Integrate Dragonpay using the JavaScript SDK](/dragonpay/js-sdk/).

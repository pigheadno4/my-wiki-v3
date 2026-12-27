<!-- Source URL: https://developer.paypal.com/latvia-banks/orders-v2-api.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Integrate Latvia Banks using the Orders v2 API
description: Process Latvia Banks payments from your own checkout page with
  server-side calls and webhook events.
---

# Integrate Latvia Banks using the Orders v2 API (/latvia-banks/orders-v2-api)



Create a Latvia Banks order on your server and send the buyer to Latvia Banks for approval.

This guide is for developers who build their own checkout page. Use the Orders v2 API to create a Latvia Banks order on your server, redirect the buyer to Latvia Banks for approval, and confirm the payment from webhook events. If you want PayPal to render the Latvia Banks button, use the [JavaScript SDK integration](/latvia-banks/js-sdk/).

## Know before you code [#know-before-you-code]

* Request approval to enable Latvia Banks using these links. Replace `SELLER-COUNTRY` with the seller's country code:
  * Sandbox: [https://www.sandbox.paypal.com/bizsignup/entry?product=latvia\_banks\&capabilities=LATVIA\_BANKS\&country.x=SELLER-COUNTRY](https://www.sandbox.paypal.com/bizsignup/entry?product=latvia_banks\&capabilities=LATVIA_BANKS\&country.x=SELLER-COUNTRY)
  * Live: [https://www.paypal.com/bizsignup/add-product?product=latvia\_banks\&capabilities=LATVIA\_BANKS\&country.x=SELLER-COUNTRY](https://www.paypal.com/bizsignup/add-product?product=latvia_banks\&capabilities=LATVIA_BANKS\&country.x=SELLER-COUNTRY)
* Partners: Onboard your sellers [before they accept payments](/platforms/seller-onboarding/before-payment/). PayPal doesn't support Progressive Onboarding for alternative payment methods.
* Get a sandbox access token. See [Get started](/api/rest/) for your client ID and client secret.
* Presentment and processing must use `EUR`.
* The buyer is located in Latvia.
* PayPal captures the payment automatically when the buyer approves the order. Set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`, and don't make a separate capture call.
* [Subscribe to webhooks](/platforms/checkout/apm/reference/subscribe-to-webhooks/) for the events in [Listen for webhook events](#4-listen-for-webhook-events).

The samples in this guide use the sandbox. To go live, replace `api-m.sandbox.paypal.com` with `api-m.paypal.com` and use your live credentials.

## 1. Offer Latvia Banks on the checkout page [#1-offer-latvia-banks-on-the-checkout-page]

Show Latvia Banks as a payment option on your checkout page. Collect the buyer's full name and country code. You use them to create the order. For icons, see [Payment method icons](/platforms/checkout/apm/reference/method-icons/).

## 2. Create the order [#2-create-the-order]

Call the [create order endpoint](/api/orders/v2/orders-create) with `POST`. Set `intent` to `CAPTURE`, set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`, and pass a `payment_source.latvia_banks` object.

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
      "latvia_banks": {
        "country_code": "LV",
        "name": {
          "full_name": "Firstname Lastname"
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
    "latvia_banks": {
      "country_code": "LV",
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
      "href": "https://www.sandbox.paypal.com/payment/latvia_banks?token=1O230127XN364715T",
      "rel": "payer-action",
      "method": "GET"
    }
  ]
}
```

### Request parameters [#request-parameters]

| Field                                            | Required | Description                                                                         |
| ------------------------------------------------ | -------- | ----------------------------------------------------------------------------------- |
| `payment_source.latvia_banks.country_code`       | Yes      | Two-character ISO 3166-1 country code of the buyer. Use `LV`.                       |
| `payment_source.latvia_banks.name.full_name`     | Yes      | Full name of the account holder.                                                    |
| `payment_source.latvia_banks.experience_context` | No       | Settings for the approval flow, such as the authentication methods that you accept. |

## 3. Redirect the buyer for approval [#3-redirect-the-buyer-for-approval]

Redirect the buyer to the `href` value of the `payer-action` link in the create order response. Don't build this URL yourself.

The buyer authenticates with Latvia Banks and returns to your site. Confirm the payment with webhook events.

## 4. Listen for webhook events [#4-listen-for-webhook-events]

The create order call returns only `PAYER_ACTION_REQUIRED` because the buyer still has to approve the payment with Latvia Banks. The buyer can approve the payment after they close your checkout page, so use webhook events for the final status. Subscribe to the events in the following table. Match each event to your order ID. For `PAYMENT.CAPTURE.COMPLETED` and `PAYMENT.CAPTURE.DECLINED`, use `resource.supplementary_data.related_ids.order_id`. For `CHECKOUT.ORDER.DECLINED`, use `resource.id`.

Before processing an event, verify its signature on your server using the [Verify webhook signature API](/api/webhooks/v1#verify-webhook-signature) and the webhook ID registered for your listener. Process events only when verification succeeds, and make fulfillment idempotent so repeated deliveries can't fulfill an order more than once.

| Event                       | Meaning                                                          | Your action                                      |
| --------------------------- | ---------------------------------------------------------------- | ------------------------------------------------ |
| `CHECKOUT.ORDER.DECLINED`   | The order was declined. See `most_recent_errors` in the payload. | Tell the buyer and offer another payment method. |
| `PAYMENT.CAPTURE.COMPLETED` | The buyer approved and the capture succeeded.                    | Fulfill the order.                               |
| `PAYMENT.CAPTURE.DECLINED`  | The capture failed.                                              | Tell the buyer and offer another payment method. |

### Sample webhook event [#sample-webhook-event]

The following webhook payload shows a `PAYMENT.CAPTURE.COMPLETED` event.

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

If a webhook event is missing or late, send a `GET` call to the [show order details](/api/orders/v2/orders-get) endpoint to check the order status. Use webhook events as your primary way to get order status updates, and follow the API rate limits if you poll.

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

| Response                                                                                            | Cause                                                                             | Fix                                                                                                      |
| --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| `400 BAD REQUEST` with `MISSING_REQUIRED_PARAMETER` for `/payment_source/latvia_banks/country_code` | The request has no buyer country code.                                            | Add `country_code` to `payment_source.latvia_banks`.                                                     |
| `422 UNPROCESSABLE ENTITY` with `NOT_ENABLED_FOR_PAYMENT_SOURCE`                                    | The seller isn't onboarded for Latvia Banks.                                      | Have the seller complete onboarding for Latvia Banks. See [Know before you code](#know-before-you-code). |
| `422 UNPROCESSABLE ENTITY` with `PAYMENT_DENIED`                                                    | The payment was denied.                                                           | Ask the buyer to choose a different payment method.                                                      |
| `422 UNPROCESSABLE ENTITY` because `processing_instruction` is missing                              | The request has no `processing_instruction` for this auto-capture payment method. | Set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`.                                    |
| Order status stays `PAYER_ACTION_REQUIRED`                                                          | The buyer hasn't approved the payment.                                            | Wait for a webhook event. Don't fulfill the order.                                                       |

## Next steps [#next-steps]

* [Test your integration](/api/rest/sandbox/) in the sandbox.
* [Integrate Latvia Banks using the JavaScript SDK](/latvia-banks/js-sdk/).

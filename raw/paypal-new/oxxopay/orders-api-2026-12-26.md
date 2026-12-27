<!-- Source URL: https://developer.paypal.com/oxxopay/orders-api.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Integrate OxxoPay using the Orders v2 API
description: Create an OxxoPay order, send the payer to the voucher, and confirm
  the cash payment by webhook using the Orders v2 API.
---

# Integrate OxxoPay using the Orders v2 API (/oxxopay/orders-api)



Use this guide to accept an OxxoPay payment from your server with the [Orders v2 API](/api/orders/v2/). You create an order, send the payer to a barcode voucher, and confirm the capture by webhook after the payer pays in cash.

Use this guide when you build the integration on your server and control the checkout page. To render the OxxoPay button and payment fields in the browser, see [Integrate OxxoPay using the JavaScript SDK](/oxxopay/js-sdk). This guide doesn't cover refunds.

## Know before you code [#know-before-you-code]

> **note** Contact your account manager before you start. OxxoPay requires a conversation before you integrate.

* Onboard the seller for OxxoPay before they accept payments. Use `https://www.paypal.com/unifiedonboarding/entry?country.x=COUNTRY-CODE&products=OXXO_PAY`, and replace `COUNTRY-CODE` with the seller's country code. Progressive onboarding isn't supported for alternative payment methods.
* For partners: Onboard your sellers [before they accept payments](/platforms/seller-onboarding/before-payment).
* Complete the steps in [Get started](/api/rest/) to get your sandbox client ID, client secret, and business account credentials from the Developer Dashboard.
* Get an [access token](/api/rest/authentication) for the sandbox.
* Use `MXN` for the order, with an amount from 1.00 to 10,000.00. The payer must be in Mexico (`MX`).
* Use one `purchase_units` entry. OxxoPay rejects orders with more than one.
* Run a server that can receive webhooks. [Subscribe to webhooks](/api/webhooks) for `PAYMENT.CAPTURE.COMPLETED` and `PAYMENT.CAPTURE.DECLINED`.
* Collect the payer's full name and email address on your checkout page. PayPal sends the voucher to this email address.

> **Warning:** The payer doesn't return to your site after they view the voucher, and they can pay up to 5 days later. Don't fulfill the order until you receive the `PAYMENT.CAPTURE.COMPLETED` webhook.

## 1. Offer OxxoPay on the checkout page [#1-offer-oxxopay-on-the-checkout-page]

Add an OxxoPay button or option to your checkout page so that payers in Mexico can select it as a payment method. Collect the payer's full name and email address, which are required to generate the voucher.

## 2. Create an order [#2-create-an-order]

Make a `POST` call to the [Create order endpoint](/api/orders/v2/orders-create). Set `intent` to `CAPTURE`, set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`, and pass a `payment_source.oxxo` object. The key is `oxxo`, not `oxxopay`.

### Code sample [#code-sample]

```bash lineNumbers
curl -X POST https://api-m.sandbox.paypal.com/v2/checkout/orders \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN' \
  -H 'PayPal-Request-Id: REQUEST-ID' \
  -d '{
    "intent": "CAPTURE",
    "processing_instruction": "ORDER_COMPLETE_ON_PAYMENT_APPROVAL",
    "payment_source": {
      "oxxo": {
        "country_code": "MX",
        "name": "Firstname Lastname",
        "email": "payer@example.com"
      }
    },
    "purchase_units": [
      {
        "reference_id": "default",
        "amount": {
          "currency_code": "MXN",
          "value": "500.00"
        }
      }
    ]
  }'
```

### Modify the code [#modify-the-code]

After you copy the sample, replace the following values:

* `ACCESS-TOKEN`: Your sandbox access token.
* `REQUEST-ID`: A unique ID that you generate for each order. The `PayPal-Request-Id` header prevents duplicate orders if the call is interrupted. For details, see [API idempotency](/reference/guidelines/idempotency/).
* `payment_source.oxxo`: The payer's details in the following table.
* `purchase_units`: The order `amount`. Use `MXN` for `currency_code`, with a value from 1.00 to 10,000.00.

| Field          | Required | Description                                                                                                                                                                |
| -------------- | -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `country_code` | Yes      | The payer's two-letter country code. Use `MX`.                                                                                                                             |
| `name`         | Yes      | The payer's full name.                                                                                                                                                     |
| `email`        | Yes      | The payer's email address. PayPal sends the voucher to this address.                                                                                                       |
| `expiry_date`  | No       | The last day that the payer can pay the voucher, in `YYYY-MM-DD` format. The default is 5 days. A value outside the allowed range returns the `INVALID_EXPIRY_DATE` error. |

### Sample response [#sample-response]

A successful call returns `201 Created` and the `PAYER_ACTION_REQUIRED` status. If you retry a call with the same `PayPal-Request-Id`, PayPal returns `200 OK` with the original order. Save the order `id` and the `payer-action` link.

```json lineNumbers
{
  "id": "5O190127TN364715T",
  "status": "PAYER_ACTION_REQUIRED",
  "payment_source": {
    "oxxo": {
      "country_code": "MX",
      "name": "Firstname Lastname",
      "email": "payer@example.com",
      "expiry_date": "2026-12-15"
    }
  },
  "links": [
    {
      "href": "https://api-m.sandbox.paypal.com/v2/checkout/orders/5O190127TN364715T",
      "rel": "self",
      "method": "GET"
    },
    {
      "href": "https://www.sandbox.paypal.com/payment/oxxo?token=1O230127XN364715T",
      "rel": "payer-action",
      "method": "GET"
    }
  ]
}
```

## 3. Redirect the buyer for approval [#3-redirect-the-buyer-for-approval]

Redirect the payer to the `payer-action` link from the response. Read the URL from the response instead of building it yourself.

```text
https://www.paypal.com/payment/oxxo?token=1O230127XN364715T
```

The link opens the OxxoPay page, which shows a CODE128 barcode voucher. PayPal also sends the voucher to the payer's email address. The payer takes the voucher to any OXXO store and pays in cash. The payer doesn't return to your site, so show the payer a confirmation page before the redirect that explains how to pay.

## 4. Confirm the payment by webhook [#4-confirm-the-payment-by-webhook]

Webhooks are the only reliable status signal for OxxoPay. Match `resource.supplementary_data.related_ids.order_id` to your order ID.

Before processing an event, verify its signature on your server using the [Verify webhook signature API](/api/webhooks/v1#verify-webhook-signature) and the webhook ID registered for your listener. Process events only when verification succeeds, and make fulfillment idempotent so repeated deliveries cannot fulfill an order more than once.

| Event                       | What it means                                                           | What to do                                                   |
| --------------------------- | ----------------------------------------------------------------------- | ------------------------------------------------------------ |
| `PAYMENT.CAPTURE.COMPLETED` | The payer paid the voucher at an OXXO store, and the capture succeeded. | Fulfill the order.                                           |
| `PAYMENT.CAPTURE.DECLINED`  | The capture failed. The capture has the `DECLINED` status.              | Don't fulfill the order. Ask the payer to start a new order. |
| `CHECKOUT.ORDER.DECLINED`   | The order was declined.                                                 | see `most_recent_errors`.                                    |

### Sample response [#sample-response-1]

This is the `PAYMENT.CAPTURE.COMPLETED` webhook payload for a paid voucher:

```json lineNumbers
{
  "id": "WH-PCC34013XN258845Y-6UL874594M331671A",
  "event_type": "PAYMENT.CAPTURE.COMPLETED",
  "resource_type": "capture",
  "resource_version": "2.0",
  "summary": "Payment completed for MXN 500.00",
  "resource": {
    "id": "3C679366HH908993F",
    "status": "COMPLETED",
    "amount": {
      "currency_code": "MXN",
      "value": "500.00"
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

Optional: If a webhook is missed or delayed, make a `GET` call to the [Show order details endpoint](/api/orders/v2/orders-get) to check the order status. Use polling only as a fallback, and stay within the API rate limits.

```bash lineNumbers
curl -v -X GET https://api-m.sandbox.paypal.com/v2/checkout/orders/ORDER-ID \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN'
```

Replace `ORDER-ID` with the order `id` from step 2. Check `purchase_units[].payments.captures[].status`, not just the order status: an order can be `COMPLETED` while its capture is still `PENDING`. Fulfill only after confirming that the capture is `COMPLETED`.

## 6. Notify the payer [#6-notify-the-payer]

After you receive the `PAYMENT.CAPTURE.COMPLETED` webhook, confirm the payment to the payer, for example by email, and release the goods or service.

## Troubleshoot errors [#troubleshoot-errors]

| Response                   | Issue                                                        | Cause                                                                            | Fix                                                                              |
| -------------------------- | ------------------------------------------------------------ | -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| `400 Bad Request`          | `MISSING_REQUIRED_PARAMETER` on `/payment_source/oxxo/email` | The request has no `email`.                                                      | Add the payer's email address. `country_code` and `name` are also required.      |
| `422 Unprocessable Entity` | `MULTIPLE_PURCHASE_UNITS_NOT_SUPPORTED_FOR_PAYMENT_SOURCE`   | The order has more than one `purchase_units` entry.                              | Send one purchase unit.                                                          |
| `422 Unprocessable Entity` | `NOT_ENABLED_FOR_PAYMENT_SOURCE` on `/payment_source/oxxo`   | The seller isn't onboarded for OxxoPay.                                          | Onboard the seller with the link in **Know before you code**, and try again.     |
| `422 Unprocessable Entity` | `INVALID_EXPIRY_DATE`                                        | The `expiry_date` is outside the allowed range.                                  | Use a date within 5 days of the order, or omit `expiry_date` to use the default. |
| `422 Unprocessable Entity` | Missing `processing_instruction`                             | OxxoPay is an auto-capture payment method and requires `processing_instruction`. | Set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`.            |

## What's next [#whats-next]

* [OxxoPay overview](/oxxopay): Learn how an OxxoPay order moves from checkout to capture.
* [Integrate OxxoPay using the JavaScript SDK](/oxxopay/js-sdk): Render the OxxoPay button and payment fields in your checkout page.
* [Orders v2 API reference](/api/orders/v2/): Review the full request and response schema.

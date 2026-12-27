<!-- Source URL: https://developer.paypal.com/verkkopankki/orders-api.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Integrate Verkkopankki using the Orders v2 API
description: Create a Verkkopankki order, redirect the payer for approval, and
  confirm the payment by webhook using the Orders v2 API.
---

# Integrate Verkkopankki using the Orders v2 API (/verkkopankki/orders-api)



Accept a Verkkopankki payment from your server with the [Orders v2 API](/api/orders/v2/). You create an order, redirect the payer to Verkkopankki to approve it, and confirm the capture by webhook.

Use this guide when you build the integration on your server and control the checkout page. To render the Verkkopankki button and payment field in the browser, see [Integrate Verkkopankki using the JavaScript SDK](/verkkopankki/js-sdk).

## Know before you code [#know-before-you-code]

* Onboard the seller for Verkkopankki before they accept payments. Use `https://www.paypal.com/unifiedonboarding/entry?country.x=COUNTRY-CODE&products=VERKKOPANKKI`, and replace `COUNTRY-CODE` with the seller's country code. Progressive onboarding isn't supported for alternative payment methods.
* For partners: Onboard your sellers [before they accept payments](/platforms/seller-onboarding/before-payment).
* Complete the steps in [Get started](/api/rest/) to get your sandbox client ID, client secret, and business account credentials from the Developer Dashboard.
* Get an [access token](/api/rest/authentication) for the sandbox.
* Use `EUR` for the order. The payer must be in Finland (`FI`).
* Collect the payer's full name and email address on your checkout page.
* Run a server that can receive webhooks. [Subscribe to webhooks](/api/webhooks) for the events in [Confirm the payment by webhook](#4-confirm-the-payment-by-webhook).

## 1. Offer Verkkopankki on the checkout page [#1-offer-verkkopankki-on-the-checkout-page]

Show Verkkopankki as a payment option at checkout. Collect the payer's full name and email address, and send them in the create order request.

## 2. Create an order [#2-create-an-order]

Call `POST` on the [Create order endpoint](/api/orders/v2/orders-create). Set `intent` to `CAPTURE`, set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`, and pass a `payment_source.verkkopankki` object.

### Sample request [#sample-request]

```bash lineNumbers
curl -X POST https://api-m.sandbox.paypal.com/v2/checkout/orders \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN' \
  -H 'PayPal-Request-Id: REQUEST-ID' \
  -d '{
    "intent": "CAPTURE",
    "processing_instruction": "ORDER_COMPLETE_ON_PAYMENT_APPROVAL",
    "payment_source": {
      "verkkopankki": {
        "country_code": "FI",
        "email": "buyer@example.com",
        "name": "John Doe"
      }
    },
    "purchase_units": [
      {
        "reference_id": "d9f80740-38f0-11e8-b467-0ed5f89f718b",
        "amount": {
          "currency_code": "EUR",
          "value": "100.00"
        }
      }
    ]
  }'
```

### Modify the code [#modify-the-code]

After you copy the sample, replace the following values:

* `ACCESS-TOKEN`: Your sandbox access token.
* `REQUEST-ID`: A unique ID that you generate for each order. The `PayPal-Request-Id` header prevents duplicate orders if the call is interrupted. For details, see [API idempotency](/reference/guidelines/idempotency/).
* `payment_source.verkkopankki`: The payer's details.
* `purchase_units`: The order `amount`. Use `EUR` for `currency_code`.

The `payment_source.verkkopankki` object has the following fields:

| Field          | Required | Description                                                                              |
| -------------- | -------- | ---------------------------------------------------------------------------------------- |
| `country_code` | Yes      | The payer's two-letter country code. Use `FI`.                                           |
| `email`        | Yes      | The payer's email address. PayPal uses it to send payment instructions and confirmation. |
| `name`         | Yes      | The full name of the account holder.                                                     |

### Sample response [#sample-response]

A successful call returns `200 OK` and the `PAYER_ACTION_REQUIRED` status. Save the order `id` and the `payer-action` link.

```json lineNumbers
{
  "id": "5O190127TN364715T",
  "status": "PAYER_ACTION_REQUIRED",
  "payment_source": {
    "verkkopankki": {
      "country_code": "FI",
      "email": "buyer@example.com",
      "name": "John Doe"
    }
  },
  "links": [
    {
      "href": "https://api-m.sandbox.paypal.com/v2/checkout/orders/5O190127TN364715T",
      "rel": "self",
      "method": "GET"
    },
    {
      "href": "https://www.sandbox.paypal.com/payment/verkkopankki?token=1O230127XN364715T",
      "rel": "payer-action",
      "method": "GET"
    }
  ]
}
```

## 3. Redirect the payer for approval [#3-redirect-the-payer-for-approval]

Redirect the payer to the `payer-action` link from the response. Read the URL from the response instead of building it yourself.

The payer approves the payment with Verkkopankki and returns to your site. PayPal captures the payment when the payer approves it. Treat the return to your site as a hint only, because the webhook is the authoritative result.

## 4. Confirm the payment by webhook [#4-confirm-the-payment-by-webhook]

The create order call returns only `PAYER_ACTION_REQUIRED`, because the payer still has to approve the payment with Verkkopankki. The payer can approve the payment after they close your checkout page, so use webhooks for the final status. Subscribe to `PAYMENT.CAPTURE.COMPLETED` and `PAYMENT.CAPTURE.DECLINED`. Match `resource.supplementary_data.related_ids.order_id` to your order ID.

Before processing an event, verify its signature on your server using the [Verify webhook signature API](/api/webhooks/v1#verify-webhook-signature) and the webhook ID registered for your listener. Process events only when verification succeeds, and make fulfillment idempotent so repeated deliveries can't fulfill an order more than once.

| Event                       | What it means                                              | What to do                                                                         |
| --------------------------- | ---------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| `PAYMENT.CAPTURE.COMPLETED` | The payer approved the payment, and the capture succeeded. | Fulfill the order.                                                                 |
| `PAYMENT.CAPTURE.DECLINED`  | The capture failed. The capture has the `DECLINED` status. | Don't fulfill the order. Ask the payer to try again or use another payment method. |

### Sample response [#sample-response-1]

This is the `PAYMENT.CAPTURE.COMPLETED` webhook payload for a successful payment:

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

Optional: If a webhook is missed or delayed, call `GET` on the [Show order details endpoint](/api/orders/v2/orders-get) to check the order status. Use polling only as a fallback, and stay within the API rate limits.

```bash lineNumbers
curl -v -X GET https://api-m.sandbox.paypal.com/v2/checkout/orders/ORDER-ID \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN'
```

Replace `ORDER-ID` with the order `id` from step 2. A completed payment returns the `COMPLETED` order status.

## 6. Notify the payer [#6-notify-the-payer]

After you receive the `PAYMENT.CAPTURE.COMPLETED` webhook, confirm the payment to the payer, for example by email, and release the goods or service.

## 7. Troubleshoot errors [#7-troubleshoot-errors]

| Response                   | Issue                                                                       | Cause                                                                                 | Fix                                                                                               |
| -------------------------- | --------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| `400 Bad Request`          | `MISSING_REQUIRED_PARAMETER` on `/payment_source/verkkopankki/country_code` | The request has no `country_code`.                                                    | Add `country_code` with the value `FI`.                                                           |
| `422 Unprocessable Entity` | `NOT_ENABLED_FOR_PAYMENT_SOURCE` on `/payment_source/verkkopankki`          | The seller isn't onboarded for Verkkopankki.                                          | Onboard the seller with the link in [Know before you code](#know-before-you-code), and try again. |
| `422 Unprocessable Entity` | `PAYMENT_DENIED`                                                            | The payer's bank denied the payment.                                                  | Ask the payer to try again or use another payment method.                                         |
| `422 Unprocessable Entity` | Missing `processing_instruction`                                            | Verkkopankki is an auto-capture payment method and requires `processing_instruction`. | Set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`.                             |

## Next steps [#next-steps]

* [Test your integration](/api/rest/sandbox): Run the integration in the PayPal sandbox before you go live.
* [Go live](/api/rest/production): Move your integration from the sandbox to the live environment.

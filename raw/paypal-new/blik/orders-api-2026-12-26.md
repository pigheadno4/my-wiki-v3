<!-- Source URL: https://developer.paypal.com/blik/orders-api.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Integrate BLIK using the Orders v2 API
description: Create a BLIK order, redirect the payer for approval, and confirm
  the payment by webhook using the Orders v2 API.
---

# Integrate BLIK using the Orders v2 API (/blik/orders-api)



Accept a BLIK payment from your server with the [Orders v2 API](/api/orders/v2/). You create an order, redirect the payer to BLIK to approve it, and confirm the capture by webhook.

This guide fits best when you build the integration on your server and control the checkout page. If you prefer to render the BLIK button and payment field in the browser, see [Integrate BLIK using the JavaScript SDK](/blik/js-sdk). It doesn't cover refunds.

## Know before you code [#know-before-you-code]

* Onboard the seller for BLIK before they accept payments. Use `https://www.paypal.com/bizsignup/add-product?product=blik&capabilities=BLIK`. Progressive onboarding isn't supported for alternative payment methods.
* For partners: Onboard your sellers [before they accept payments](/platforms/seller-onboarding/before-payment).
* Complete the steps in [Get started](/api/rest/) to get your sandbox client ID, client secret, and business account credentials from the Developer Dashboard.
* Get an [access token](/api/rest/authentication) for the sandbox.
* Use `PLN` for the order. The payer must be in Poland (`PL`).

## 1. Offer BLIK on the checkout page [#1-offer-blik-on-the-checkout-page]

Present BLIK as a payment option at checkout. Collect the payer's full name, and send it in the create-order request.

## 2. Create an order [#2-create-an-order]

Make a `POST` call to the [Create order endpoint](/api/orders/v2/orders-create). Set `intent` to `CAPTURE`, set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`, and pass a `payment_source.blik` object.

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
      "blik": {
        "country_code": "PL",
        "name": "Firstname Lastname",
        "experience_context": {
          "return_url": "https://example.com/returnUrl",
          "cancel_url": "https://example.com/cancelUrl"
        }
      }
    },
    "purchase_units": [
      {
        "reference_id": "default",
        "amount": {
          "currency_code": "PLN",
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
* `payment_source.blik`: The payer's details in the following table.
* `purchase_units`: The order `amount`. Use `PLN` for `currency_code`.

## 3. Send the create-order request [#3-send-the-create-order-request]

| Field                                    | Required | Description                                           |
| ---------------------------------------- | -------- | ----------------------------------------------------- |
| `country_code`                           | Yes      | The payer's two-letter country code. Use `PL`.        |
| `name`                                   | Yes      | The full name of the account holder.                  |
| `experience_context/consumer_ip`         | No       | The payer's IP address, used for risk checks.         |
| `experience_context/consumer_user_agent` | No       | The payer's browser user agent, used for risk checks. |

### Sample response [#sample-response]

A successful call returns the `PAYER_ACTION_REQUIRED` status. Save the order `id` and the `payer-action` link.

```json lineNumbers
{
  "id": "5O190127TN364715T",
  "status": "PAYER_ACTION_REQUIRED",
  "payment_source": {
    "blik": {
      "country_code": "PL",
      "name": "Firstname Lastname"
    }
  },
  "links": [
    {
      "href": "https://api-m.sandbox.paypal.com/v2/checkout/orders/5O190127TN364715T",
      "rel": "self",
      "method": "GET"
    },
    {
      "href": "https://www.sandbox.paypal.com/payment/blik?token=1O230127XN364715T",
      "rel": "payer-action",
      "method": "GET"
    }
  ]
}
```

## 4. Redirect the payer for approval [#4-redirect-the-payer-for-approval]

Redirect the payer to the `payer-action` link from the response. Read the URL from the response instead of building it yourself.

The payer authenticates and approves the payment in BLIK and returns to your site. PayPal captures the payment when the payer approves it. Treat the return to your site as a hint only, because the webhook is the authoritative result.

## 5. Confirm the payment by webhook [#5-confirm-the-payment-by-webhook]

The payer can approve in BLIK after they close your checkout page, so use webhooks for the final status. [Subscribe to webhooks](/api/webhooks) for `PAYMENT.CAPTURE.COMPLETED` and `PAYMENT.CAPTURE.DECLINED`, and match `resource.supplementary_data.related_ids.order_id` to your order ID.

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
  "summary": "Payment completed for PLN 100.00",
  "resource": {
    "id": "3C679366HH908993F",
    "status": "COMPLETED",
    "amount": {
      "currency_code": "PLN",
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

## 6. Show order details [#6-show-order-details]

Optional: If a webhook is missed or delayed, make a `GET` call to the [Show order details endpoint](/api/orders/v2/orders-get) to check the order status. Use polling only as a fallback, and stay within the API rate limits.

```bash lineNumbers
curl -v -X GET https://api-m.sandbox.paypal.com/v2/checkout/orders/ORDER-ID \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN'
```

Replace `ORDER-ID` with the order `id` from the create-order response. A completed payment returns the `COMPLETED` order status.

## 7. Notify the payer [#7-notify-the-payer]

After you receive the `PAYMENT.CAPTURE.COMPLETED` webhook, confirm the payment to the payer, for example by email, and release the goods or service.

## 8. Troubleshoot errors [#8-troubleshoot-errors]

| Response                   | Issue                                                               | Cause                                                                         | Fix                                                                          |
| -------------------------- | ------------------------------------------------------------------- | ----------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| `400 Bad Request`          | `MISSING_REQUIRED_PARAMETER` on `/payment_source/blik/country_code` | The request has no `country_code`.                                            | Add `country_code` with the value `PL`.                                      |
| `422 Unprocessable Entity` | `NOT_ENABLED_FOR_PAYMENT_SOURCE` on `/payment_source/blik`          | The seller isn't onboarded for BLIK.                                          | Onboard the seller with the link in **Know before you code**, and try again. |
| `422 Unprocessable Entity` | `PAYMENT_DENIED`                                                    | BLIK or the payer's bank denied the payment.                                  | Ask the payer to try again or use another payment method.                    |
| `422 Unprocessable Entity` | Missing `processing_instruction`                                    | BLIK is an auto-capture payment method and requires `processing_instruction`. | Set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`.        |

## 9. Next steps [#9-next-steps]

* [Test your integration](/api/rest/sandbox): Run the integration in the PayPal sandbox before you go live.
* [Go live](/api/rest/production): Move your integration from the sandbox to the live environment.

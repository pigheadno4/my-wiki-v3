<!-- Source URL: https://developer.paypal.com/paysafecard/orders-api.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Integrate PaysafeCard using the Orders v2 API
description: Create a PaysafeCard order, redirect the payer for approval, and
  confirm the payment by webhook using the Orders v2 API.
---

# Integrate PaysafeCard using the Orders v2 API (/paysafecard/orders-api)



Accept PaysafeCard payments from your server with the [Orders v2 API](/api/orders/v2/). You create an order, redirect the payer to PaysafeCard to approve it, and confirm the capture by webhook.

Use this integration if you build it on your server and control the checkout page. To render the PaysafeCard button and payment field in the browser, see [Integrate PaysafeCard using the JavaScript SDK](/paysafecard/js-sdk). This integration doesn't cover refunds.

## Know before you code [#know-before-you-code]

* Request approval to enable PaysafeCard using these links. Replace `COUNTRY-CODE` with the seller's two-letter country code:
  * Sandbox: `https://www.sandbox.paypal.com/unifiedonboarding/entry?country.x=COUNTRY-CODE&products=PAYSAFECARD`
  * Live: `https://www.paypal.com/unifiedonboarding/entry?country.x=COUNTRY-CODE&products=PAYSAFECARD`
* Partners: Onboard your sellers [before they accept payments](/platforms/seller-onboarding/before-payment). PayPal doesn't support progressive onboarding for alternative payment methods.
* Complete the steps in [Get started](/api/rest/) to get your sandbox client ID, client secret, and business account credentials from the Developer Dashboard.
* Get an [access token](/api/rest/authentication) for the sandbox.
* Use one of the supported currencies for the order: `AUD`, `CAD`, `CHF`, `EUR`, `GBP`, `NOK`, `PLN`, `RON`, `SEK`, and `USD`. The payer must be in a country listed in [PaysafeCard payer countries](/paysafecard#payer-countries).
* [Subscribe to webhooks](#4-confirm-the-payment-by-webhook).

## 1. Offer PaysafeCard on the checkout page [#1-offer-paysafecard-on-the-checkout-page]

Show PaysafeCard as a payment option at checkout. Collect the payer's full name and country, and send them in the create order request.

## 2. Create an order [#2-create-an-order]

Call `POST` on the [Create order endpoint](/api/orders/v2/orders-create). Set `intent` to `CAPTURE`, set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`, and pass a `payment_source.paysafecard` object.

### Sample request [#sample-request]

```bash lineNumbers
curl -X POST https://api-m.sandbox.paypal.com/v2/checkout/orders \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN' \
  -H 'PayPal-Request-Id: REQUEST-ID' \
  -H 'Prefer: return=representation' \
  -d '{
    "intent": "CAPTURE",
    "processing_instruction": "ORDER_COMPLETE_ON_PAYMENT_APPROVAL",
    "payment_source": {
      "paysafecard": {
        "country_code": "AT",
        "name": {
          "full_name": "John Doe"
        }
      }
    },
    "purchase_units": [
      {
        "reference_id": "d9f80740-38f0-11e8-b467-0ed5f89f718b",
        "amount": {
          "currency_code": "AUD",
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
* `payment_source.paysafecard`: The payer's details in the following table.
* `purchase_units`: The order `amount`. Use a supported currency for `currency_code`.

| Field                                       | Required | Description                                                            |
| ------------------------------------------- | -------- | ---------------------------------------------------------------------- |
| `country_code`                              | Yes      | The payer's two-letter country code, such as `AT`.                     |
| `name.full_name`                            | Yes      | The payer's full name as a single string.                              |
| `experience_context.authentication_methods` | No       | The approval flows that you accept, such as `REDIRECT` or `SCAN_CODE`. |

### Sample response [#sample-response]

A successful call returns `201 Created` for a new order, or `200 OK` when you retry with the same `PayPal-Request-Id`. A new order awaiting approval has the `PAYER_ACTION_REQUIRED` status. A retry returns the current status, which might have changed after payer approval. Save the order `id`, and redirect using the `payer-action` link only when further payer action is required.

```json lineNumbers
{
  "id": "5O190127TN364715T",
  "status": "PAYER_ACTION_REQUIRED",
  "payment_source": {
    "paysafecard": {
      "country_code": "AT",
      "name": {
        "full_name": "John Doe"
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
      "href": "https://www.sandbox.paypal.com/payment/paysafecard?token=1O230127XN364715T",
      "rel": "payer-action",
      "method": "GET"
    }
  ]
}
```

## 3. Redirect the payer for approval [#3-redirect-the-payer-for-approval]

Redirect the payer to the `href` value of the `payer-action` link in the create order response. Don't build this URL yourself.

The payer approves the payment with PaysafeCard and returns to your site. PayPal captures the payment when the payer approves it. Treat the return to your site as a hint only, because the webhook is the authoritative result.

## 4. Confirm the payment by webhook [#4-confirm-the-payment-by-webhook]

The create order call returns only `PAYER_ACTION_REQUIRED`, because the payer still has to approve the payment with PaysafeCard. The payer can also approve the payment after they close your checkout page. Use webhooks for the final payment status.

Run a server that can receive webhooks, and [subscribe to webhooks](/api/webhooks) for the events in the following table. Match each event to your order ID. For `PAYMENT.CAPTURE.COMPLETED` and `PAYMENT.CAPTURE.DECLINED`, use `resource.supplementary_data.related_ids.order_id`. For `CHECKOUT.ORDER.DECLINED`, use `resource.id`.

Before processing an event, verify its signature on your server using the [Verify webhook signature API](/api/webhooks/v1#verify-webhook-signature) and the webhook ID registered for your listener. Process events only when verification succeeds, and make fulfillment idempotent so repeated deliveries can't fulfill an order more than once.

| Event                       | What it means                                                    | What to do                                                                         |
| --------------------------- | ---------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| `CHECKOUT.ORDER.DECLINED`   | The order was declined. See `most_recent_errors` in the payload. | Don't fulfill the order. Ask the payer to try again or use another payment method. |
| `PAYMENT.CAPTURE.COMPLETED` | The payer approved the payment, and the capture succeeded.       | Fulfill the order.                                                                 |
| `PAYMENT.CAPTURE.DECLINED`  | The capture failed. The capture has the `DECLINED` status.       | Don't fulfill the order. Ask the payer to try again or use another payment method. |

### Sample webhook event [#sample-webhook-event]

This is the `PAYMENT.CAPTURE.COMPLETED` webhook payload for a successful payment:

```json lineNumbers
{
  "id": "WH-PCC34013XN258845Y-6UL874594M331671A",
  "event_type": "PAYMENT.CAPTURE.COMPLETED",
  "resource_type": "capture",
  "resource_version": "2.0",
  "summary": "Payment completed for AUD 100.00",
  "resource": {
    "id": "3C679366HH908993F",
    "status": "COMPLETED",
    "amount": {
      "currency_code": "AUD",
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

Optional: If a webhook is missed or delayed, send a `GET` call to the [show order details](/api/orders/v2/orders-get) endpoint to check the order status. Use polling only as a fallback, and stay within the API rate limits.

```bash lineNumbers
curl -v -X GET https://api-m.sandbox.paypal.com/v2/checkout/orders/ORDER-ID \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN'
```

Replace `ORDER-ID` with the order `id` from step 2. An order `COMPLETED` status alone doesn't confirm the payment, because it can also represent a declined payment. Fulfill the order only when `purchase_units[0].payments.captures[0].status` is `COMPLETED` for the expected amount.

## 6. Notify the payer [#6-notify-the-payer]

After you receive the `PAYMENT.CAPTURE.COMPLETED` webhook, confirm the payment to the payer, for example by email, and release the goods or service.

## 7. Troubleshoot errors [#7-troubleshoot-errors]

| Response                   | Issue                                                                      | Cause                                                                                | Fix                                                                                                                 |
| -------------------------- | -------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------- |
| `400 Bad Request`          | `MISSING_REQUIRED_PARAMETER` on `/payment_source/paysafecard/country_code` | The request has no `country_code`.                                                   | Add `country_code` with the payer's two-letter country code.                                                        |
| `422 Unprocessable Entity` | `NOT_ENABLED_FOR_PAYMENT_SOURCE` on `/payment_source/paysafecard`          | The seller isn't onboarded for PaysafeCard.                                          | Have the seller complete onboarding with the links in [Know before you code](#know-before-you-code), and try again. |
| `422 Unprocessable Entity` | `PAYMENT_DENIED`                                                           | PaysafeCard denied the payment.                                                      | Ask the payer to try again or use another payment method.                                                           |
| `422 Unprocessable Entity` | Missing `processing_instruction`                                           | PaysafeCard is an auto-capture payment method and requires `processing_instruction`. | Set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`.                                               |

## Next steps [#next-steps]

* [Test your integration](/api/rest/sandbox): Run the integration in the PayPal sandbox before you go live.
* [Go live](/api/rest/production): Move your integration from the sandbox to the live environment.

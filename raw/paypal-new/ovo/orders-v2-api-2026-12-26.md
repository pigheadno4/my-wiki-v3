<!-- Source URL: https://developer.paypal.com/ovo/orders-v2-api.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Integrate OVO using the Orders v2 API
description: Create an OVO order, redirect the payer to OVO for approval, and
  confirm the payment by webhook.
---

# Integrate OVO using the Orders v2 API (/ovo/orders-v2-api)



Accept OVO payments from your own server and checkout page, without the JavaScript SDK, using the [Orders v2 API](/api/orders/v2/). You create an order, send the payer to OVO to approve the payment, and confirm the capture by webhook after the payer approves. Use this integration if you control the checkout page.

To render the OVO button and payment field in the browser, see [Integrate OVO using the JavaScript SDK](/ovo/js-sdk). OVO doesn't support refunds, so this page doesn't cover them.

## Know before you code [#know-before-you-code]

* Request approval to enable OVO using these links. Replace `COUNTRY-CODE` with the seller's two-letter country code:
  * Sandbox: `https://www.sandbox.paypal.com/unifiedonboarding/entry?country.x=COUNTRY-CODE&products=ovo`
  * Live: `https://www.paypal.com/unifiedonboarding/entry?country.x=COUNTRY-CODE&products=ovo`
* Partners: Onboard your sellers [before they accept payments](/platforms/seller-onboarding/before-payment). PayPal doesn't support progressive onboarding for alternative payment methods.
* Complete the steps in [Get started](/api/rest/) to get your sandbox client ID, client secret, and business account credentials from the Developer Dashboard.
* Get an [access token](/api/rest/authentication) for the sandbox.
* Use `IDR` for the order. The payer must be in Indonesia (`ID`).
* Run a server that can receive webhooks. [Subscribe to webhooks](/api/webhooks) for the events in [Confirm the payment by webhook](#4-confirm-the-payment-by-webhook).
* Collect the payer's full name, email address, and phone number on your checkout page.

> **Warning:** The payer approves the payment away from your site and might not return to it. Don't fulfill the order until you receive the `PAYMENT.CAPTURE.COMPLETED` webhook.

## 1. Offer OVO on the checkout page [#1-offer-ovo-on-the-checkout-page]

Add an OVO option to your checkout page so that payers in Indonesia can select it as a payment method. Collect the payer's full name, email address, and phone number, which are required to create the order.

## 2. Create the order [#2-create-the-order]

Call the [Create order endpoint](/api/orders/v2/orders-create) with `POST`. Set `intent` to `CAPTURE`, set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`, and pass a `payment_source.ovo` object.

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
      "ovo": {
        "country_code": "ID",
        "email": "payer@example.com",
        "name": {
          "full_name": "Firstname Lastname"
        },
        "phone": {
          "country_code": "62",
          "national_number": "5550100"
        }
      }
    },
    "purchase_units": [
      {
        "reference_id": "default",
        "amount": {
          "currency_code": "IDR",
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
* `payment_source.ovo`: The payer's details in the following table.
* `purchase_units`: The order `amount`. Use `IDR` for `currency_code`.

| Field                                       | Required | Description                                                                                    |
| ------------------------------------------- | -------- | ---------------------------------------------------------------------------------------------- |
| `country_code`                              | Yes      | The payer's two-letter country code. Use `ID`.                                                 |
| `email`                                     | Yes      | The payer's email address. PayPal sends payment instructions and confirmation to this address. |
| `name.full_name`                            | Yes      | The payer's full name as a single string.                                                      |
| `phone`                                     | Yes      | The payer's phone number. Include `country_code` and `national_number`.                        |
| `experience_context.authentication_methods` | No       | The approval flows that you accept.                                                            |

### Sample response [#sample-response]

A successful call returns `201 Created` for a new order, or `200 OK` when you retry with the same `PayPal-Request-Id`. Both return the `PAYER_ACTION_REQUIRED` status. Save the order `id` and the `payer-action` link.

```json lineNumbers
{
  "id": "5O190127TN364715T",
  "status": "PAYER_ACTION_REQUIRED",
  "payment_source": {
    "ovo": {
      "country_code": "ID",
      "email": "payer@example.com",
      "name": {
        "full_name": "Firstname Lastname"
      },
      "phone": {
        "country_code": "62",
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
      "href": "https://www.sandbox.paypal.com/payment/ovo?token=1O230127XN364715T",
      "rel": "payer-action",
      "method": "GET"
    }
  ]
}
```

## 3. Redirect the payer for approval [#3-redirect-the-payer-for-approval]

Redirect the payer to the `href` value of the `payer-action` link in the create order response. Don't build this URL yourself.

```text
https://www.sandbox.paypal.com/payment/ovo?token=1O230127XN364715T
```

The payer signs in to OVO and approves the payment. Treat any return to your site as a hint only. The webhook is the authoritative signal.

## 4. Confirm the payment by webhook [#4-confirm-the-payment-by-webhook]

Webhooks are the only reliable status signal for OVO. Match each event to your order ID. For `PAYMENT.CAPTURE.COMPLETED` and `PAYMENT.CAPTURE.DECLINED`, use `resource.supplementary_data.related_ids.order_id`. For `CHECKOUT.ORDER.DECLINED`, use `resource.id`.

Before processing an event, verify its signature on your server using the [Verify webhook signature API](/api/webhooks/v1#verify-webhook-signature) and the webhook ID registered for your listener. Process events only when verification succeeds, and make fulfillment idempotent so repeated deliveries can't fulfill an order more than once.

| Event                       | What it means                                              | What to do                                                   |
| --------------------------- | ---------------------------------------------------------- | ------------------------------------------------------------ |
| `CHECKOUT.ORDER.DECLINED`   | The order was declined.                                    | Check `most_recent_errors` for the reason.                   |
| `PAYMENT.CAPTURE.COMPLETED` | The payer approved the payment, and the capture succeeded. | Fulfill the order.                                           |
| `PAYMENT.CAPTURE.DECLINED`  | The capture failed. The capture has the `DECLINED` status. | Don't fulfill the order. Ask the payer to start a new order. |

### Sample webhook event [#sample-webhook-event]

This is the `PAYMENT.CAPTURE.COMPLETED` webhook payload for a paid order:

```json lineNumbers
{
  "id": "WH-PCC34013XN258845Y-6UL874594M331671A",
  "event_type": "PAYMENT.CAPTURE.COMPLETED",
  "resource_type": "capture",
  "resource_version": "2.0",
  "summary": "Payment completed for IDR 100.00",
  "resource": {
    "id": "3C679366HH908993F",
    "status": "COMPLETED",
    "amount": {
      "currency_code": "IDR",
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

### Sample request [#sample-request-1]

```bash lineNumbers
curl -v -X GET https://api-m.sandbox.paypal.com/v2/checkout/orders/ORDER-ID \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN'
```

Replace `ORDER-ID` with the order `id` from step 2. Check `purchase_units[].payments.captures[].status`, not just the order status. Fulfill only after you confirm that the capture is `COMPLETED`.

## 6. Notify the payer [#6-notify-the-payer]

After you receive the `PAYMENT.CAPTURE.COMPLETED` webhook, confirm the payment to the payer, for example by email, and release the goods or service.

## Troubleshoot errors [#troubleshoot-errors]

| Response                   | Issue                                                              | Cause                                                                        | Fix                                                                                                                 |
| -------------------------- | ------------------------------------------------------------------ | ---------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| `400 Bad Request`          | `MISSING_REQUIRED_PARAMETER` on `/payment_source/ovo/country_code` | The request has no `country_code`.                                           | Add `country_code`. `email`, `name.full_name`, and `phone` are also required.                                       |
| `422 Unprocessable Entity` | `NOT_ENABLED_FOR_PAYMENT_SOURCE` on `/payment_source/ovo`          | The seller isn't onboarded for OVO.                                          | Have the seller complete onboarding with the links in [Know before you code](#know-before-you-code), and try again. |
| `422 Unprocessable Entity` | `PAYMENT_DENIED`                                                   | The payment method provider denied the payment.                              | Ask the payer to try a different payment method.                                                                    |
| `422 Unprocessable Entity` | Missing `processing_instruction`                                   | OVO is an auto-capture payment method and requires `processing_instruction`. | Set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`.                                               |

## Next steps [#next-steps]

* [OVO overview](/ovo): Learn how an OVO order moves from checkout to capture.
* [Integrate OVO using the JavaScript SDK](/ovo/js-sdk): Render the OVO button and payment field in your checkout page.
* [Orders v2 API reference](/api/orders/v2/): Review the full request and response schema.

<!-- Source URL: https://developer.paypal.com/limited-release/alternative-payment-methods/afterpay/orders-api.md -->
<!-- Fetched: 2027-01-01 -->
<!-- Discovery: paypal-new linked supplement -->

---
title: Integrate Afterpay using the Orders v2 API
description: Create an Afterpay order, redirect the payer for approval, and
  confirm the payment by webhook using the Orders v2 API.
---

# Integrate Afterpay using the Orders v2 API (/limited-release/alternative-payment-methods/afterpay/orders-api)



Use this guide to accept an Afterpay payment from your server with the [Orders v2 API](/api/orders/v2/). You create an order, redirect the payer to Afterpay to approve it, and confirm the capture by webhook.

Use this guide when you build the integration on your server and control the checkout page. To render the Afterpay button and payment field in the browser, see [Integrate Afterpay using the JavaScript SDK](/limited-release/alternative-payment-methods/afterpay/js-sdk). This guide doesn't cover refunds.

## Know before you code [#know-before-you-code]

* Onboard the seller for Afterpay before they accept payments. Use `https://www.paypal.com/unifiedonboarding/entry?country.x=COUNTRY-CODE&products=AFTERPAY`, and replace `COUNTRY-CODE` with the seller's country code. Progressive onboarding isn't supported for alternative payment methods.
* For partners: Onboard your sellers [before they accept payments](/platforms/seller-onboarding/before-payment).
* Complete the steps in [Get started](/api/rest/) to get your sandbox client ID, client secret, and business account credentials from the Developer Dashboard.
* Get an [access token](/api/rest/authentication) for the sandbox.
* Use `GBP` or `USD` for the order. The payer must be in the United Kingdom or the United States.
* Run a server that can receive webhooks. [Subscribe to webhooks](/api/webhooks) for `PAYMENT.CAPTURE.COMPLETED` and `PAYMENT.CAPTURE.DECLINED`.
* Collect the payer's name, email address, and billing address on your checkout page.

## 1. Create an order [#1-create-an-order]

Make a `POST` call to the [Create order endpoint](/api/orders/v2/orders-create). Set `intent` to `CAPTURE`, set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`, and pass a `payment_source.afterpay` object.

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
      "afterpay": {
        "name": {
          "given_name": "Firstname",
          "surname": "Lastname"
        },
        "email_address": "payer@example.com",
        "billing_address": {
          "address_line_1": "123 Main Street",
          "admin_area_1": "CA",
          "admin_area_2": "San Jose",
          "postal_code": "95131",
          "country_code": "US"
        },
        "experience_context": {
          "return_url": "https://example.com/returnUrl",
          "cancel_url": "https://example.com/cancelUrl"
        }
      }
    },
    "purchase_units": [
      {
        "reference_id": "default",
        "invoice_id": "INVOICE-ID",
        "amount": {
          "currency_code": "USD",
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
* `payment_source.afterpay`: The payer's details in the following table.
* `INVOICE-ID`: Your merchant invoice number. Afterpay requires `purchase_units[].invoice_id`.
* `purchase_units`: The order `amount`. Use `GBP` or `USD` for `currency_code`.

| Field                           | Required | Description                                                                                                                      |
| ------------------------------- | -------- | -------------------------------------------------------------------------------------------------------------------------------- |
| `name.given_name`               | Yes      | The payer's first name.                                                                                                          |
| `name.surname`                  | Yes      | The payer's last name.                                                                                                           |
| `email_address`                 | Yes      | The payer's email address.                                                                                                       |
| `billing_address`               | Yes      | The payer's billing address: `address_line_1`, `admin_area_1`, `admin_area_2`, `postal_code`, and `country_code` (`US` or `GB`). |
| `experience_context.return_url` | Yes      | The URL where PayPal sends the payer after approval.                                                                             |
| `experience_context.cancel_url` | Yes      | The URL where PayPal sends the payer after cancellation or failure.                                                              |

### Sample response [#sample-response]

A successful call returns `201 Created` and the `PAYER_ACTION_REQUIRED` status. If you retry a call with the same `PayPal-Request-Id`, PayPal returns `200 OK` with the original order.

```json lineNumbers
{
  "id": "5O190127TN364715T",
  "status": "PAYER_ACTION_REQUIRED",
  "payment_source": {
    "afterpay": {
      "name": {
        "given_name": "Firstname",
        "surname": "Lastname"
      },
      "email_address": "payer@example.com",
      "billing_address": {
        "address_line_1": "123 Main Street",
        "admin_area_1": "CA",
        "admin_area_2": "San Jose",
        "postal_code": "95131",
        "country_code": "US"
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
      "href": "https://www.sandbox.paypal.com/payment/afterpay?token=1O230127XN364715T",
      "rel": "payer-action",
      "method": "GET"
    }
  ]
}
```

Save the order ID. In this sample, it's `5O190127TN364715T`.

## 2. Redirect the payer to Afterpay [#2-redirect-the-payer-to-afterpay]

Redirect the payer to the `href` value of the `payer-action` link. Read the URL from the response instead of constructing it. In this sample, the URL is `https://www.sandbox.paypal.com/payment/afterpay?token=1O230127XN364715T`.

The payer approves the payment in Afterpay. After approval, the payer returns to your `return_url`. If the payer cancels or the approval fails, the payer returns to your `cancel_url`.

## 3. Confirm the payment by webhook [#3-confirm-the-payment-by-webhook]

The payer can approve the payment after they close your checkout page. Use webhooks, not the return URL, to confirm the payment. Before processing an event, [verify its signature on your server](/api/rest/webhooks/rest/#message-verification) using your registered webhook ID and reject events that fail verification. Match `resource.supplementary_data.related_ids.order_id` in a verified capture webhook payload to your order ID, and make fulfillment idempotent so repeated deliveries cannot fulfill the order twice.

Before processing an event, verify its signature server-side using the [Verify webhook signature API](/api/webhooks/v1#verify-webhook-signature) and the webhook ID registered for your listener. Process the event only when verification succeeds. Make fulfillment idempotent (for example, record the event ID or capture ID you've processed) so repeated webhook deliveries don't fulfill an order more than once.

* `PAYMENT.CAPTURE.COMPLETED`: The payer approved the payment and the capture succeeded. Fulfill the order.
* `PAYMENT.CAPTURE.DECLINED`: The capture failed and has the `DECLINED` status. Don't fulfill the order.

### Sample `PAYMENT.CAPTURE.COMPLETED` webhook [#sample-paymentcapturecompleted-webhook]

```json lineNumbers
{
  "id": "WH-PCC34013XN258845Y-6UL874594M331671A",
  "create_time": "2026-04-16T21:21:49.000Z",
  "event_type": "PAYMENT.CAPTURE.COMPLETED",
  "resource_type": "capture",
  "resource_version": "2.0",
  "summary": "Payment completed for USD 100.00",
  "resource": {
    "id": "3C679366HH908993F",
    "status": "COMPLETED",
    "amount": {
      "currency_code": "USD",
      "value": "100.00"
    },
    "final_capture": true,
    "supplementary_data": {
      "related_ids": {
        "order_id": "5O190127TN364715T"
      }
    },
    "links": [
      {
        "method": "GET",
        "rel": "self",
        "href": "https://api-m.sandbox.paypal.com/v2/payments/captures/3C679366HH908993F"
      },
      {
        "method": "POST",
        "rel": "refund",
        "href": "https://api-m.sandbox.paypal.com/v2/payments/captures/3C679366HH908993F/refund"
      }
    ]
  }
}
```

For details about webhooks, see [Subscribe to checkout webhooks](/payment-methods/webhooks).

## 4. Show order details [#4-show-order-details]

Optional: After the webhook arrives, make a `GET` call to the [Show order details endpoint](/api/orders/v2/orders-get) to check the order status. Rate limits apply to this endpoint, so use webhooks as the primary signal.

### Code sample [#code-sample-1]

```bash lineNumbers
curl -X GET https://api-m.sandbox.paypal.com/v2/checkout/orders/ORDER-ID \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN'
```

Replace `ORDER-ID` with your order ID, such as `5O190127TN364715T`, and `ACCESS-TOKEN` with your sandbox access token.

### Sample response [#sample-response-1]

A successful call returns `200 OK`.

```json lineNumbers
{
  "id": "5O190127TN364715T",
  "intent": "CAPTURE",
  "status": "COMPLETED",
  "payment_source": {
    "afterpay": {
      "name": {
        "given_name": "Firstname",
        "surname": "Lastname"
      },
      "email_address": "payer@example.com",
      "billing_address": {
        "address_line_1": "123 Main Street",
        "admin_area_1": "CA",
        "admin_area_2": "San Jose",
        "postal_code": "95131",
        "country_code": "US"
      }
    }
  },
  "processing_instruction": "ORDER_COMPLETE_ON_PAYMENT_APPROVAL",
  "purchase_units": [
    {
      "reference_id": "default",
      "amount": {
        "currency_code": "USD",
        "value": "100.00"
      },
      "payments": {
        "captures": [
          {
            "id": "3C679366HH908993F",
            "status": "COMPLETED",
            "amount": {
              "currency_code": "USD",
              "value": "100.00"
            },
            "final_capture": true,
            "links": [
              {
                "href": "https://api-m.sandbox.paypal.com/v2/payments/captures/3C679366HH908993F",
                "rel": "self",
                "method": "GET"
              },
              {
                "href": "https://api-m.sandbox.paypal.com/v2/payments/captures/3C679366HH908993F/refund",
                "rel": "refund",
                "method": "POST"
              },
              {
                "href": "https://api-m.sandbox.paypal.com/v2/checkout/orders/5O190127TN364715T",
                "rel": "up",
                "method": "GET"
              }
            ]
          }
        ]
      }
    }
  ],
  "links": [
    {
      "href": "https://api-m.sandbox.paypal.com/v2/checkout/orders/5O190127TN364715T",
      "rel": "self",
      "method": "GET"
    }
  ]
}
```

A captured order has the following:

* The order has the `COMPLETED` status.
* `purchase_units[0].payments.captures[0]` has the `COMPLETED` status.
* The `up` link in the capture points to the order.

## 5. Notify the payer of payment success [#5-notify-the-payer-of-payment-success]

After you receive `PAYMENT.CAPTURE.COMPLETED`, show the payer a confirmation on your site or send them a confirmation email. Then fulfill the order.

## Success signal [#success-signal]

Your integration works when all of the following are true:

* The create order call returns `201 Created` with the `PAYER_ACTION_REQUIRED` status and a `payer-action` link.
* The payer returns to your `return_url` after approving in Afterpay.
* Your listener receives `PAYMENT.CAPTURE.COMPLETED` with your order ID in `resource.supplementary_data.related_ids.order_id`.
* Optional: The Show order details call returns the `COMPLETED` status.

## Troubleshooting [#troubleshooting]

| Symptom                                                                    | Likely cause                                                                                         | Fix                                                                                                                                                                                          |
| -------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `400 BAD REQUEST` with `INVALID_REQUEST` and `MISSING_REQUIRED_PARAMETER`  | A required field, such as `/payment_source/afterpay/billing_address`, is missing.                    | Send `name`, `email_address`, `billing_address`, and `experience_context` in `payment_source.afterpay`, and `invoice_id` in each purchase unit. The `details` array names the missing field. |
| `422 UNPROCESSABLE ENTITY` with `NOT_ENABLED_FOR_PAYMENT_SOURCE`           | The seller isn't onboarded for Afterpay.                                                             | Onboard the seller with the Afterpay onboarding link in Know before you code.                                                                                                                |
| `422 UNPROCESSABLE ENTITY` and no `processing_instruction` in your request | The request omits `processing_instruction`. Afterpay captures on approval, so the value is required. | Set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`.                                                                                                                        |
| `422 UNPROCESSABLE ENTITY` with `PAYMENT_DENIED`                           | The payment was denied.                                                                              | Ask the payer to choose a different payment method.                                                                                                                                          |
| `PAYMENT.CAPTURE.DECLINED` webhook                                         | The capture failed.                                                                                  | Don't fulfill the order. Ask the payer to try again or choose a different payment method.                                                                                                    |
| No webhook arrives                                                         | The listener URL isn't subscribed to the events, or the listener isn't reachable.                    | Check your [webhook subscription](/api/webhooks) for `PAYMENT.CAPTURE.COMPLETED` and `PAYMENT.CAPTURE.DECLINED`.                                                                             |

## What's next [#whats-next]

[Test in the PayPal sandbox](/sandbox-testing/overview), then [go live](/reference/production/). To go live, use the live API host `https://api-m.paypal.com`, a live access token, and live credentials.

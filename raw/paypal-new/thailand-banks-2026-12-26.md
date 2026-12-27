<!-- Source URL: https://developer.paypal.com/thailand-banks.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Accept Thailand Banks payments
description: Learn how Thailand Banks works with PayPal, which countries and
  currencies it supports, and which integration to use.
---

# Accept Thailand Banks payments (/thailand-banks)



Thailand Banks is a bank transfer payment method for online purchases in Thailand. The buyer pays with a real-time bank transfer. The buyer logs into their online banking and authorizes the payment with a one-time passcode.

Bank transfer is a popular and trusted way to pay in Thailand. Thailand Banks gives buyers a way to pay for an online purchase directly from their bank account. Supported banks include Bangkok Bank, Kasikorn Bank, Krungsri Bank, Krung Thai Bank, and Siam Commercial Bank. Thailand Banks is a push payment method. The buyer authorizes each payment, and you can't pull money from the buyer.

## Eligibility and capabilities [#eligibility-and-capabilities]

Thailand Banks applies to ecommerce payments that meet all of the following conditions:

| Field                                            | Value                                                                                                                                                                                                                                                                                                                                                                                                               |
| ------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Payment method                                   | Thailand Banks                                                                                                                                                                                                                                                                                                                                                                                                      |
| Category                                         | Bank redirect                                                                                                                                                                                                                                                                                                                                                                                                       |
| Buyer country                                    | Thailand (`TH`)                                                                                                                                                                                                                                                                                                                                                                                                     |
| Seller countries                                 | Australia, Austria, Belgium, Bulgaria, Canada, Cyprus, Czechia, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Ireland, Italy, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Mexico, Netherlands, Norway, Poland, Portugal, Romania, Slovakia, Slovenia, Spain, Sweden, United Kingdom, United States. For the two-character codes, see [Country and region codes](/reference/country-codes/). |
| Market segment                                   | Ecommerce                                                                                                                                                                                                                                                                                                                                                                                                           |
| Presentment, processing, and settlement currency | `THB`                                                                                                                                                                                                                                                                                                                                                                                                               |
| Settlement period                                | T+3                                                                                                                                                                                                                                                                                                                                                                                                                 |
| Payment type                                     | Push                                                                                                                                                                                                                                                                                                                                                                                                                |
| Payment intent                                   | `CAPTURE`                                                                                                                                                                                                                                                                                                                                                                                                           |
| Required buyer information                       | Country code and full name                                                                                                                                                                                                                                                                                                                                                                                          |
| Integration options                              | [Orders v2 API](/thailand-banks/orders-v2-api/), [JavaScript SDK](/thailand-banks/js-sdk/)                                                                                                                                                                                                                                                                                                                          |
| Refunds                                          | Not supported                                                                                                                                                                                                                                                                                                                                                                                                       |
| Disputes                                         | Not confirmed. Contact your account manager.                                                                                                                                                                                                                                                                                                                                                                        |
| Vaulting                                         | None                                                                                                                                                                                                                                                                                                                                                                                                                |

Because Thailand Banks doesn't support vaulting, one-click checkout and saved payment methods aren't available. Each payment starts with a new order.

## How it works [#how-it-works]

A Thailand Banks payment involves your checkout page, the [Orders v2 API](/api/orders/v2/), the buyer's bank, and your fulfillment system. An order passes through states that you can read from the Orders v2 API and from webhooks.

| State                 | What it means                                                    | How you see it                                                                                  |
| --------------------- | ---------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| Payer action required | PayPal created the order. The buyer hasn't approved the payment. | The create order response returns the `PAYER_ACTION_REQUIRED` status and a `payer-action` link. |
| Paid and captured     | The buyer approved the payment, and PayPal captured it.          | The `PAYMENT.CAPTURE.COMPLETED` webhook. The capture has the `COMPLETED` status.                |
| Declined              | The capture or the order failed.                                 | The `PAYMENT.CAPTURE.DECLINED` or `CHECKOUT.ORDER.DECLINED` webhook.                            |

Three rules hold for every Thailand Banks order:

* PayPal captures the payment when the buyer approves it. There is no separate authorize and capture step.
* The buyer approves the payment away from your site, so don't build your success path around the buyer returning to your site.
* The webhook is the authoritative result. The buyer can approve after they close your checkout page.

For example, a buyer in Thailand selects Thailand Banks for a 100.00 `THB` order. Your server creates the order, and PayPal returns the `PAYER_ACTION_REQUIRED` status. The buyer logs into their online banking and approves the payment. PayPal then sends the `PAYMENT.CAPTURE.COMPLETED` webhook, and your server fulfills the order.

## Integrate Thailand Banks [#integrate-thailand-banks]

Choose the integration that fits your checkout.

### [Orders v2 API](/thailand-banks/orders-v2-api/)

Create orders on your server and redirect the buyer to their bank for approval.

### [JavaScript SDK](/thailand-banks/js-sdk/)

Use the JavaScript SDK to check eligibility, render the Thailand Banks button, and start the payment flow.

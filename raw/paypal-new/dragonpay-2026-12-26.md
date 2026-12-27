<!-- Source URL: https://developer.paypal.com/dragonpay.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Accept Dragonpay payments
description: Learn how Dragonpay works with PayPal, which countries and
  currencies it supports, and which integration to use.
---

# Accept Dragonpay payments (/dragonpay)



Offer Dragonpay to buyers in the Philippines who don't have a bank account or credit card. They pay online with a bank transfer, or with cash at a bank branch, an ATM, or a store, through the channel that they already use.

Participating banks include Asia United Bank, Bank of the Philippine Islands, BDO Network Bank, Chinabank, EastWest Bank, Landbank, Maybank, Metrobank, Philippine National Bank, PS Bank, Rizal Commercial Banking Corporation, Robinsons Bank, Security Bank, Unionbank, and United Coconut Planters Bank.

Dragonpay is a push payment method. The buyer authorizes each payment, and you can't pull money from the buyer.

## Eligibility and capabilities [#eligibility-and-capabilities]

Dragonpay applies to ecommerce payments that meet all of the following conditions:

| Field                               | Value                                                                                                                                                                                                                                                                                                                                                                                                               |
| ----------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Payment method                      | Dragonpay                                                                                                                                                                                                                                                                                                                                                                                                           |
| Category                            | Bank redirect                                                                                                                                                                                                                                                                                                                                                                                                       |
| Buyer country                       | Philippines (`PH`)                                                                                                                                                                                                                                                                                                                                                                                                  |
| Seller countries                    | Australia, Austria, Belgium, Bulgaria, Canada, Cyprus, Czechia, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Ireland, Italy, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Mexico, Netherlands, Norway, Poland, Portugal, Romania, Slovakia, Slovenia, Spain, Sweden, United Kingdom, United States. For the two-character codes, see [Country and region codes](/reference/country-codes/). |
| Market segment                      | Ecommerce                                                                                                                                                                                                                                                                                                                                                                                                           |
| Presentment and processing currency | `PHP`                                                                                                                                                                                                                                                                                                                                                                                                               |
| Settlement currency                 | `USD`                                                                                                                                                                                                                                                                                                                                                                                                               |
| Settlement period                   | T+3                                                                                                                                                                                                                                                                                                                                                                                                                 |
| Authentication method               | Redirect (`REDIRECT`)                                                                                                                                                                                                                                                                                                                                                                                               |
| Payment type                        | Push                                                                                                                                                                                                                                                                                                                                                                                                                |
| Payment intent                      | `CAPTURE`                                                                                                                                                                                                                                                                                                                                                                                                           |
| Required buyer information          | Country code, email address, full name, and phone number                                                                                                                                                                                                                                                                                                                                                            |
| Integration options                 | [Orders v2 API](/dragonpay/orders-v2-api/), [JavaScript SDK](/dragonpay/js-sdk/)                                                                                                                                                                                                                                                                                                                                    |
| Refunds                             | Not supported                                                                                                                                                                                                                                                                                                                                                                                                       |
| Disputes                            | Not supported                                                                                                                                                                                                                                                                                                                                                                                                       |
| Vaulting                            | Not supported                                                                                                                                                                                                                                                                                                                                                                                                       |

Because Dragonpay doesn't support vaulting, one-click checkout and saved payment methods aren't available. Each payment starts with a new order.

## How it works [#how-it-works]

A Dragonpay payment involves your checkout page, the [Orders v2 API](/api/orders/v2/), Dragonpay, and your fulfillment system. An order passes through states that you can read from the Orders v2 API and from webhooks.

| State                 | What it means                                                    | How you see it                                                                                  |
| --------------------- | ---------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| Payer action required | PayPal created the order. The buyer hasn't approved the payment. | The create order response returns the `PAYER_ACTION_REQUIRED` status and a `payer-action` link. |
| Paid and captured     | The buyer approved the payment, and PayPal captured it.          | The `PAYMENT.CAPTURE.COMPLETED` webhook. The capture has the `COMPLETED` status.                |
| Declined              | The capture or the order failed.                                 | The `PAYMENT.CAPTURE.DECLINED` or `CHECKOUT.ORDER.DECLINED` webhook.                            |

Three rules hold for every Dragonpay order:

* PayPal captures the payment when the buyer approves it. There is no separate authorize and capture step.
* The buyer approves the payment away from your site, so don't build your success path around the buyer returning to your site.
* The webhook is the authoritative result. The buyer can approve after they close your checkout page.

For example, a buyer in the Philippines selects Dragonpay for a 100.00 `PHP` order. Your server creates the order, and PayPal returns the `PAYER_ACTION_REQUIRED` status. The buyer completes the payment with Dragonpay. PayPal then sends the `PAYMENT.CAPTURE.COMPLETED` webhook, and your server fulfills the order.

## Integrate Dragonpay [#integrate-dragonpay]

Choose the integration that fits your checkout.

### [Orders v2 API](/dragonpay/orders-v2-api/)

Create orders on your server and redirect the buyer to Dragonpay for approval.

### [JavaScript SDK](/dragonpay/js-sdk/)

Use the JavaScript SDK to check eligibility, render the Dragonpay button, and start the payment flow.

## Next steps [#next-steps]

* [Integrate Dragonpay using the Orders v2 API](/dragonpay/orders-v2-api/)
* [Integrate Dragonpay using the JavaScript SDK](/dragonpay/js-sdk/)

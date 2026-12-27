<!-- Source URL: https://developer.paypal.com/jenius-pay.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Accept Jenius Pay payments
description: Learn how Jenius Pay works with PayPal, which countries and
  currencies it supports, and which integration to use.
---

# Accept Jenius Pay payments (/jenius-pay)



Jenius Pay is a digital wallet from Bank BTPN in Indonesia. Buyers log into the Jenius app and pay from their prepaid account using their unique Cashtag.

Use Jenius Pay when you want to offer buyers in Indonesia a wallet that they approve in the Jenius app. Jenius Pay is a push payment method. The buyer authorizes each payment, and you can't pull money from their wallet.

## Eligibility and capabilities [#eligibility-and-capabilities]

| Field                                 | Value                                                                                                                                                                                                                                                                                                                             |
| ------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Payment method                        | Jenius Pay                                                                                                                                                                                                                                                                                                                        |
| Category                              | Digital wallet                                                                                                                                                                                                                                                                                                                    |
| Buyer countries                       | Indonesia                                                                                                                                                                                                                                                                                                                         |
| Seller countries                      | Australia, Austria, Belgium, Bulgaria, Canada, Cyprus, Czech Republic, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Ireland, Italy, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Mexico, Netherlands, Norway, Poland, Portugal, Romania, Slovakia, Slovenia, Spain, Sweden, United Kingdom, United States |
| Market segment                        | Ecommerce                                                                                                                                                                                                                                                                                                                         |
| Presentment and processing currencies | IDR                                                                                                                                                                                                                                                                                                                               |
| Settlement currency                   | USD                                                                                                                                                                                                                                                                                                                               |
| Settlement period                     | T+3                                                                                                                                                                                                                                                                                                                               |
| Authentication method                 | Redirect (`REDIRECT`)                                                                                                                                                                                                                                                                                                             |
| Payment type                          | Push                                                                                                                                                                                                                                                                                                                              |
| Payment intent                        | `CAPTURE`                                                                                                                                                                                                                                                                                                                         |
| Required buyer information            | Country code, email, full name, and phone number                                                                                                                                                                                                                                                                                  |
| Refunds                               | Not supported                                                                                                                                                                                                                                                                                                                     |
| Disputes                              | Not supported                                                                                                                                                                                                                                                                                                                     |
| Vaulting                              | None                                                                                                                                                                                                                                                                                                                              |

## How it works [#how-it-works]

A Jenius Pay payment involves your checkout page, the [Orders v2 API](/api/orders/v2/), Jenius Pay, and your fulfillment system.

1. At checkout, the buyer selects Jenius Pay as their payment method.
2. Your server creates a PayPal order. PayPal returns a `payer-action` link, and your page sends the buyer to Jenius Pay to authenticate.
3. The buyer approves the payment in Jenius Pay.
4. PayPal captures the payment automatically and sends a webhook event. Your server fulfills the order after it receives the `PAYMENT.CAPTURE.COMPLETED` event.

Because the buyer approves the payment away from your site, the webhook event, not the buyer's return to your site, confirms that the payment succeeded. The order and capture statuses that you can read from the Orders v2 API and from webhooks show the result.

## Next steps [#next-steps]

Choose the integration that fits your checkout.

### [Orders v2 API](/jenius-pay/orders-v2-api/)

Create orders on your server and redirect the buyer to Jenius Pay for approval.

### [JavaScript SDK](/jenius-pay/js-sdk/)

Use the JavaScript SDK to check eligibility, render the Jenius Pay button, and start the payment flow.

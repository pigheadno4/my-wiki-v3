<!-- Source URL: https://developer.paypal.com/pix-international.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Accept Pix International payments
description: Learn how Pix International works with PayPal, which countries and
  currencies it supports, and which integration to use.
---

# Accept Pix International payments (/pix-international)



Pix International lets buyers in Brazil pay for online purchases with Pix, Brazil's instant bank transfer system. Buyers pay in Brazilian reais (`BRL`) and approve each payment themselves.

Use Pix International to accept payments from buyers in Brazil through a bank transfer. Pix International is a push payment method. The buyer authorizes each payment, and you can't pull money from their account.

## Eligibility and capabilities [#eligibility-and-capabilities]

| Field                               | Value                                                                                                                                                                                                                                                                                                                      |
| ----------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Payment method                      | Pix International                                                                                                                                                                                                                                                                                                          |
| Category                            | Bank transfer                                                                                                                                                                                                                                                                                                              |
| Buyer countries                     | Brazil                                                                                                                                                                                                                                                                                                                     |
| Seller countries                    | Australia, Austria, Belgium, Bulgaria, Canada, Cyprus, Czechia, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Ireland, Italy, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Mexico, Netherlands, Norway, Poland, Portugal, Romania, Slovakia, Slovenia, Spain, Sweden, United Kingdom, United States |
| Market segment                      | Ecommerce                                                                                                                                                                                                                                                                                                                  |
| Presentment and processing currency | BRL                                                                                                                                                                                                                                                                                                                        |
| Settlement currency                 | USD                                                                                                                                                                                                                                                                                                                        |
| Settlement period                   | T+2                                                                                                                                                                                                                                                                                                                        |
| Authentication method               | Redirect (`REDIRECT`)                                                                                                                                                                                                                                                                                                      |
| Payment type                        | Push                                                                                                                                                                                                                                                                                                                       |
| Payment intent                      | `CAPTURE`                                                                                                                                                                                                                                                                                                                  |
| Required buyer information          | Country code, email, full name, tax ID, and tax ID type                                                                                                                                                                                                                                                                    |
| Refunds                             | Not supported                                                                                                                                                                                                                                                                                                              |
| Disputes                            | Supported                                                                                                                                                                                                                                                                                                                  |
| Vaulting                            | Not supported                                                                                                                                                                                                                                                                                                              |

## How it works [#how-it-works]

A Pix International payment involves your checkout page, the [Orders v2 API](/api/orders/v2/), Pix International, and your fulfillment system.

1. At checkout, the buyer selects Pix International as their payment method.
2. Your server creates a PayPal order. PayPal returns a `payer-action` link, and your page sends the buyer to Pix International to authenticate.
3. The buyer approves the payment in Pix International.
4. PayPal captures the payment automatically and sends a webhook event. Your server fulfills the order after it receives the `PAYMENT.CAPTURE.COMPLETED` event.

Because the buyer approves the payment away from your site, the webhook event, not the buyer's return to your site, confirms that the payment succeeded.

## Integrate Pix International [#integrate-pix-international]

Choose the integration that fits your checkout.

### [Orders v2 API](/pix-international/orders-v2-api/)

Create orders on your server and redirect the buyer to Pix International for approval.

### [JavaScript SDK](/pix-international/js-sdk/)

Use the JavaScript SDK to check eligibility, render the Pix International button, and start the payment flow.

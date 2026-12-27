<!-- Source URL: https://developer.paypal.com/latvia-banks.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Accept Latvia Banks payments
description: Learn how Latvia Banks works with PayPal, which countries and
  currencies it supports, and which integration to use.
---

# Accept Latvia Banks payments (/latvia-banks)



Latvia Banks helps buyers in Latvia pay for online purchases with an immediate bank transfer through internet or mobile banking. Buyers pay in euros (`EUR`) and approve each payment themselves.

Latvia Banks is a push payment method. The buyer authorizes each payment with their bank, and the seller can't collect funds from the buyer's account.

## Eligibility and capabilities [#eligibility-and-capabilities]

| Field                               | Value                                                                                                                                                                                                                                                                                                                      |
| ----------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Payment method                      | Latvia Banks                                                                                                                                                                                                                                                                                                               |
| Category                            | Bank transfer                                                                                                                                                                                                                                                                                                              |
| Buyer countries                     | Latvia                                                                                                                                                                                                                                                                                                                     |
| Seller countries                    | Australia, Austria, Belgium, Bulgaria, Canada, Cyprus, Czechia, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Ireland, Italy, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Mexico, Netherlands, Norway, Poland, Portugal, Romania, Slovakia, Slovenia, Spain, Sweden, United Kingdom, United States |
| Market segment                      | Ecommerce                                                                                                                                                                                                                                                                                                                  |
| Presentment and processing currency | EUR                                                                                                                                                                                                                                                                                                                        |
| Settlement currency                 | EUR                                                                                                                                                                                                                                                                                                                        |
| Settlement period                   | 3 days after the transaction                                                                                                                                                                                                                                                                                               |
| Authentication method               | Redirect (`REDIRECT`)                                                                                                                                                                                                                                                                                                      |
| Payment type                        | Push                                                                                                                                                                                                                                                                                                                       |
| Payment intent                      | `CAPTURE`                                                                                                                                                                                                                                                                                                                  |
| Required buyer information          | Country code and full name                                                                                                                                                                                                                                                                                                 |
| Refunds                             | Not supported                                                                                                                                                                                                                                                                                                              |
| Disputes                            | Not supported                                                                                                                                                                                                                                                                                                              |
| Vaulting                            | Not supported                                                                                                                                                                                                                                                                                                              |

## How it works [#how-it-works]

A Latvia Banks payment involves your checkout page, the [Orders v2 API](/latvia-banks/orders-v2-api/), and your fulfillment system.

1. At checkout, the buyer selects Latvia Banks as their payment method.
2. Your server creates a PayPal order. PayPal returns a `payer-action` link, and your page sends the buyer to Latvia Banks to authenticate.
3. The buyer approves the payment in Latvia Banks.
4. PayPal captures the payment automatically and sends a webhook event. Your server fulfills the order after it receives the `PAYMENT.CAPTURE.COMPLETED` event.

Because the buyer approves the payment away from your site, the webhook event, not the buyer's return to your site, confirms that the payment succeeded.

## Integrate Latvia Banks [#integrate-latvia-banks]

Choose the integration that fits your checkout.

### [Orders v2 API](/latvia-banks/orders-v2-api/)

Create orders on your server and redirect the buyer to Latvia Banks for approval.

### [JavaScript SDK](/latvia-banks/js-sdk/)

Use the JavaScript SDK to check eligibility, render the Latvia Banks button, and start the payment flow.

## Next steps [#next-steps]

* [Integrate Latvia Banks using the Orders v2 API](/latvia-banks/orders-v2-api/)
* [Integrate Latvia Banks using the JavaScript SDK](/latvia-banks/js-sdk/)

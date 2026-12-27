<!-- Source URL: https://developer.paypal.com/estonia-banks.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Accept Estonia Banks payments
description: Learn how Estonia Banks works with PayPal, which countries and
  currencies it supports, and which integration to use.
---

# Accept Estonia Banks payments (/estonia-banks)



Estonia Banks lets buyers in Estonia pay for online purchases by logging into their online banking and approving the payment. Buyers pay in euros (`EUR`) and approve each payment themselves. Supported banks include Coop Pank, Citadele, LHV Pank, Luminor, Revolut, SEB, and Swedbank.

Use Estonia Banks to accept bank transfer payments from buyers in Estonia. Estonia Banks is a push payment method. The buyer authorizes each payment, and you can't pull money from their account.

## Eligibility and capabilities [#eligibility-and-capabilities]

| Field                               | Value                                                                                                                                                                                                                                                                                                                      |
| ----------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Payment method                      | Estonia Banks                                                                                                                                                                                                                                                                                                              |
| Category                            | Bank transfer                                                                                                                                                                                                                                                                                                              |
| Buyer countries                     | Estonia                                                                                                                                                                                                                                                                                                                    |
| Seller countries                    | Australia, Austria, Belgium, Bulgaria, Canada, Cyprus, Czechia, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Ireland, Italy, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Mexico, Netherlands, Norway, Poland, Portugal, Romania, Slovakia, Slovenia, Spain, Sweden, United Kingdom, United States |
| Market segment                      | Ecommerce                                                                                                                                                                                                                                                                                                                  |
| Presentment and processing currency | EUR                                                                                                                                                                                                                                                                                                                        |
| Settlement currency                 | EUR                                                                                                                                                                                                                                                                                                                        |
| Settlement period                   | 3 days after the transaction (T+3)                                                                                                                                                                                                                                                                                         |
| Authentication method               | Redirect (`REDIRECT`)                                                                                                                                                                                                                                                                                                      |
| Payment type                        | Push                                                                                                                                                                                                                                                                                                                       |
| Payment intent                      | `CAPTURE`                                                                                                                                                                                                                                                                                                                  |
| Required buyer information          | Country code and full name                                                                                                                                                                                                                                                                                                 |
| Refunds                             | Not supported                                                                                                                                                                                                                                                                                                              |
| Disputes                            | Not supported                                                                                                                                                                                                                                                                                                              |
| Vaulting                            | Not supported                                                                                                                                                                                                                                                                                                              |

## How it works [#how-it-works]

An Estonia Banks payment involves your checkout page, the [Orders v2 API](/api/orders/v2/), Estonia Banks, and your fulfillment system.

1. At checkout, the buyer selects Estonia Banks as their payment method.
2. Your server creates a PayPal order, and the buyer goes to Estonia Banks to authenticate.
3. The buyer approves the payment in Estonia Banks.
4. PayPal captures the payment automatically and sends a webhook event. Your server fulfills the order after it receives the `PAYMENT.CAPTURE.COMPLETED` event.

Because the buyer approves the payment away from your site, the webhook event, not the buyer's return to your site, confirms that the payment succeeded.

## Integrate Estonia Banks [#integrate-estonia-banks]

Choose the integration that fits your checkout.

### [Orders v2 API](/estonia-banks/orders-v2-api/)

Create orders on your server and redirect the buyer to Estonia Banks for approval.

### [JavaScript SDK](/estonia-banks/js-sdk/)

Use the JavaScript SDK to check eligibility, render the Estonia Banks button, and start the payment flow.

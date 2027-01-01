<!-- Source URL: https://developer.paypal.com/lithuania-banks.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Accept Lithuania Banks payments
description: Learn how Lithuania Banks works with PayPal, which countries and
  currencies it supports, and which integration to use.
---

# Accept Lithuania Banks payments (/lithuania-banks)



Lithuania Banks lets buyers in Lithuania pay for online purchases through an immediate bank transfer in their internet or mobile banking. Buyers pay in euros (`EUR`) and approve each payment themselves.

Use Lithuania Banks to accept payments from buyers in Lithuania through a bank transfer. Lithuania Banks is a push payment method. The buyer authorizes each payment, and you can't pull money from their account. Buyers can pay with banks that include Citadele, Lithuanian Credit Union, Luminor, Medicinos Bankas, Revolut, SEB, Šiaulių Bankas, and Swedbank.

## Eligibility and capabilities [#eligibility-and-capabilities]

| Field                                            | Value                                                                                                                                                                                                                                                                                                                      |
| ------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Payment method                                   | Lithuania Banks                                                                                                                                                                                                                                                                                                            |
| Category                                         | Bank transfer                                                                                                                                                                                                                                                                                                              |
| Buyer countries                                  | Lithuania                                                                                                                                                                                                                                                                                                                  |
| Seller countries                                 | Australia, Austria, Belgium, Bulgaria, Canada, Cyprus, Czechia, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Ireland, Italy, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Mexico, Netherlands, Norway, Poland, Portugal, Romania, Slovakia, Slovenia, Spain, Sweden, United Kingdom, United States |
| Market segment                                   | Ecommerce                                                                                                                                                                                                                                                                                                                  |
| Presentment, processing, and settlement currency | EUR                                                                                                                                                                                                                                                                                                                        |
| Settlement period                                | T+3                                                                                                                                                                                                                                                                                                                        |
| Authentication method                            | Redirect (`REDIRECT`)                                                                                                                                                                                                                                                                                                      |
| Payment type                                     | Push                                                                                                                                                                                                                                                                                                                       |
| Payment intent                                   | `CAPTURE`                                                                                                                                                                                                                                                                                                                  |
| Required buyer information                       | Country code and full name                                                                                                                                                                                                                                                                                                 |
| Refunds                                          | Not supported                                                                                                                                                                                                                                                                                                              |
| Disputes                                         | Not supported                                                                                                                                                                                                                                                                                                              |
| Vaulting                                         | None                                                                                                                                                                                                                                                                                                                       |

## How it works [#how-it-works]

A Lithuania Banks payment involves your checkout page, the [Orders v2 API](/api/orders/v2/), the buyer's bank, and your fulfillment system.

1. At checkout, the buyer selects Lithuania Banks as their payment method.
2. Your server creates a PayPal order. PayPal returns a `payer-action` link, and your page sends the buyer to Lithuania Banks to authenticate.
3. The buyer approves the payment with their bank.
4. PayPal captures the payment automatically and sends a webhook event. Your server fulfills the order after it receives the `PAYMENT.CAPTURE.COMPLETED` event.

Because the buyer approves the payment away from your site, the webhook event, not the buyer's return to your site, confirms that the payment succeeded.

For example, a buyer in Lithuania buys goods that cost 100.00 euros. The buyer selects Lithuania Banks, logs into their bank, and approves the transfer. PayPal captures 100.00 `EUR` and sends `PAYMENT.CAPTURE.COMPLETED`, and then you ship the order.

## Integrate Lithuania Banks [#integrate-lithuania-banks]

Choose the integration that fits your checkout.

### [Orders v2 API](/lithuania-banks/orders-v2-api/)

Create orders on your server and redirect the buyer to Lithuania Banks for approval.

### [JavaScript SDK](/lithuania-banks/js-sdk/)

Use the JavaScript SDK to check eligibility, render the Lithuania Banks button, and start the payment flow.

## Next steps [#next-steps]

* [Integrate Lithuania Banks using the Orders v2 API](/lithuania-banks/orders-v2-api/)
* [Integrate Lithuania Banks using the JavaScript SDK](/lithuania-banks/js-sdk/)

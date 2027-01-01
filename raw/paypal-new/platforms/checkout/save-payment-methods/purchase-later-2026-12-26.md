<!-- Source URL: https://developer.paypal.com/platforms/checkout/save-payment-methods/purchase-later.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Save payment methods for purchase later
description: Save PayPal, Venmo, and credit or debit cards to charge payers
  later, with the JavaScript SDK or the Payment Method Tokens API.
---

# Save payment methods for purchase later (/platforms/checkout/save-payment-methods/purchase-later)



Save payment methods to charge payers after a set amount of time. For example, you can offer a free trial and charge payers after the trial expires. Payers don't need to be present when charged. Payers don't need to check out.

> **JavaScript SDK**
>
> Integrate client-side or server-side. This integration supports PayPal, Venmo, and credit or debit cards.
>
> [Save with the JavaScript SDK](/platforms/checkout/save-payment-methods/purchase-later/js-sdk/cards/)

> **Payment Method Tokens API**
>
> Integrate server-side. This integration supports PayPal, Venmo, and credit or debit cards.
>
> [Save with the Payment Method Tokens API](/platforms/checkout/save-payment-methods/purchase-later/payment-tokens-api/cards/)

## JavaScript SDK best practice [#javascript-sdk-best-practice]

If you have a [client-side integration](/platforms/checkout/standard/), you can only save PayPal Wallets. We recommend a [client-side and server-side integration](/platforms/checkout/advanced/) to save more payment methods.

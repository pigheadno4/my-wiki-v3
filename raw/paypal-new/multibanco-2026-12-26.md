<!-- Source URL: https://developer.paypal.com/multibanco.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Accept Multibanco payments
description: Integrate Multibanco, an interbank network in Portugal, to process
  payments for your customers through PayPal.
---

# Accept Multibanco payments (/multibanco)



Offer Multibanco at checkout with the JavaScript SDK or the Orders v2 API. Multibanco is an interbank network in Portugal.

| Country         | Payment type | Payment flow | Currency | Maximum amount | Refunds        |
| --------------- | ------------ | ------------ | -------- | -------------- | -------------- |
| Portugal (`PT`) | Voucher      | Redirect     | `EUR`    | 99,999.99      | Not applicable |

## How it works [#how-it-works]

<img src="https://www.paypalobjects.com/ppdevdocs/img/docs/apm/unbranded-flow-non-instant.svg" alt="Alternative,payment,methods,diagram" />

The payment flow has these steps:

1. The buyer chooses to pay with Multibanco.
2. The buyer provides their first name and last name.
3. The payment instruction is presented to the buyer.
4. The buyer completes the payment through online banking or at a Multibanco ATM.
5. The merchant receives the successful payment completion webhook notification and PayPal moves the funds to the merchant account.
6. The merchant ships the goods.

## Integration methods [#integration-methods]

> **Info:**
>
> ### JavaScript SDK [#javascript-sdk]
>
> Use PayPal-hosted UI components called payment fields to collect payment information for alternative payment methods.
>
> [Integrate using JS SDK](/sdk/multibanco)

> **Info:**
>
> ### Orders v2 API [#orders-v2-api]
>
> Integrate directly using the Orders v2 API to fully customize the checkout experience.
>
> [Integrate using Orders v2 API](/api/orders-v2/multibanco)

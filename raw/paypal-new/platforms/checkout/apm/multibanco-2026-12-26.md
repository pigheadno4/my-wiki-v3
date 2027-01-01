<!-- Source URL: https://developer.paypal.com/platforms/checkout/apm/multibanco.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Accept Multibanco payments
---

# Accept Multibanco payments (/platforms/checkout/apm/multibanco)



Multibanco is an interbank network in Portugal.

| Country         | Payment type | Payment flow | Currency | Maximum amount | Refunds |
| --------------- | ------------ | ------------ | -------- | -------------- | ------- |
| Portugal (`PT`) | voucher      | redirect     | `EUR`    | 99,999.99      | N/A     |

## How it works [#how-it-works]

<img src="https://www.paypalobjects.com/ppdevdocs/img/docs/apm/unbranded-flow-non-instant.svg" alt="Alternative,payment,methods,diagram" />

1. The buyer chooses to pay with Multibanco.
2. The buyer provides their first name and last name.
3. The payment instruction is presented to the buyer.
4. The buyer completes the payment via online banking or at a Multibanco ATM.
5. The merchant receives the successful payment completion webhook notification and PayPal moves the funds to the merchant account.
6. The merchant ships the goods.

## Integration methods [#integration-methods]

> **Info:**
>
> ### JavaScript SDK [#javascript-sdk]
>
> Merchants can use PayPal-hosted UI components called payment fields to collect payment information for alternative payment methods.
>
> [Integrate with JS SDK](/platforms/checkout/apm/multibanco/js-sdk/)

> **Info:**
>
> ### Orders REST API [#orders-rest-api]
>
> Integrate directly with the Orders API to fully customize the checkout experience.
>
> [Integrate with Orders API](/platforms/checkout/apm/multibanco/orders-api/)

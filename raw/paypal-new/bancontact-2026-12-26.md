<!-- Source URL: https://developer.paypal.com/bancontact.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Accept Bancontact payments
description: Accept Bancontact payments in Belgium to pay directly through major
  Belgian banks.
---

# Accept Bancontact payments (/bancontact)



Offer Bancontact at checkout with the JavaScript SDK or the Orders v2 API. Bancontact is the most widely used, accepted and trusted electronic payment method in Belgium, with over 15 million Bancontact cards issued, and 150,000 online transactions processed a day. Buyers can pay directly through the online payment systems of all major Belgian banks. Customers with a Bancontact-branded payment card can use Bancontact to pay. Bancontact cards are issued by more than 20 Belgian banks and exist solely in Belgium.

| Countries      | Payment type  | Payment flow | Currencies | Minimum amount | Refunds         |
| -------------- | ------------- | ------------ | ---------- | -------------- | --------------- |
| Belgium `(BE)` | bank redirect | redirect     | `EUR`      | 1 `EUR`        | Within 180 days |

## How it works [#how-it-works]

<img src="https://www.paypalobjects.com/ppdevdocs/img/docs/apm/unbranded-flow.svg" alt="Alternative,payment,methods,diagram" />

The payment flow has these steps:

1. Your checkout page offers alternative payment methods.
2. The buyer provides their personal details and selects an alternative payment method from your checkout page.
3. The buyer is transferred from your checkout page to the third-party bank to confirm the purchase.
4. The buyer authorizes and confirms payment.
5. The buyer returns to your site to see confirmation of purchase.
6. The merchant initiates completion of payment. PayPal moves the funds to the merchant. The transaction shows in your PayPal account with the payment method the buyer used.

## Eligibility [#eligibility]

Review these eligibility requirements before you integrate:

* Available to merchants in all countries except Russia, Japan, and Brazil.
* Billing agreements, multiple seller payments, and shipping callbacks are not supported.
* Supports order capture only. Order authorization is not supported. See [authorized and captured payments](/api/nvp-soap/paypal-payments-pro/integration-guide/authorizations) for details.
* Chargebacks are not supported.
* Transactions must be online purchases (buy online, pay in-store is not supported).

## Integration methods [#integration-methods]

> **Info:**
>
> ### JavaScript SDK [#javascript-sdk]
>
> Use PayPal-hosted UI components called payment fields to collect payment information for alternative payment methods.
>
> [Integrate using JS SDK](/sdk/bancontact)

> **Info:**
>
> ### Orders v2 API [#orders-v2-api]
>
> Integrate directly using the Orders v2 API to fully customize the checkout experience.
>
> [Integrate using Orders v2 API](/api/orders-v2/bancontact)

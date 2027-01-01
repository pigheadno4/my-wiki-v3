<!-- Source URL: https://developer.paypal.com/payment-methods/auth-honor.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Authorization and honor period
description: Understand PayPal's authorization and honor period for two-step
  payments, including capture timing, reauthorization, and partial captures.
---

# Authorization and honor period (/payment-methods/auth-honor)



PayPal Checkout supports both one-step and two-step payment flows. In a two-step flow, you first authorize a payment to place a hold on funds, then capture the payment later when you're ready to settle. This approach is common for merchants who need to verify inventory, confirm shipping, or perform fraud checks before finalizing a transaction.

## When to use two-step payments [#when-to-use-two-step-payments]

Two-step payments are designed for merchants who fulfill orders after the point of sale — such as e-commerce businesses that ship physical goods, service providers who confirm availability before charging, or marketplaces that need to validate seller readiness. If you collect payment and deliver value simultaneously (digital downloads, in-person transactions), use the default one-step payment flow instead.

## Authorization and capture periods [#authorization-and-capture-periods]

When you authorize a payment, PayPal places a hold on the buyer's funds for a **29-day authorization period**. Within this period, there is a **3-day honor period** starting from the authorization date. PayPal recommends capturing funds within this 3-day honor period for the highest likelihood of success. After the honor period expires, capture success depends on risk assessment and fund availability on the buyer's payment method.

### Key concepts [#key-concepts]

* **Authorization** — Places a hold on the buyer's funds. Valid for 29 days.
* **Honor period** — The first 3 days of an authorization, during which capture success rates are highest.
* **Reauthorization** — Generates a new authorization ID and restarts the honor period. Available after the initial honor period expires, within the 29-day window.
* **Capture** — Settles the payment by collecting the authorized funds.

### Reauthorization [#reauthorization]

After the initial 3-day honor period expires, you can issue multiple reauthorizations within the 29-day authorization window. Each reauthorization generates a new authorization ID and restarts the honor period. Perform any subsequent capture against the new authorization ID, not the original.

> **Warning:** If you reauthorize late in the 29-day window, the honor period is limited to the remaining days. For example, a reauthorization on day 27 gives you only 2 days of honor period before the authorization expires.

| Day | Action            | Authorization period | Honor period |
| --- | ----------------- | -------------------- | ------------ |
| 1   | Authorization     | Begins 29-day window | Days 1-3     |
| 4   | Reauthorization 1 | Within 29-day window | Days 4-7     |
| 8   | Reauthorization 2 | Within 29-day window | Days 8-11    |

### Capture rules [#capture-rules]

* You can capture less than or equal to the full authorized amount for any payment type.
* You can capture up to 115% or $75 USD more than the original authorized amount, whichever is less.
* Partial captures are supported during a single authorization period. For PayPal payment authorizations, you must enable partial capture on your PayPal account.

> **Note:** Buyers and merchants cannot close accounts that have authorized but uncaptured payments. You can also authorize payments for orders, which verifies fund availability without placing a hold.

## See also [#see-also]

* [Set up payments](/platforms/checkout/standard/)
* [Authorize a payment now and capture funds later](/v5/checkout/auth-capture/)

## Resources [#resources]

* [Orders API reference](/api/orders/v2) — Full API reference for creating and managing orders.
* [Payments API reference](/api/payments/v2) — API reference for authorizing and capturing payments.

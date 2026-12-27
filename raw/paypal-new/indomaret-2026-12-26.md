<!-- Source URL: https://developer.paypal.com/indomaret.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Indomaret cash payments
description: Check eligibility by country and currency, and see how an Indomaret
  order moves from checkout to capture.
---

# Indomaret cash payments (/indomaret)



Decide whether to offer Indomaret in your checkout by reviewing eligibility, order states, and limits. Indomaret is a cash payment method for online purchases in Indonesia. The payer gets a payment code at checkout and pays it in cash at a participating Indomaret convenience store. Sellers receive the payment through PayPal.

Many payers in Indonesia prefer to pay for online purchases with cash. Indomaret gives them a way to do that. You add Indomaret as a payment option. PayPal generates the payment code, captures the payment after the payer pays in store, and sends you a webhook event.

## Eligibility [#eligibility]

Indomaret applies to ecommerce payments that meet all of the following conditions:

| Requirement                | Value                                                                |
| -------------------------- | -------------------------------------------------------------------- |
| Payer country              | Indonesia (`ID`)                                                     |
| Seller countries           | Australia (`AU`), Canada (`CA`), Mexico (`MX`), United States (`US`) |
| Currency                   | `IDR`                                                                |
| Settlement currency        | `USD`                                                                |
| Payment intent             | `CAPTURE`                                                            |
| Integration options        | Orders v2 API, JavaScript SDK                                        |
| Settlement period          | 3 days after the transaction (T+3)                                   |
| Required payer information | Country code, email address, full name, and phone number             |
| Refunds                    | Not supported                                                        |
| Disputes                   | Not supported                                                        |
| Vaulting                   | None                                                                 |

Indomaret is a push payment method. The payer starts each payment, and you can't pull money from the payer later. Each payment needs a new payment code, so the payer can't save Indomaret to the vault. One-click checkout, subscriptions, and saved payment methods aren't available.

## How it works [#how-it-works]

An Indomaret order passes through states that you can read from the Orders v2 API and from webhooks.

| State                 | What it means                                                          | How you see it                                                                                  |
| --------------------- | ---------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| Payer action required | PayPal created the order. The payer hasn't paid the code in store.     | The create order response returns the `PAYER_ACTION_REQUIRED` status and a `payer-action` link. |
| Paid and captured     | The payer paid at an Indomaret store, and PayPal captured the payment. | The `PAYMENT.CAPTURE.COMPLETED` webhook. The capture has the `COMPLETED` status.                |
| Declined              | The capture failed.                                                    | The `PAYMENT.CAPTURE.DECLINED` webhook. The capture has the `DECLINED` status.                  |

Three rules hold for every Indomaret order:

* PayPal captures the payment when the payer pays in store. There is no separate authorize and capture step.
* The payer doesn't pay on your site, so don't build your success path around a return URL.
* The webhook is the authoritative result. The payer pays offline, so confirmation is asynchronous.

## Refunds [#refunds]

Indomaret doesn't support refunds through PayPal. Handle returns outside the payment method.

## Disputes [#disputes]

Indomaret doesn't support disputes or chargebacks. A payment is final after the payer pays in store.

## Next steps [#next-steps]

* [Integrate Indomaret using the Orders v2 API](/indomaret/orders-v2-api): Create an order, send the payer to the payment code, and confirm the payment from your server.
* [Integrate Indomaret using the JavaScript SDK](/indomaret/js-sdk): Render the Indomaret button and payment field in your checkout page.

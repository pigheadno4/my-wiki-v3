<!-- Source URL: https://developer.paypal.com/indonesia-banks.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Indonesia Banks
description: Learn how Indonesia Banks bank transfer payments work with PayPal,
  which countries and currencies it supports, and how an order moves from
  checkout to capture.
---

# Indonesia Banks (/indonesia-banks)



Decide whether to offer Indonesia Banks in your checkout by reviewing eligibility, order states, and limits. Indonesia Banks is a bank transfer payment method for online purchases in Indonesia. The payer gets a payment code, also called a virtual account number, at checkout. The payer pays the code through internet banking or at an ATM of a participating bank. Sellers receive the payment through PayPal.

Add Indonesia Banks as a payment option in your checkout. PayPal generates the payment code, captures the payment after the payer pays, and sends you a webhook event.

Supported banks include Bank Danamon, Bank Mandiri, Bank Negara Indonesia, CIMB Niaga, Permata Bank, and Maybank Indonesia. Supported ATM networks include Alto, Bersama, and Prima.

## Eligibility [#eligibility]

Indonesia Banks applies to ecommerce payments that meet all of the following conditions:

| Requirement                | Value                                                                                                                                                                                                                                                                                                                      |
| -------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Payer country              | Indonesia (`ID`)                                                                                                                                                                                                                                                                                                           |
| Seller countries           | Australia, Austria, Belgium, Bulgaria, Canada, Cyprus, Czechia, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Ireland, Italy, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Mexico, Netherlands, Norway, Poland, Portugal, Romania, Slovakia, Slovenia, Spain, Sweden, United Kingdom, United States |
| Currency                   | `IDR`                                                                                                                                                                                                                                                                                                                      |
| Settlement currency        | `USD`                                                                                                                                                                                                                                                                                                                      |
| Payment intent             | `CAPTURE`                                                                                                                                                                                                                                                                                                                  |
| Authentication method      | Redirect (`REDIRECT`)                                                                                                                                                                                                                                                                                                      |
| Integration options        | Orders v2 API, JavaScript SDK                                                                                                                                                                                                                                                                                              |
| Settlement period          | 3 days after the transaction (T+3)                                                                                                                                                                                                                                                                                         |
| Required payer information | Country code, email address, full name, and phone number                                                                                                                                                                                                                                                                   |
| Refunds                    | Not supported                                                                                                                                                                                                                                                                                                              |
| Disputes                   | Not supported                                                                                                                                                                                                                                                                                                              |
| Vaulting                   | Not supported                                                                                                                                                                                                                                                                                                              |

Indonesia Banks is a push payment method. The payer starts each payment, and you can't collect money from the payer's account later. Each payment needs a new payment code, so the payer can't save Indonesia Banks to the vault. One-click checkout, subscriptions, and saved payment methods aren't available.

## How it works [#how-it-works]

An Indonesia Banks order passes through states that the Orders v2 API and webhooks show.

| State                 | What it means                                             | How you see it                                                                                  |
| --------------------- | --------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| Payer action required | PayPal created the order. The payer hasn't paid the code. | The create order response returns the `PAYER_ACTION_REQUIRED` status and a `payer-action` link. |
| Paid and captured     | The payer paid the code, and PayPal captured the payment. | The `PAYMENT.CAPTURE.COMPLETED` webhook. The capture has the `COMPLETED` status.                |
| Declined              | The capture failed.                                       | The `PAYMENT.CAPTURE.DECLINED` webhook. The capture has the `DECLINED` status.                  |

Three rules hold for every Indonesia Banks order:

* PayPal captures the payment when the payer pays the code. There is no separate authorize and capture step.
* The payer pays through internet banking or at an ATM, so don't build your success path around a return URL.
* The webhook is the authoritative result. The payer pays away from your site, so confirmation is asynchronous.

## Refunds [#refunds]

Indonesia Banks doesn't support refunds through PayPal. Handle returns outside the payment method.

## Disputes [#disputes]

Indonesia Banks doesn't support disputes or chargebacks. A payment is final after the payer pays the code.

## Next steps [#next-steps]

* [Integrate Indonesia Banks using the Orders v2 API](/indonesia-banks/orders-v2-api): Create an order, send the payer to Indonesia Banks, and confirm the payment from your server.
* [Integrate Indonesia Banks using the JavaScript SDK](/indonesia-banks/js-sdk): Render the Indonesia Banks button and payment field in your checkout page.

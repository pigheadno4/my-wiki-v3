<!-- Source URL: https://developer.paypal.com/paysafecard.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: PaysafeCard
description: PaysafeCard helps payers pay online with a prepaid PIN. See where
  it's available, how the payer, seller, PayPal, and PaysafeCard work together,
  and how an order moves from checkout to capture.
---

# PaysafeCard (/paysafecard)



PaysafeCard is a prepaid payment method for ecommerce. The payer buys a prepaid card with a PIN at a sales outlet or online, and then enters the PIN at checkout to pay. Sellers receive the payment through PayPal.

Add PaysafeCard as a payment option in your checkout. The payer selects PaysafeCard and approves the payment in PaysafeCard. PayPal handles the order and the capture through the same APIs that you use for other payment methods.

## Eligibility [#eligibility]

PaysafeCard applies to ecommerce payments that meet all of the following conditions:

| Requirement         | Value                                                                |
| ------------------- | -------------------------------------------------------------------- |
| Payer countries     | [37 countries](#payer-countries)                                     |
| Seller countries    | Australia (`AU`), Canada (`CA`), Mexico (`MX`), United States (`US`) |
| Currencies          | `AUD`, `CAD`, `CHF`, `EUR`, `GBP`, `NOK`, `PLN`, `RON`, `SEK`, `USD` |
| Payment intent      | `CAPTURE`                                                            |
| Payment flow        | Redirect                                                             |
| Integration options | Orders v2 API, JavaScript SDK                                        |
| Settlement period   | 3 days after the transaction                                         |
| Refunds             | Full, partial, and multiple refunds within 45 days of the capture    |
| Vaulting            | Not supported                                                        |

PaysafeCard is a push payment method. The payer approves each payment, and you can't collect money from the payer later. Because the payer can't save PaysafeCard to the vault, one-click checkout and saved payment methods aren't available.

### Payer countries [#payer-countries]

Payers in the following countries can pay with PaysafeCard: Austria, Australia, Belgium, Bulgaria, Canada, Croatia, Cyprus, Czechia, Denmark, Finland, France, Georgia, Germany, Gibraltar, Greece, Hungary, Ireland, Italy, Liechtenstein, Lithuania, Luxembourg, Malta, Mexico, Netherlands, New Zealand, Norway, Peru, Poland, Portugal, Romania, Slovakia, Slovenia, Spain, Sweden, Switzerland, United Kingdom, and Uruguay.

## How it works [#how-it-works]

A PaysafeCard payment involves four parties:

| Party       | Role                                                                                                        |
| ----------- | ----------------------------------------------------------------------------------------------------------- |
| Payer       | Selects PaysafeCard at checkout and approves the payment in PaysafeCard.                                    |
| Seller      | Offers PaysafeCard at checkout, creates the order, and fulfills it after PayPal confirms the capture.       |
| PayPal      | Creates the order, sends the payer to PaysafeCard, captures the payment after approval, and sends webhooks. |
| PaysafeCard | Authenticates the payer and records the payer's approval.                                                   |

<img src="https://www.paypalobjects.com/devdoc/img/docs/apm/unbranded-flow.svg" alt="The PaysafeCard payment process starts when a payer selects PaysafeCard on your checkout page. Your server creates an order with PayPal, and the payer approves the payment in PaysafeCard. The payer returns to your site, and PayPal sends a webhook that confirms the payment." />

A PaysafeCard order passes through states that the Orders v2 API and webhooks show.

| State                 | What it means                                                    | How you see it                                                                                  |
| --------------------- | ---------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| Payer action required | PayPal created the order. The payer hasn't approved the payment. | The create order response returns the `PAYER_ACTION_REQUIRED` status and a `payer-action` link. |
| Approved and captured | The payer approved the payment, and PayPal captured it.          | The `PAYMENT.CAPTURE.COMPLETED` webhook. The capture has the `COMPLETED` status.                |
| Declined              | The capture failed.                                              | The `PAYMENT.CAPTURE.DECLINED` webhook. The capture has the `DECLINED` status.                  |

Keep these rules in mind for every PaysafeCard order:

* PayPal captures the payment when the payer approves it. PayPal doesn't use a separate authorization step.
* Use the webhook to confirm the result. The payer approves in PaysafeCard, which can happen after they close your checkout page. Don't rely on the return to your site to confirm payment.

## Refunds [#refunds]

PaysafeCard supports full, partial, and multiple refunds within 45 days of the capture. Use the `refund` link in the capture to refund a payment.

## Next steps [#next-steps]

* [Integrate PaysafeCard using the Orders v2 API](/paysafecard/orders-api): Create, redirect, and confirm a payment from your server.
* [Integrate PaysafeCard using the JavaScript SDK](/paysafecard/js-sdk): Render the PaysafeCard button and payment field in your checkout page.

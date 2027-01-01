<!-- Source URL: https://developer.paypal.com/verkkopankki.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Verkkopankki
description: Learn where Verkkopankki is available, how the payer, seller,
  PayPal, and Verkkopankki work together, and how an order moves from checkout
  to capture.
---

# Verkkopankki (/verkkopankki)



Verkkopankki, also known as online banking in Finland, is an online bank transfer payment method. When a payer in Finland selects Verkkopankki at checkout, your page redirects them to approve the payment with their bank. The payer then returns to your site, and you receive the payment through PayPal.

Payers in Finland expect to pay with the online bank they already use. Verkkopankki gives them that option. The payer selects Verkkopankki at checkout and approves the payment with their bank. You add Verkkopankki as a payment option, and PayPal handles the order and the capture through the same APIs that you use for other payment methods.

## Eligibility [#eligibility]

Verkkopankki applies to ecommerce payments that meet all of the following conditions:

| Requirement         | Value                                                         |
| ------------------- | ------------------------------------------------------------- |
| Payer country       | Finland (`FI`)                                                |
| Seller countries    | 33 countries, listed in [Seller countries](#seller-countries) |
| Currency            | `EUR`                                                         |
| Payment intent      | `CAPTURE`                                                     |
| Payment flow        | Redirect                                                      |
| Integration options | Orders v2 API, JavaScript SDK                                 |
| Settlement period   | 3 days after the transaction (T+3)                            |
| Vaulting            | None                                                          |

Verkkopankki doesn't support vaulting, so one-click checkout and saved payment methods aren't available.

### Seller countries [#seller-countries]

Sellers in the following countries can accept Verkkopankki: Australia, Austria, Belgium, Bulgaria, Canada, Cyprus, Czechia, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Ireland, Italy, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Mexico, Netherlands, Norway, Poland, Portugal, Romania, Slovakia, Slovenia, Spain, Sweden, United Kingdom, and United States.

## How it works [#how-it-works]

A Verkkopankki payment involves four parties. Each party has a separate job.

| Party        | Role                                                                                                                                        |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------- |
| Payer        | Selects Verkkopankki at checkout and approves the payment with their bank.                                                                  |
| Seller       | Offers Verkkopankki at checkout, creates the order, and fulfills it after PayPal confirms the capture.                                      |
| PayPal       | Creates the order, sends the payer to Verkkopankki, captures the payment after approval, and sends webhooks. PayPal also processes refunds. |
| Verkkopankki | Authenticates the payer and records the payer's approval.                                                                                   |

<img src="https://www.paypalobjects.com/devdoc/img/docs/apm/unbranded-flow.svg" alt="The Verkkopankki payment process starts when a payer selects Verkkopankki on your checkout page. Your server creates an order with PayPal, and the payer approves the payment in Verkkopankki. The payer returns to your site, and PayPal sends a webhook that confirms the payment." />

A Verkkopankki order passes through states that you can read from the API and from webhooks.

| State                 | What it means                                                    | How you see it                                                                                  |
| --------------------- | ---------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| Payer action required | PayPal created the order. The payer hasn't approved the payment. | The create order response returns the `PAYER_ACTION_REQUIRED` status and a `payer-action` link. |
| Approved and captured | The payer approved the payment, and PayPal captured it.          | The `PAYMENT.CAPTURE.COMPLETED` webhook. The capture has the `COMPLETED` status.                |
| Declined              | The capture failed.                                              | The `PAYMENT.CAPTURE.DECLINED` webhook. The capture has the `DECLINED` status.                  |

Two rules hold for every Verkkopankki order:

* PayPal captures the payment when the payer approves it. There is no separate authorize and capture step.
* The webhook is the authoritative result. The payer approves with their bank, which can happen after they close your checkout page. Treat the return to your site as a hint only.

## Refunds [#refunds]

Verkkopankki supports full, partial, and multiple refunds within 14 days of the capture. Use the `refund` link in the capture to refund a payment.

## Next steps [#next-steps]

* [Integrate Verkkopankki using the Orders v2 API](/verkkopankki/orders-api): Create, redirect, and confirm a payment from your server.
* [Integrate Verkkopankki using the JavaScript SDK](/verkkopankki/js-sdk): Render the Verkkopankki button and payment field in your checkout page.

---
title: "Stripe.js browser Payment Intents"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/js/payment_intents"
raw_files:
  - "stripe-js-payment-intents-2026-11-07.md"
tags: [stripe, stripe-js, payment-intents, elements, payment-methods, next-actions]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] chapter covers browser confirmation, retrieval, bank account collection and verification, and next actions for [[stripe-payment-intents|PaymentIntents]]. See the [[source-stripe-js#Direct PaymentIntent and SetupIntent browser methods|Stripe.js browser reference]] for related families and the [[source-stripe-finalize-payments-server#2026-05-11 payment variant|server-first payment guide]] for its submission and server-confirmation sequence. For separate payment method setup flows, see the [[stripe-setup-intents#Lifecycle and confirmation|SetupIntent lifecycle and confirmation reference]]. This chapter records archived interface behavior. Use [[stripe-payment-intents#Webhook Events|verified payment events]] for fulfillment.

- [[source-stripe-js-setup-intents]] — November 2026 Stripe guide — Setup Intents.

## Generic Payment Element or manual confirmation

`stripe.confirmPayment` takes Payment Element data from `elements` or manual data through `confirmParams`. Deferred collection before Intent creation requires both `elements` and the resulting Intent's `clientSecret`. Otherwise `elements` is required without a separately supplied secret and `clientSecret` is required if the supplied Elements instance lacks one. `confirmParams` passes through Payment Intents API parameters except `setup_future_usage`. A previously collected `confirmation_token` or `payment_method` ID is each mutually exclusive with `elements`. See raw lines 12–53.

- With a shipping-mode Address Element, supplied `confirmParams.shipping` values override collected shipping values after merging. With billing data, Element-collected values take precedence over supplied `payment_method_data.billing_details`. Supply required billing values in `billing_details` when the corresponding individual billing fields are set to `never` in the Payment Element's `fields` options. An explicit `payment_method_data.allow_redisplay` overrides the Elements-derived value. See lines 42–69.
- Successful confirmation redirects to `return_url` by default. With `redirect: 'if_required'`, the redirect applies to redirect-based methods, and successful non-redirect confirmation resolves with `{paymentIntent}`. The archive describes the return URL's Intent ID and client-secret query parameters as inputs for status retrieval. See lines 36–41 and 70–75.

- [[raw/stripe-js-payment-intents-confirm-payment-2026-11-07]] — November 2026 raw reference — Confirm a payment.

## Selected method contracts

- **Card.** `confirmCardPayment` can create and attach a method or use an existing or already-attached method. It documents an available-network choice at confirm time, optional CVC recollection via a `cardCvc` Element for an existing method, and `handleActions: false` for manual or deferred next actions instead of default handling. Card reuse accepts `on_session` or `off_session`. See raw lines 87–214.
- **BECS and direct SEPA Debit.** Their method-specific reuse options accept only `off_session`. With a Customer on the Intent, attachment occurs when the payment enters `processing`. The Element and self-collected variants require name and email. See lines 685–794 and 2662–2770.
- **Derived SEPA via iDEAL or Sofort.** To create the derived SEPA Direct Debit method, use `setup_future_usage: 'off_session'` and set a Customer on the Intent. Both the iDEAL Element and self-collected bank variants and Sofort's collected-data variant require billing details with name and email under that setting. The existing-method variants document the Customer and reuse setting separately without specifying those billing fields. See lines 1553–1651 and 2797–2864.
- **Boleto.** November's private-beta description sets `handleActions: false` and leaves next actions such as displaying Boleto details to the integration. The separate [[source-stripe-boleto-accept-payment#November 2026 Stripe.js Boleto browser confirmation|Boleto source]] retains that wording alongside the May guide's default modal and optional manual display. See lines 917–1014, especially 945–949.
- **Customer Balance.** Confirmation returns `succeeded` when the balance covers the amount and ignores funding type. Insufficient balance without `funding_type` returns `requires_payment_method`. Insufficient balance with funding type returns `requires_action` and `next_action.display_bank_transfer_instructions`. Always send `handleActions: false`. See lines 1015–1082 and the [[source-stripe-js#November 2026 Customer Balance browser confirmation|browser funding option and transfer type reference]].
- **PayPal.** `confirmPayPalPayment` requires `return_url` for a new PayPal method. It is optional for a method previously set up through a SetupIntent or a PaymentIntent with `setup_future_usage`. See lines 2366–2435, especially 2387–2414.

- [[raw/stripe-js-payment-intents-confirm-paypal-payment-2026-11-07]] — November 2026 raw reference — Confirm a PayPal payment.

- [[raw/stripe-js-payment-intents-confirm-sepa-debit-payment-2026-11-07]] — November 2026 raw reference — Confirm a SEPA Debit payment.

- [[raw/stripe-js-payment-intents-confirm-sofort-payment-2026-11-07]] — November 2026 raw reference — Confirm a Sofort payment.

- [[raw/stripe-js-payment-intents-payment-method-2026-11-07]] — November 2026 raw reference — Confirm a PaymentIntent by payment method.

## Redirects, vouchers, QR and polling

| Browser action | Archive locator |
| --- | --- |
| Authorization redirect with method-specific manual handling | Affirm 419–517, Afterpay Clearpay 518–607, Alipay 608–684, Bancontact 795–879, EPS 1173–1256, FPX 1257–1359, giropay 1360–1443, GrabPay 1444–1526, iDEAL 1527–1666, Klarna 1667–1744, MobilePay 1932–1996, Przelewy24 2160–2244, Pay by Bank 2245–2293, Sofort 2771–2879, Sunbit 2880–2964, TWINT 2965–3055 and Zip 3186–3275. |
| Voucher handling | Konbini 1745–1856, Multibanco 1997–2076 and OXXO 2077–2159 allow manual handling with `handleActions: false`. Multibanco and OXXO show a voucher modal with default handling. |
| QR or wallet next action | Cash App Pay 1096–1172 can leave QR display or authorization redirect to the application. PayNow 2294–2365, Pix 2517–2589, PromptPay 2590–2661 and WeChat Pay 3114–3185 each describe QR display or manual handling. |
| Waiting for authorization and polling | BLIK 880–916 can leave confirmation result handling to the application. MB WAY 1857–1931 and PayTo 2436–2516 offer manual polling, with the PayTo wait including agreement and fund transfer. UPI 3056–3113 describes a wait of up to five minutes for mobile authentication and optional manual polling. |

In the authorization redirect sections, the November Alipay and MobilePay paragraphs link their manual instructions to iDEAL, and giropay links to FPX (raw lines 639, 1391 and 1964). These are archived external cross-links. For Pay by Bank product availability, the separately dated [[source-stripe-pay-by-bank|method overview]] distinguishes the one-off path and the Bacs-backed private preview.

- [[raw/stripe-js-payment-intents-confirm-mobilepay-payment-2026-11-07]] — November 2026 raw reference — Confirm a MobilePay payment.

- [[raw/stripe-js-payment-intents-confirm-multibanco-payment-2026-11-07]] — November 2026 raw reference — Confirm a Multibanco payment.

- [[raw/stripe-js-payment-intents-confirm-oxxo-payment-2026-11-07]] — November 2026 raw reference — Confirm an Oxxo payment.

- [[raw/stripe-js-payment-intents-confirm-p24-payment-2026-11-07]] — November 2026 raw reference — Confirm a Przelewy24 payment.

- [[raw/stripe-js-payment-intents-confirm-pay-by-bank-payment-2026-11-07]] — November 2026 raw reference — Confirm a Pay by Bank payment.

- [[raw/stripe-js-payment-intents-confirm-paynow-payment-2026-11-07]] — November 2026 raw reference — Confirm a PayNow payment.

- [[raw/stripe-js-payment-intents-confirm-payto-payment-2026-11-07]] — November 2026 raw reference — Confirm a PayTo payment.

- [[raw/stripe-js-payment-intents-confirm-pix-payment-2026-11-07]] — November 2026 raw reference — Confirm a Pix payment.

- [[raw/stripe-js-payment-intents-confirm-promptpay-payment-2026-11-07]] — November 2026 raw reference — Confirm a PromptPay payment.

- [[raw/stripe-js-payment-intents-confirm-sunbit-payment-2026-11-07]] — November 2026 raw reference — Confirm a Sunbit payment.

- [[raw/stripe-js-payment-intents-confirm-twint-payment-2026-11-07]] — November 2026 raw reference — Confirm a TWINT payment.

- [[raw/stripe-js-payment-intents-confirm-upi-payment-2026-11-07]] — November 2026 raw reference — Confirm a UPI payment.

- [[raw/stripe-js-payment-intents-confirm-wechat-pay-payment-2026-11-07]] — November 2026 raw reference — Confirm a WeChat Pay payment.

- [[raw/stripe-js-payment-intents-confirm-zip-payment-2026-11-07]] — November 2026 raw reference — Confirm an Zip payment.

- [[raw/stripe-js-payment-intents-payment-method-2026-11-07]] — November 2026 raw reference — Confirm a PaymentIntent by payment method.

## Retrieve, verify and complete next actions

- **Retrieve.** `retrievePaymentIntent` uses the Intent's client secret. See raw lines 3276–3290.
- **ACH bank collection and confirmation.** `collectBankAccountForPayment` opens a collection and verification modal and attaches the PaymentMethod to the Intent. Billing name is required, and email enables mandate and microdeposit messages. `confirmUsBankAccountPayment` records authorization in a separate step and also documents existing-method and self-collected alternatives. `confirmAcssDebitPayment` has its own bank verification and hosted mandate modal, including an optional `skipMandate` setting. See lines 215–418 and 3389–3431.
- **ACH and ACSS microdeposit verification.** `verifyMicrodepositsForPayment` requires an Intent in `requires_action` with `next_action.type` equal to `verify_with_microdeposits`. The capture lists two positive cent amounts or a six-character descriptor code beginning with `SM`. Failure can arrive synchronously as an error or asynchronously as `payment_intent.payment_failed`. See lines 3291–3318. The [[source-stripe-api-payment-intents-verify-microdeposits#Overview|REST verification endpoint]] has its own request contract.
- **Post-confirmation action methods.** `handleNextAction({clientSecret})` is the browser step in the server-first flow. Depending on the action, the customer may return via the `return_url` supplied at confirmation. `handleCardAction(clientSecret)` is the manual card confirmation method. Both throw outside `requires_action` in this capture. See lines 3336–3388.
- **Radar Session.** `createRadarSession()` associates browser information with a Radar Session ID. The capture recommends continuing without the ID if creation fails, so the call does not block the payment flow. See lines 3319–3335.

- [[raw/stripe-js-payment-intents-confirm-us-bank-account-payment-2026-11-07]] — November 2026 raw reference — Confirm an ACH Direct Debit payment.

- [[raw/stripe-js-payment-intents-create-radar-session-2026-11-07]] — November 2026 raw reference — Create a Radar session.

- [[raw/stripe-js-payment-intents-handle-card-action-2026-11-07]] — November 2026 raw reference — Handle a card action.

- [[raw/stripe-js-payment-intents-handle-next-action-2026-11-07]] — November 2026 raw reference — Handle a next action.

- [[raw/stripe-js-payment-intents-retrieve-payment-intent-2026-11-07]] — November 2026 raw reference — Retrieve a PaymentIntent.

- [[raw/stripe-js-payment-intents-verify-microdeposits-for-payment-2026-11-07]] — November 2026 raw reference — Verify with micro-deposits for payment.

## Raw Sources

- [[raw/stripe-js-payment-intents-2026-11-07|Stripe.js Payment Intents chapter (2026-11-07)]]

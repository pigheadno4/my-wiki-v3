---
title: "Stripe Terminal: Refunds and Cancellations"
type: concept
category: technology
tags: [stripe, stripe-terminal, refunds, cancellations, interac, payment-intents]
---

## Definition

Stripe Terminal supports two post-payment reversal flows: canceling pre-capture PaymentIntents (releases the hold) and refunding captured charges (returns funds to the cardholder). The right approach depends on whether the PaymentIntent has been captured.

## Canceling Payments (Pre-Capture)

**When to use**: A confirmed `card_present` PaymentIntent can be canceled while authorized and uncaptured. Check its capture state after confirmation.

**Available on**: Visa, Mastercard, Amex, Discover, girocard.

**Single-message Interac and eftpos.** The May guide describes automatic capture when the payment is routed over Interac or eftpos. These routes have no separate manual capture window. Check the actual capture state and use the refund flow after capture.

**How to cancel**:
- **Client-side** (iOS/Android/React Native SDKs): `cancelPaymentIntent`
- **Server-side** (required for JS SDK and server-driven; optional for other SDKs):
  ```javascript
  await stripe.paymentIntents.cancel('pi_ANipwO3zNfjeWODtRPIg');
  ```

Canceling releases all uncaptured funds; the PaymentIntent cannot be used again.

**UX note**: allow customers to cancel after payment confirmation, but before your backend captures — this is the ideal window.

## Performing Refunds (Post-Capture)

**When to use**: PaymentIntent has already been captured (succeeded).

**Online refunds**: available on all card networks **except Interac** — no card re-presentment needed.

**Interac in-person refunds**: Mandatory for Interac transactions in Canada. Ordinary online refunds through the Refunds API or Dashboard are unavailable. The April 24, 2026 regional guide documents a server-driven in-person Terminal reader `refund_payment` endpoint, with the original card and matching currency. The May guide lists WisePad 3, WisePOS E, S700/S710 and Tap to Pay on iPhone and Android.

**Full refund**:
```javascript
const refund = await stripe.refunds.create({
  payment_intent: 'pi_Aabcxyz01aDfoo',
});
```

**Partial refund** (add an integer `amount` in the charge currency’s smallest unit):
```javascript
const refund = await stripe.refunds.create({
  payment_intent: 'pi_Aabcxyz01aDfoo',
  amount: 1000,
});
```

Eligible online refunds can also be initiated through the Stripe Dashboard.

- [[source-stripe-terminal-refunds#November 2026 Terminal Reader Refund Payment API]] — in-person initiation, endpoint-specific amount and Connect parameters, and the updated Reader result.

## iOS SDK 6.0.0 Boundaries

`StripeTerminal@6.0.0` defaults client-created PaymentIntents to automatic-async capture. A post-authorization/pre-capture cancellation window must not be assumed without an explicit manual-capture configuration and an eligible Intent state.

For in-person refunds, use `processRefund` with renamed `ProcessRefundParameters`/`ProcessRefundParametersBuilder`. The deprecated collect-then-confirm refund overloads are removed; their v5 history is preserved in [[source-github-stripe-terminal-ios]].

A separate **private-preview** `confirmRefund(parameters)` creates a full or partial refund without presenting a card or reader UI, but **still requires a connected reader to authenticate**. It takes the PaymentIntent ID and client secret; omitting amount refunds the entire remaining refundable amount. If it returns an error without a Refund, reconcile with the backend before creating another refund. This preview does not remove Interac's in-person requirement. `Refund.stripeId` is nullable, and `requiresAction`, `canceled` and `nextAction` must be handled rather than equating a returned object with completed reimbursement. See [[source-github-stripe-terminal-ios]] and [[changelog-github-stripe-terminal-ios]].

### iOS 6.1.0 linked-refund example

The example's `SCP_LINKED_REFUNDS_TESTING` switch forces online creation and disables skipping capture. It starts the linked refund only for a succeeded Intent or after backend capture succeeds. The original Intent's ID and nonempty client secret feed `ConfirmRefundParametersBuilder`; the example accepts an optional positive amount in minor units, reason, paired metadata, transfer/application-fee flags and instructions email. It distinguishes pending from success and logs any Refund attached to an error. This demonstrates the existing preview API, not a new automatic-refund default or an alternative to required card presentation. See [[source-github-stripe-terminal-ios#Linked refund example]].

## iOS 6.2.0 concurrent sales

Stripe fixed a failed or late refund confirmation clearing a different active transaction. Keep the refund result tied to its original payment; this fix does not broaden access to the linked-refund preview. See [[source-github-stripe-terminal-ios]].

## Android SDK 6.0.0 Boundaries

For `stripeterminal@6.0.0`, use `ProcessRefundParameters` (including `ByChargeId`/`ByPaymentIntentId`) with `processRefund` for in-person collection. The deprecated split collect/confirm API is removed. The separate new private-preview `confirmRefund(parameters, callback)` does not collect a payment method; a successful callback may still return `requires_action`, so inspect `nextAction`. An error without an attached Refund can mean an unknown outcome: reconcile with the backend before creating another refund. Refund IDs are nullable, and Interac's in-person rule remains. Android's retained evidence here does not establish every preview parameter or the iOS-specific authentication contract.

Reader-originated `CANCELED_BY_READER` differs from SDK `CANCELED`; neither an operation-cancel callback nor the v6 automatic-async default proves a PaymentIntent is still cancelable before capture. Inspect its state. See [[source-github-stripe-terminal-android]] and [[changelog-github-stripe-terminal-android]].

## Android 6.2.0 Apps on Devices

The private-preview `confirmRefund` now extends to [[stripe-terminal-apps-on-devices]]. This is the existing no-recollection flow, not a replacement for `processRefund` when the card must be presented. Start with `ConfirmRefundParameters.Builder(paymentIntentId, clientSecret)` for the original payment. Optional inputs include amount in minor units, reason, metadata, instructions email and Connect-only fee refund or transfer reversal.

Check the returned Refund for `requires_action` and `nextAction`. Wait for the callback; if it fails without a Refund, check the backend before trying again. The iOS 6.2.0 fix above concerns late results affecting another transaction, not this Android expansion. See [[source-github-stripe-terminal-android#Refunds and private previews]].

## Reconciliation

Stripe recommends reconciling payments daily on your backend to catch unintended authorizations and uncollected funds.

## Sources

- [[source-stripe-terminal-refunds]] — primary source: availability, cancel flows, refund API
- [[source-stripe-terminal-regional]] — Interac in-person refund details (Canada)

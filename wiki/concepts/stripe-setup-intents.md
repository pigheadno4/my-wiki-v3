---
title: "Stripe Setup Intents"
type: concept
category: technology
tags: [stripe, setup-intents, setup-attempts, payment-methods, mandates]
---

## Overview

- [[source-stripe-api-setup-intents-object]] — SetupIntents prepare a payment method for future use and track setup state, ownership and intended use.

## Lifecycle and confirmation

Confirmation can succeed immediately when the customer has no further steps, or enter `requires_action` with `next_action`. Failed setup returns the intent to `requires_payment_method`. Reaching the confirmation limit can instead cancel it.

- [[source-stripe-js|Stripe.js browser reference]] — Browser confirmation, bank verification and next-action locators for SetupIntents.
- [[source-stripe-js-confirmation-tokens|Stripe.js Confirmation Tokens]] covers the browser-to-server handoff for SetupIntent confirmation and the Elements setup-mode shipping restriction.
- [[source-stripe-legacy-apis#November 2026 archive of the legacy SetupIntent Element overload|Legacy browser SetupIntent Element overload]] documents the positional call and the `confirmCardSetup` third-argument migration for integrations that handle next actions.

- [[source-stripe-js-setup-intents]] — November 2026 browser setup confirmation, method-specific data, bank collection, microdeposit verification and next-action contracts with the archived asynchronous failure wording.

- [[raw/stripe-js-setup-intents-collect-bank-account-for-setup-2026-11-07]] — November 2026 raw reference — Collect bank account details for setup.

- [[raw/stripe-js-setup-intents-confirm-acss-debit-setup-2026-11-07]] — November 2026 raw reference — Confirm a Canadian pre-authorized debit setup.

- [[raw/stripe-js-setup-intents-confirm-au-becs-debit-setup-2026-11-07]] — November 2026 raw reference — Confirm BECS Debit setup.

- [[raw/stripe-js-setup-intents-confirm-bacs-debit-setup-2026-11-07]] — November 2026 raw reference — Confirm Bacs Debit setup.

- [[raw/stripe-js-setup-intents-confirm-blik-setup-2026-11-07]] — November 2026 raw reference — Confirm BLIK setup.

- [[raw/stripe-js-setup-intents-confirm-card-setup-2026-11-07]] — November 2026 raw reference — Confirm card setup.

## Ownership and payment method setup

When Create supplies a Customer or customer Account, successful setup normally attaches the payment method to that owner. For a non-wallet `card_present` method set up for a Customer, Stripe instead attaches the `generated_card` associated with `latest_attempt`. See the [[source-stripe-api-setup-intents-object#December 29, 2026 · The SetupIntent object|December 29 SetupIntent object]]. `attach_to_self` is for the in-context Stripe Account's own money movement and cannot be `true` when setting up a method for a Customer.

## Attempts and diagnostics

A SetupAttempt records one SetupIntent confirmation attempt. It carries its own status, payment method details at confirmation, and a nullable setup error for that attempt.

- [[source-stripe-api-setup-attempts-object#April 2026 Dahlia Setup Attempt card MOTO readback|April 2026 Dahlia Setup Attempt card MOTO readback]] — The April 22, 2026 Dahlia release adds a Boolean MOTO indicator to returned SetupAttempt card details.

## Related routes

- [[source-stripe-payment-intents#Saving a payment method]] — Combined Intent lifecycle and payment-method saving guidance.

- [[source-stripe-save-and-reuse-elements#Setup Intents Path]] — Payment Element setup and verification flow.

- [[source-stripe-subscriptions-setup-intents#November 2026 deferred subscription payment]] — No-initial-payment subscriptions can create a SetupIntent automatically. A pending SetupIntent doesn’t cancel automatically when the Subscription ends. Handle `customer.subscription.deleted` and cancel manually if needed.

- [[raw/stripe-js-deprecated-handle-card-setup-2026-11-07]] — November 2026 raw reference — Handle card setup.

## Sources

- [[source-stripe-js-setup-intents-confirm-cashapp-setup]] — November 2026 Stripe.js reference for Cash App Pay SetupIntent confirmation, payment method inputs and integration-controlled QR code display or authorization redirects.
- [[source-stripe-js-setup-intents-confirm-ideal-setup]] — November 7, 2026 Stripe.js reference for confirming an iDEAL SetupIntent to prepare SEPA Direct Debit for future payments, including PaymentMethod inputs and authorization redirect handling.
- [[source-stripe-js-setup-intents-confirm-klarna-setup]] — November 2026 Stripe.js reference for Klarna SetupIntent confirmation, authorization redirects, self-collected billing requirements and form error recovery.
- [[source-stripe-js-setup-intents-confirm-paypal-setup]] — November 7, 2026 Stripe.js reference for PayPal SetupIntent confirmation, automatic authorization redirects and form error recovery.
- [[source-stripe-js-setup-intents-confirm-payto-setup]] — November 2026 Stripe.js reference for PayTo SetupIntent confirmation, customer authorization requests, payment method inputs and polling controls.
- [[source-stripe-js-setup-intents-confirm-sepa-debit-setup]] — November 7, 2026 Stripe.js reference for SEPA Debit SetupIntent confirmation, PaymentMethod options, required billing details and form error handling.
- [[source-stripe-js-setup-intents-confirm-setup]] — November 7, 2026 Stripe.js reference for browser SetupIntent confirmation with `stripe.confirmSetup`, conditional inputs, payment method data precedence and redirect handling.
- [[source-stripe-js-setup-intents-confirm-sofort-setup]] — November 7, 2026 Stripe.js reference for confirming a SetupIntent with SOFORT bank details to set up SEPA Direct Debit for future payments, including billing inputs and redirect handling.
- [[source-stripe-js-setup-intents-confirm-twint-setup]] — November 7, 2026 Stripe.js reference for TWINT SetupIntent confirmation, PaymentMethod inputs, authorization redirects and form error recovery.
- [[source-stripe-js-setup-intents-confirm-us-bank-account-setup]] — November 2026 Stripe.js reference for ACH Direct Debit SetupIntent confirmation, PaymentMethod reuse and manually collected bank account details.
- [[source-stripe-js-setup-intents-verify-microdeposits-for-setup]] — November 2026 Stripe.js method reference for SetupIntent micro-deposit verification, including call conditions, verification inputs and the unresolved PaymentIntent webhook wording.


- [[source-stripe-api-setup-attempts-object]] — November 2026 API object reference for confirmation-time attributes and attempt diagnostics.
- [[source-stripe-payment-intents#November 2026 SetupIntent Cancel API]] — Cancel API states, Checkout Session boundary and the unresolved retrieval qualification.
- [[source-stripe-api-setup-intents-confirm]] — November 2026 Confirm API reference for setup outcomes, credentials and client next actions.
- [[source-stripe-payment-intents#November 2026 SetupIntent Create API]] — Create API request, confirmation gates and ownership.
- [[source-stripe-api-setup-intents-list]] — List API selectors, pagination and the `attach_to_self` wording specific to the List reference.
- [[source-stripe-api-setup-intents-object]] — November 2026 object reference for ownership, credentials, diagnostics and intended future use.
- [[source-stripe-payment-intents#November 2026 SetupIntent Retrieve API]] — Retrieval credentials, limited publishable-key response and unresolved canceled-state retrieval.
- [[source-stripe-payment-intents#November 2026 SetupIntent Update API]] — SetupIntent Update API, clearing the method reference and ownership scope.
- [[source-stripe-api-setup-intents-verify-microdeposits]] — SetupIntent verification endpoint with amount or descriptor input and credential scope.

## December 2026 documentation

- [[source-stripe-js-deprecated-confirm-setup-intent#December 29, 2026 · Confirm a Setup Intent|Confirm a Setup Intent]] — December 29, 2026 Stripe.js reference for the non-Element `confirmSetupIntent` variation, the `dahlia` error and migration to `confirmCardSetup` with manual next actions.
- [[source-stripe-legacy-apis#December 29, 2026 · Confirm a Setup Intent with an Element|Confirm a Setup Intent with an Element]] — December 29, 2026 Stripe.js reference for the legacy SetupIntent Element overload, the `dahlia` error and migration to `confirmCardSetup`.
- [[source-stripe-js-deprecated-handle-card-setup#December 29, 2026 · Handle card setup|Handle card setup]] — December 29, 2026 Stripe.js reference for `handleCardSetup` without an Element, the `dahlia` error and migration to `confirmCardSetup`.
- [[source-stripe-js-deprecated-handle-card-setup-element#December 29, 2026 · Handle card setup with an Element|Handle card setup with an Element]] — December 29, 2026 Stripe.js reference for the deprecated `handleCardSetup` Element overload, its `dahlia` error boundary and migration to `confirmCardSetup`.

- [[source-stripe-save-and-reuse-elements#December 29, 2026 · Save a customer's payment method without making a payment|Save a customer's payment method without making a payment]] — December 29, 2026 Stripe web guide to saving a payment method without an initial charge using Setup Intents and the Payment Element, then handling off-session payments.

- [[source-stripe-payment-intents#December 29, 2026 · Create a SetupIntent|Create a SetupIntent]] — December 29, 2026 Stripe Create a SetupIntent REST reference for confirmation, ownership, payment method exclusions, Radar options and single-use mandates.
- [[source-stripe-payment-intents#December 29, 2026 · Update a SetupIntent|Update a SetupIntent]] — December 29, 2026 Stripe SetupIntent Update REST reference for Vipps exclusions, payment method changes and ownership restrictions.
- [[source-stripe-subscriptions-setup-intents#December 29, 2026 · Set up payment methods for subscriptions with no initial payment|Set up payment methods for subscriptions with no initial payment]] — December 29, 2026 Stripe Billing guide to SetupIntents for subscriptions with no initial payment, customer invoice balances and client-side failure recovery.

- [[source-stripe-js-setup-intents#December 29, 2026 · Setup Intents|Setup Intents]] — December 29, 2026 Stripe.js SetupIntent reference for browser confirmation, self-collected bank details and microdeposit verification failures.
- [[source-stripe-api-setup-intents-object#December 29, 2026 · The SetupIntent object|The SetupIntent object]] — Stripe SetupIntent object reference for payment method exclusions, ownership, setup status and sandbox identification limits.
- [[source-stripe-api-setup-intents-confirm#December 29, 2026 · Confirm a SetupIntent|Confirm a SetupIntent]] — December 2026 Stripe Confirm a SetupIntent REST reference for credentials, optional Radar configuration and setup outcomes.
- [[source-stripe-js-setup-intents-confirm-ideal-setup#December 29, 2026 · Confirm iDEAL setup|Confirm iDEAL setup]] — Stripe.js `stripe.confirmIdealSetup` reference for preparing SEPA Direct Debit from iDEAL bank details, including self-collected inputs and authorization redirects.
- [[source-stripe-js-setup-intents-confirm-sofort-setup#December 29, 2026 · Confirm Sofort setup|Confirm Sofort setup]] — December 29, 2026 Stripe.js reference for confirming a SetupIntent with SOFORT bank details for future SEPA Direct Debit payments, including the nested bank country field and authorization redirects.
- [[source-stripe-js-setup-intents-confirm-sepa-debit-setup#December 29, 2026 · Confirm SEPA Debit setup|Confirm SEPA Debit setup]] — December 29, 2026 Stripe.js reference for SEPA Debit SetupIntent confirmation with an IBAN Element, self-collected IBAN or existing PaymentMethod.
- [[source-stripe-js-setup-intents-confirm-us-bank-account-setup#December 29, 2026 · Confirm an ACH Direct Debit setup|Confirm an ACH Direct Debit setup]] — December 2026 Stripe.js reference for ACH Direct Debit SetupIntent confirmation, PaymentMethod reuse and manually collected bank account details.
- [[source-stripe-js-setup-intents-verify-microdeposits-for-setup#December 29, 2026 · Verify with micro-deposits for setup|Verify with micro-deposits for setup]] — December 2026 Stripe.js reference for SetupIntent micro-deposit verification, call conditions, inputs and the `setup_intent.setup_failed` webhook.

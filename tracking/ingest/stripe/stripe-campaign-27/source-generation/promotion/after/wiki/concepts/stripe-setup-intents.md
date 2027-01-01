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

## Ownership and payment method setup

When Create supplies a Customer or customer Account, successful SetupIntent setup attaches the method to that owner. `attach_to_self` is for the in-context Stripe Account's own money movement and cannot be `true` when setting up a method for a Customer.

## Attempts and diagnostics

A SetupAttempt records one SetupIntent confirmation attempt. It carries its own status, payment method details at confirmation, and a nullable setup error for that attempt.

- [[source-stripe-api-setup-attempts-object#April 2026 Dahlia Setup Attempt card MOTO readback|April 2026 Dahlia Setup Attempt card MOTO readback]] — The April 22, 2026 Dahlia release adds a Boolean MOTO indicator to returned SetupAttempt card details.

## Related routes

- [[source-stripe-payment-intents#Saving a payment method]] — Combined Intent lifecycle and payment-method saving guidance.

- [[source-stripe-save-and-reuse-elements#Setup Intents Path]] — Payment Element setup and verification flow.

- [[source-stripe-subscriptions-setup-intents#November 2026 deferred subscription payment]] — No-initial-payment subscriptions can create a SetupIntent automatically. A pending SetupIntent doesn’t cancel automatically when the Subscription ends. Handle `customer.subscription.deleted` and cancel manually if needed.

## Sources

- [[source-stripe-api-setup-attempts-object]] — November 2026 API object reference for confirmation-time attributes and attempt diagnostics.
- [[source-stripe-payment-intents#November 2026 SetupIntent Cancel API]] — Cancel API states, Checkout Session boundary and the unresolved retrieval qualification.
- [[source-stripe-api-setup-intents-confirm]] — November 2026 Confirm API reference for setup outcomes, credentials and client next actions.
- [[source-stripe-payment-intents#November 2026 SetupIntent Create API]] — Create API request, confirmation gates and ownership.
- [[source-stripe-api-setup-intents-list]] — List API selectors, pagination and the `attach_to_self` wording specific to the List reference.
- [[source-stripe-api-setup-intents-object]] — November 2026 object reference for ownership, credentials, diagnostics and intended future use.
- [[source-stripe-payment-intents#November 2026 SetupIntent Retrieve API]] — Retrieval credentials, limited publishable-key response and unresolved canceled-state retrieval.
- [[source-stripe-payment-intents#November 2026 SetupIntent Update API]] — SetupIntent Update API, clearing the method reference and ownership scope.
- [[source-stripe-api-setup-intents-verify-microdeposits]] — SetupIntent verification endpoint with amount or descriptor input and credential scope.

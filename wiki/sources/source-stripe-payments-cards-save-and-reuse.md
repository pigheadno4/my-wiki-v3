---
title: "Stripe — Save a card and charge it later"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/cards/save-and-reuse"
raw_files:
  - "stripe-payments-cards-save-and-reuse-2026-11-07.md"
tags: [stripe, payment-intents]
---

## Overview

The November 7, 2026 guide explains how businesses with an existing integration use server-side credential-on-file indicators to meet card network requirements. Declare the main expected use when saving a card, disclose every intended scenario at consent and specify the actual usage type for each subsequent off-session charge. The guide also explains how Stripe signals on-session reuse.

## Key takeaways and detail locators

- **Before you begin** and **Save the card (Server-side)** — After creating a Customer, set `payment_method_options.card.setup_credential_usage` on a SetupIntent or PaymentIntent on the server. Collect payment details on the client with the Payment Element.
- **PaymentIntent** (L65) — On a PaymentIntent, `setup_credential_usage` takes effect only if the customer opts in to save the card or the business sets `setup_future_usage`.
- **Choose the credential usage type** (L23–29) — Both indicators accept `recurring` for repeated charges on a fixed schedule under an ongoing agreement, `unscheduled` for a one-off business-initiated charge outside a regular schedule, and `installment` for merchant-managed scheduled charges covering one purchase of goods. Issuer installments use the separate `payment_method_options.card.installments` option.
- **Choose the credential usage type** (L31–33) — Declare the main expected scenario when saving the card. A later charge may have a different usage type. Disclose every intended scenario when the customer consents to saving the card.
- **Make an on-session payment** — When the customer is active in checkout and can authenticate, set `payment_method` to the ID of the PaymentMethod attached to that Customer. Stripe signals subsequent on-session use to the card network if the PaymentMethod was saved correctly through the documented integration.
- **Make an off-session payment** — For a charge without the customer's direct involvement, set `off_session=true` and `payment_method_options.card.stored_credential_usage` to the usage type of that charge. The successful response example shows a PaymentIntent with `status: "succeeded"` and the stored usage under its card options.

## Related

- [[stripe]]
- [[stripe-payment-intents]]

## Raw Sources

- [[raw/stripe-payments-cards-save-and-reuse-2026-11-07|payments/cards/save-and-reuse · 2026-11-07]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-payments-save-and-reuse-cards-only-2026-11-07|payments/save-and-reuse-cards-only · 2026-11-07]] — Future card payment setup for web (Stripe-hosted page or Advanced integration), iOS, Android and React Native
  - Stripe-hosted page `?platform=web&payment-ui=stripe-hosted` (uncollected)
  - Advanced integration `?platform=web&payment-ui=direct-api` (uncollected)
  - iOS `?platform=ios` (uncollected)
  - Android `?platform=android` (uncollected)
  - React Native `?platform=react-native` (uncollected)

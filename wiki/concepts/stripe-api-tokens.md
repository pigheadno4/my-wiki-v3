---
title: "Stripe API Tokens"
type: concept
category: technology
tags: [stripe, tokenization, tokens, api-v1]
---

## Overview

- [[source-stripe-js]] — November 2026 Stripe.js overview of client-side tokenization and when the Payment Intents API makes explicit token creation unnecessary.


Stripe API Tokens represent sensitive information for a single use. Stripe’s November overview recommends client-side collection and distinguishes applicable direct-API compliance responsibilities. See [[source-stripe-legacy-apis#November 2026 Tokens API overview]].

## Token types and operations

- [[source-stripe-api-tokens-create-account|Create a Connect Account Token]] — single-use legal entity details, live publishable-key restriction, and sandbox key scope.
- [[source-stripe-api-tokens-create-bank-account|Create a Bank Account Token]] — one-use connected-account attachment and the separate Customer-option credentials.
- [[source-stripe-legacy-apis#November 2026 Create a Card Token API]] — raw-card access, single use and the Customer-owned Card ID option.
- [[source-stripe-api-tokens-create-cvc-update|Create a CVC Update Token]] — one-time re-collection token and separate manual and automatic confirmation guidance.
- [[source-stripe-api-tokens-create-person|Create a Connect Person Token]] — single use, Person-specific response type, and live versus sandbox key restrictions.
- [[source-stripe-api-tokens-create-pii|Create a PII Token]] — single-use replacement for identity-number fields on Account or Person Update.

- [[raw/stripe-api-tokens-object-2026-11-07]] — Token Object schema, including single-use status and nullable card, bank account, and client fields.

- [[raw/stripe-api-tokens-retrieve-2026-11-07]] — Tokens Retrieve endpoint.

- [[raw/stripe-changelog-2014-10-07-no-longer-retrieve-tokens-publishable-keys-2026-11-07]] — 2014-10-07 historical Stripe API change. You can no longer retrieve tokens with publishable keys.

- [[source-stripe-api-v2-core-account-tokens-object]] — Separate v2 Account Token object and its versioned scope.

- [[raw/stripe-changelog-2012-06-18-tokens-no-longer-amount-currency-fields-2026-11-07]] — 2012-06-18 historical Stripe API change. Tokens no longer include the amount and currency properties.

- [[raw/stripe-changelog-2014-10-07-create-card-bank-account-omit-fingerprints-2026-11-07]] — 2014-10-07 historical Stripe API change. Creating a Card or Bank Account with a publishable key omits fingerprints in API responses.

- [[raw/stripe-changelog-2014-12-22-tokens-cards-no-longer-include-customer-field-2026-11-07]] — December 2014 archived removal of the `customer` property from the Card nested in a Token response.

- [[source-stripe-connect-account-tokens#November 2026 Connect verification with Account and Person Tokens|November 2026 Connect verification with Account and Person Tokens]] — Use the dated Connect verification guide for the company and individual token split, agreement handling, mobile Account Tokens and the update-versus-clear distinction.

## Related routes

- [[stripe-shared-payment-tokens]] — Shared Payment Tokens for agent and seller flows have a separate contract.

- [[source-stripe-api-confirmation-tokens-test-create]] — Separate PaymentIntent Confirmation Token test helper.

- [[source-stripe-legacy-apis#November 2026 legacy Connect customer cloning with Tokens]] — November 2026 legacy Connect guide for direct-charge cloning, account scope, and the migration route.

## December 2026 documentation

- [[source-stripe-connect-account-tokens#December 29, 2026 · Handle verification with tokens|Handle verification with tokens]] — December 2026 Connect verification guide for Account and Person Tokens, French Accounts v1 and v2 requirements, key selection and agreement updates.

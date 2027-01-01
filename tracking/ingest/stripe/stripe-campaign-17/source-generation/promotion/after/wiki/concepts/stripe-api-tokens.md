---
title: "Stripe API Tokens"
type: concept
category: technology
tags: [stripe, tokenization, tokens, api-v1]
---

## Overview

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

- [[source-stripe-api-v2-core-account-tokens-object]] — Separate v2 Account Token object and its versioned scope.

## Related routes

- [[stripe-shared-payment-tokens]] — Shared Payment Tokens for agent and seller flows have a separate contract.

- [[source-stripe-api-confirmation-tokens-test-create]] — Separate PaymentIntent Confirmation Token test helper.

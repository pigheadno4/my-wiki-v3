---
title: "Stripe Issuing — Funding Instructions API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/funding_instructions"
raw_files:
  - "stripe-api-issuing-funding-instructions-2026-11-07.md"
tags: [stripe, issuing, funding, bank-transfers, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes Issuing Funding Instructions as reusable bank account and routing details for bank transfers into an Issuing balance. Use the [Issuing balance funding guide](https://docs.stripe.com/issuing/funding/balance.md) for the separate transfer workflow. These issuer instructions are separate from [[source-stripe-customer-balance-funding-instructions|customer cash-balance instructions]] (raw line 21).

- [[source-stripe-issuing-funding-balance]] — November 2026 Stripe guide — Issuing balance.

- [[source-stripe-issuing-funding-post-fund-with-dynamic-reserves]] — November 2026 Stripe guide — Post-fund your integration with Dynamic Reserves.

## API routes

- [[source-stripe-api-issuing-funding-instructions-create|Create funding instructions]] — `POST /v1/issuing/funding_instructions`.
- [[source-stripe-api-issuing-funding-instructions-fund|Simulate a top-up]] — `POST /v1/test_helpers/issuing/fund_balance`.

The first route supplies instructions. The second is a test helper for simulating a balance top-up. See raw lines 7–21 and [[stripe-issuing#Funding]].

- [[source-stripe-issuing-adding-funds-to-your-card-program]] — November 2026 Stripe guide — Add funds to your card program.

## Related raw API references

- [[raw/stripe-api-issuing-funding-instructions-list-2026-11-07|List funding instructions — GET /v1/issuing/funding_instructions]].

## Raw Sources

- [[raw/stripe-api-issuing-funding-instructions-2026-11-07|Issuing Funding Instructions API family, captured 2026-11-07]]

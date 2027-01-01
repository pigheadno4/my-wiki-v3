---
title: "Stripe Issuing — Create funding instructions"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/funding_instructions/create"
raw_files:
  - "stripe-api-issuing-funding-instructions-create-2026-11-07.md"
tags: [stripe, issuing, funding, bank-transfers, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/issuing/funding_instructions` to create or retrieve funding instructions for an Issuing balance. Stripe creates them if none exist for the account and returns the same existing instructions on subsequent calls. The capture does not specify what happens when request parameters change between calls (raw lines 5–7 and 63–65).

## Inputs and returned instructions

Supply `bank_transfer`, a supported lowercase three-letter `currency`, and `funding_type`. The only listed funding type is `bank_transfer`. See the [bank transfer field query](https://docs.stripe.com/api/issuing/funding_instructions/create.md?query=bank_transfer) for the nested input (raw lines 49–61).

The `2026-10-28.endive` request example uses `eu_bank_transfer` and EUR. The non-live response illustrates a German IBAN/BIC and SEPA support. It does not establish regional availability or show that funds were transferred or settled (raw lines 9–47).

- [[source-stripe-issuing-connect-funding]] — November 2026 Stripe guide — Fund Issuing balances with Connect.

- [[source-stripe-issuing-funding-post-fund]] — November 2026 Stripe guide — Postfund your integration with Stripe.

## Related

- [[source-stripe-api-issuing-funding-instructions]] and [[stripe-issuing#Funding]] — Issuing balance funding routes.
- [[source-stripe-api-issuing-funding-instructions-fund]] — separate test top-up action.
- [[source-stripe-customer-balance-funding-instructions#Key details]] — separate `POST /v1/customers/{id}/funding_instructions` route for a customer's cash balance.

## Raw Sources

- [[raw/stripe-api-issuing-funding-instructions-create-2026-11-07|Create Issuing Funding Instructions, captured 2026-11-07]]

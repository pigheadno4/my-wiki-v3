---
title: "Stripe — Create a Stripe Balance Debit Agreement"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/stripe_balance_debit_agreements/create"
raw_files:
  - "stripe-api-stripe-balance-debit-agreements-create-2026-11-07.md"
tags: [stripe, api-v1, stripe-balance, debit-agreements, mandates]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/stripe_balance_debit_agreements`. It creates a [[stripe-balance-debit-agreements|Stripe Balance Debit Agreement]] granting permission to debit a financial account's balance through the Stripe Balance payment method. The prose says the returned token can be used in `payment_method_options[stripe_balance][mandate_options]` to create a payment method and mandate (raw lines 5–19 and 53–55).

## Inputs and response

Supply `seller_network_business_profile`, the profile being granted debit permission. The parameter list marks `financial_account`, `single_use` and `multi_use` optional. The [single-use](https://docs.stripe.com/api/stripe_balance_debit_agreements/create.md?query=single_use) and [multi-use](https://docs.stripe.com/api/stripe_balance_debit_agreements/create.md?query=multi_use) links lead to nested schemas (raw lines 39–51).

The `2026-10-28.endive` secret-key fixture supplies a financial account and `single_use` with amount `1000` and currency `usd`. The test-mode agreement response has `status=pending` and `multi_use=null`, and shows no separate token field. The fixture supplies no activation or debit outcome (raw lines 9–37).

## Related Pages

- [[source-stripe-api-stripe-balance-debit-agreements]] — Agreement family and Intent route.
- [[source-stripe-api-stripe-balance-debit-agreements-object]] — Lifecycle and agreement fields.
- [[source-stripe-api-balance]] — Separate current-account Balance API read.
- [[stripe-balance-pay]] — Separate Connect subscription implementation.
- [[source-stripe-api-mandates-object]] — General Mandate object.

## Raw Sources

- [[raw/stripe-api-stripe-balance-debit-agreements-create-2026-11-07|Create a Stripe Balance Debit Agreement API, captured 2026-11-07]]

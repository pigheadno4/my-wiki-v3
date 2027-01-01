---
title: "November 2026 Create Bank Account Token API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tokens/create_bank_account"
raw_files:
  - "stripe-api-tokens-create-bank-account-2026-11-07.md"
tags: [stripe, connect, tokens, bank-accounts, api]
---

## Create and use a token

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/tokens` to create a single-use token representing bank-account details for use in place of a bank-account dictionary in v1. The documented use is attaching it to a connected account with `controller.requirement_collection=application`, including Custom accounts (raw lines 5–7).

The parameter table lists optional `bank_account` and `customer`. The `customer` option represents a Customer owned by the application's account and requires an OAuth access token or the `Stripe-Account` header. The linked cloning guide covers that separate flow (raw lines 52–58).

The `2026-10-28.endive` example supplies US bank-account details and illustrates a non-live unused token with nested bank-account `status=new`. Creation returns the token or raises an error. The sample does not show attachment or verification (raw lines 9–50 and 60–62).

## Related Pages

- [[stripe-api-tokens#Token types and operations]] — operation-specific token routes.
- [[source-stripe-api-external-account-bank-accounts-create]] — separate external-bank-account attachment operation.
- [[source-stripe-legacy-apis#November 2026 Tokens API overview]] — tokenization and key scope.

## Raw Sources

- [[raw/stripe-api-tokens-create-bank-account-2026-11-07|Create Bank Account Token API, captured 2026-11-07]]

---
title: "Stripe — Create a connected account external bank account"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/external_account_bank_accounts/create"
raw_files:
  - "stripe-api-external-account-bank-accounts-create-2026-11-07.md"
tags: [stripe, api-v1, connect, external-accounts, bank-accounts, payouts]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/accounts/{account_id}/external_accounts` for attaching a bank account to a connected account. The connected account must have `controller.requirement_collection=application`, which includes Custom accounts. The path requires the connected Account ID. The required `external_account` accepts a bank account token or a dictionary of bank details (raw lines 5–7, 13–18 and 40–45).

## Currency default

If no other external account exists in the bank account's currency, Stripe makes the new bank account the default for that currency. The opening prose says that when the owner already has a bank account in that currency, the new one becomes the default only with `default_for_currency=true`. The parameter text similarly describes becoming the default when set to `true` or when adding the first external account in that currency (raw lines 7–9 and 45–47).

This create capture does not state whether intentionally switching the default deletes the prior destination. See the separate [[source-stripe-api-accounts-update#Payout destinations and validation|Accounts v1 update route]] for its own replacement behavior.

- [[source-stripe-connect-payouts-bank-accounts#November 2026 connected-account payout destinations]] — Connected-account bank destinations, ownership, default currency and payout eligibility.

## Example and related routes

The example sends a bank account token with `Stripe-Version: 2026-10-28.endive`. The successful result is a bank account object. The fixture shows a test bank with status `new` and gives no evidence of live payout readiness (raw lines 13–38 and 52–54).

- [[stripe-payouts#Supported Bank Account Types]] — connected-account payout destination context.
- [[source-stripe-api-external-account-bank-accounts-update]] and [[source-stripe-api-external-account-bank-accounts-delete]] — separate update and deletion operations.

- [[source-stripe-api-tokens-create-bank-account]] — Create a one-use Bank Account Token through the separate Tokens API.

- [[source-stripe-api-accounts-object#September 2025 Clover business type verification error]] — 2025-09-30.clover reference. Dated business type verification error and REST and SDK coverage.

## Raw Sources

- [[raw/stripe-api-external-account-bank-accounts-create-2026-11-07|Create a bank account, captured 2026-11-07]]

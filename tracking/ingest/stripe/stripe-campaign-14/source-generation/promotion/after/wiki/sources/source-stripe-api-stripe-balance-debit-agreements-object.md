---
title: "Stripe — Stripe Balance Debit Agreement object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/stripe_balance_debit_agreements/object"
raw_files:
  - "stripe-api-stripe-balance-debit-agreements-object-2026-11-07.md"
tags: [stripe, api-v1, stripe-balance, debit-agreements]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `stripe_balance_debit_agreement`. It identifies the associated seller network business profile and gives a nullable `financial_account` for the account authorized to be debited. The nullable `single_use` and `multi_use` objects contain details for their applicable agreement types. Their links lead to nested schemas (raw lines 25–46).

## Status

An `active` [[stripe-balance-debit-agreements|agreement]] can be used to create payment methods. `pending` means the agreement has been created and awaits activation. `expired` means it expired through single-use consumption. `revoked` means the granting account revoked it (raw lines 48–61). These describe the authorization object and its usability.

The test-mode fixture shows `active`, a single-use amount of `1000` in `usd` and `multi_use=null`. It does not show an activation transition or a debit (raw lines 9–23).

## Related Pages

- [[source-stripe-api-stripe-balance-debit-agreements]] — Agreement family and Intent token handoff.
- [[source-stripe-api-stripe-balance-debit-agreements-revoke]] — Revocation operation.
- [[source-stripe-api-balance]] — Separate current-account Balance API read.
- [[stripe-balance-pay]] — Separate Connect subscription implementation.
- [[source-stripe-api-mandates-object]] — General Mandate object.

## Raw Sources

- [[raw/stripe-api-stripe-balance-debit-agreements-object-2026-11-07|Stripe Balance Debit Agreement object API, captured 2026-11-07]]

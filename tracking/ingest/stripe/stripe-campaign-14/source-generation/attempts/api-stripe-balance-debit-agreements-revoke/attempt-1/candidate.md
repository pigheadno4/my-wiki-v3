---
title: "Stripe — Revoke a Stripe Balance Debit Agreement"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/stripe_balance_debit_agreements/revoke"
raw_files:
  - "stripe-api-stripe-balance-debit-agreements-revoke-2026-11-07.md"
tags: [stripe, api-v1, stripe-balance, debit-agreements]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/stripe_balance_debit_agreements/{id}/revoke`. Supply the [[stripe-balance-debit-agreements|agreement]] ID. The call returns the revoked agreement, which can no longer be used to create payment methods. Existing payment methods, mandates and payment outcomes are outside the documented revocation effect (raw lines 5–15 and 35–42).

The `2026-10-28.endive` secret-key request illustrates a test-mode response with `status=revoked`, the associated financial account and seller profile, and the single-use amount and currency (raw lines 11–33).

## Related Pages

- [[source-stripe-api-stripe-balance-debit-agreements]] — Agreement definition and token handoff.
- [[source-stripe-api-stripe-balance-debit-agreements-object]] — Agreement status meanings.
- [[source-stripe-api-balance]] — Separate current-account Balance API read.
- [[stripe-balance-pay]] — Separate Connect subscription implementation.
- [[source-stripe-api-mandates-object]] — General Mandate object.

## Raw Sources

- [[raw/stripe-api-stripe-balance-debit-agreements-revoke-2026-11-07|Revoke a Stripe Balance Debit Agreement API, captured 2026-11-07]]

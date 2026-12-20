---
title: "Stripe Issuing — Simulate a balance top-up"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/funding_instructions/fund"
raw_files:
  - "stripe-api-issuing-funding-instructions-fund-2026-11-07.md"
tags: [stripe, issuing, funding, bank-transfers, test-mode, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/test_helpers/issuing/fund_balance`. It is available only in test mode and simulates an external bank transfer that adds funds to an Issuing balance (raw lines 5–17).

## Request and response

Supply an integer `amount` and a `currency`. The capture does not specify the amount unit or bounds. The endpoint returns test-mode funding instructions for the Issuing balance (raw lines 48–58).

The `2026-10-28.endive` example sends `amount=4242` and `currency=eur`. Its non-live response shows EU bank-transfer instructions with a German IBAN/BIC and SEPA support. It does not return a balance amount or establish live transfer or settlement behavior (raw lines 9–46).

- [[source-stripe-issuing-connect-funding]] — November 2026 Stripe guide — Fund Issuing balances with Connect.

## Related

- [[source-stripe-api-issuing-funding-instructions]] — Issuing balance and operation map.
- [[source-stripe-api-issuing-funding-instructions-create]] — reusable instructions for the separate funding workflow.
- [[stripe-issuing#Funding]] — Issuing funding routes.

## Raw Sources

- [[raw/stripe-api-issuing-funding-instructions-fund-2026-11-07|Simulate an Issuing balance top-up, captured 2026-11-07]]

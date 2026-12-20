---
title: "Stripe — Create a payout"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/payouts/create"
raw_files:
  - "stripe-api-payouts-create-2026-11-07.md"
tags: [stripe, api-v1, payouts, balance, instant-payouts]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/payouts`. The required amount is a positive integer described as cents, and the currency is a supported lowercase three-letter code. The Stripe balance must cover the payout, or the call returns an Insufficient Funds error. Test-mode keys do not send money (raw lines 5–21 and 53–59).

## Source balance and destination

- For a manual payout from an account with multiple payment source types, specify the source balance. The generally optional `source_type` accepts `bank_account`, `card` or `fpx`. See [[source-stripe-api-balance-balance-object|the Balance object]] for available and pending amounts by source (raw lines 11 and 79–84).
- `destination` takes a bank account or card ID and defaults to the specified currency's default external account. The separate `payout_method` accepts a v2 FinancialAccount ID. The capture does not describe precedence or how the fields combine (raw lines 64–77).
- `method` accepts `standard` or `instant`. Instant support is limited to eligible debit-card or bank destinations in certain countries. See [[source-stripe-payouts-instant]] for the separate destination and eligibility details (raw lines 70–74).

- [[raw/stripe-changelog-basil-2025-08-27-add-payout-method-to-payouts-2026-11-07]] — 2025-08-27.basil reference. Dated Payout Create and object payout_method field for a v2 FinancialAccount.

## Descriptor and initial outcome

The API errors for `statement_descriptor` longer than 22 characters. For US ACH, Stripe truncates after 10 characters for the Company Entry Description field. The recipient bank can truncate or omit the display. See [[source-stripe-payouts-statement-descriptors]] for the distinct payout descriptor settings (raw lines 86–89).

When no initial error occurs, the API returns a payout with `status=pending`. Invalid routing and insufficient funds are example initial errors. The `2026-10-28.endive` example returns a non-live standard bank payout. The initial state does not establish arrival. See [[stripe-payouts]] and [[source-stripe-payouts]] for payout timing and reported failures (raw lines 15–51 and 91–93).

## Raw Sources

- [[raw/stripe-api-payouts-create-2026-11-07|Create a payout API, captured 2026-11-07]]

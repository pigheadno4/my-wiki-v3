---
title: "Stripe — Create a payout"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/payouts/create"
raw_files:
  - "stripe-changelog-dahlia-2026-06-24-adds-error-codes-for-financial-account-capability-errors-2026-11-07.md"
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

- [[source-stripe-payouts#November 2026 Connect manual payouts]] — Dated Connect manual payout schedule, balance and destination handling.

- [[source-stripe-issuing-connect-funding]] — November 2026 Stripe guide — Fund Issuing balances with Connect.

### June 2026 preview Financial Account capability error codes

For v1 Payout Create with a Financial Account as `payout_method`, the June 24, 2026 preview replaces two capability errors. Stripe says earlier versions continue to return the old codes. The direct REST upgrade uses `Stripe-Version: 2026-06-24.preview`.

| Previous code | Code from this preview onward | Action before retrying |
| --- | --- | --- |
| `storer_capability_missing` | `financial_account_capability_not_enabled` | Request the required capabilities on the connected account. |
| `storer_capability_not_active` | `financial_account_capability_restricted` | Fulfill outstanding account requirements. |

The REST table also lists both codes on `Invoice.last_finalization_error`, `PaymentIntent.last_payment_error`, `SetupAttempt.setup_error`, `SetupIntent.last_setup_error`, `StripeError`, and `Terminal.Reader.action.api_error`. Those are enum locations. The changelog directly describes the trigger for the payout operation and gives no triggers for the other surfaces, specific capability IDs, or HTTP status. See [[source-stripe-api-changelog#June 2025 Money Management v2 preview migration|the separately dated Money Management preview]].

## Descriptor and initial outcome

The API errors for `statement_descriptor` longer than 22 characters. For US ACH, Stripe truncates after 10 characters for the Company Entry Description field. The recipient bank can truncate or omit the display. See [[source-stripe-payouts-statement-descriptors]] for the distinct payout descriptor settings (raw lines 86–89).

When no initial error occurs, the API returns a payout with `status=pending`. Invalid routing and insufficient funds are example initial errors. The `2026-10-28.endive` example returns a non-live standard bank payout. The initial state does not establish arrival. See [[stripe-payouts]] and [[source-stripe-payouts]] for payout timing and reported failures (raw lines 15–51 and 91–93).

- [[source-stripe-payouts-statement-descriptors#November 2026 Connect payout default descriptors]] — Connect platform and connected-account default payout statement descriptors.

## Raw Sources

- [[raw/stripe-changelog-dahlia-2026-06-24-adds-error-codes-for-financial-account-capability-errors-2026-11-07|June 2026 Financial Account capability error codes changelog]]
- [[raw/stripe-api-payouts-create-2026-11-07|Create a payout API, captured 2026-11-07]]

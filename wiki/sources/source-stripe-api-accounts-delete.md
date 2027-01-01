---
title: "Stripe — Delete a Connect Account with Accounts v1"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/accounts/delete"
raw_files:
  - "stripe-api-accounts-delete-2026-11-07.md"
tags: [stripe, connect, connected-accounts, accounts-v1, account-deletion]
---

## Summary

The November 7, 2026 Stripe API reference documents `DELETE /v1/accounts/{id}` for Connect accounts the platform manages. The example uses `Stripe-Version: 2026-10-28.endive`. The required ID identifies the account. The example success response shows `object: "account"` and `deleted: true`. An unknown ID raises an error (raw lines 5–7 and 15–40).

## Deletion eligibility

| Account covered by the guide | Deletion rule |
| --- | --- |
| Test-mode managed account | Can be deleted at any time. |
| Live-mode account with access to the standard Dashboard and Stripe liable for negative balances, including Standard accounts | Cannot be deleted through this endpoint. |
| Other live-mode managed accounts | All balances must be zero. |

The rules appear at raw lines 7–11. Stripe directs account holders closing their own account to the [account-information tab in account settings](https://dashboard.stripe.com/settings/account) (raw line 13).

## Related Pages

- [[stripe]]
- [[source-stripe-api-accounts]] — v1 operation map and dated v2 guidance
- [[source-stripe-api-account-reject]] and [[source-stripe-api-account-unreject]] — separate risk actions
- [[source-stripe-accounts-v2-use-accounts-as-customers]] — Accounts v2 customer configuration

- [[source-stripe-api-persons-delete]] — Delete a Person relationship. The linked endpoint describes the separate Account controller and representative conditions.

## Raw Sources

- [[raw/stripe-api-accounts-delete-2026-11-07|Delete an account API reference, captured 2026-11-07]]

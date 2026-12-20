---
title: "Stripe — Delete a connected account external bank account"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/external_account_bank_accounts/delete"
raw_files:
  - "stripe-api-external-account-bank-accounts-delete-2026-11-07.md"
tags: [stripe, api-v1, connect, external-accounts, bank-accounts, payouts]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents direct deletion of a connected account's destination bank account when `account.controller.requirement_collection=application`, including Custom accounts. `DELETE /v1/accounts/{account_id}/external_accounts/{id}` requires both the connected Account ID and the external bank account's ID (raw lines 5–7, 16–22 and 34–38).

## Default-destination safeguards

For a bank account with `default_for_currency=true`, deletion is blocked if the bank account's currency is the connected account's `default_currency` or if another external card or bank account has the same currency. Stripe directs callers to first designate a different external account in the same currency as the default before deleting the protected destination (raw lines 9–14). The capture does not give a replacement procedure when there is no other eligible same-currency destination.

- [[source-stripe-connect-payouts-bank-accounts#November 2026 connected-account payout destinations]] — Connected-account bank destinations, ownership, default currency and payout eligibility.

## Result and related routes

The call returns the deleted bank account object. The example uses `Stripe-Version: 2026-10-28.endive` with a secret-key placeholder and illustrates a `bank_account` response with `deleted: true` (raw lines 18–32 and 40–42). The capture provides no specific error code or payout-continuity guarantee.

- [[stripe-payouts#Supported Bank Account Types]] — payout destinations and defaults.
- [[source-stripe-api-accounts-update#Payout destinations and validation]] — separate Account-level destination replacement.
- [[source-stripe-api-customer-bank-accounts-object#External Account payouts and remediation]] — bank account payout statuses.
- [[source-stripe-api-cards-object#External-account cards]] — separate card destination evidence.

## Raw Sources

- [[raw/stripe-api-external-account-bank-accounts-delete-2026-11-07|Delete a bank account, captured 2026-11-07]]

---
title: "Stripe — Update a connected account external bank account"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/external_account_bank_accounts/update"
raw_files:
  - "stripe-api-external-account-bank-accounts-update-2026-11-07.md"
tags: [stripe, api-v1, connect, external-accounts, bank-accounts, payouts]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/accounts/{account_id}/external_accounts/{id}` for an existing external bank account. Both the connected Account ID and bank account ID are required. The connected account must have `account.controller.requirement_collection=application`, which includes Custom accounts (raw lines 5–11, 15–20 and 44–47).

## Editable fields and re-enabling

The opening description lists metadata, account holder name and holder type as editable and says other bank details are not editable by design. It also allows making the account the currency default with `default_for_currency=true`. The separate parameter list includes `account_type` and supporting `documents`; the capture does not reconcile these entries with the narrower opening description. It supplies no basis for editing routing or account numbers (raw lines 7–11 and 48–72).

Stripe says an update without arguments or changes can re-enable a disabled bank account. The call still requires the two path identifiers. The reference does not identify which disabled statuses qualify or show a payout restarting (raw lines 9–11 and 44–47).

## Example and related routes

The metadata example sends `Stripe-Version: 2026-10-28.endive` and returns a bank account object with test bank details and `status: new`. It illustrates updating metadata (raw lines 15–42 and 74–76).

- [[stripe-payouts#Supported Bank Account Types]] — payout destination context.
- [[source-stripe-api-customer-bank-accounts-object#External Account payouts and remediation]] — external bank account states and payout remediation.
- [[source-stripe-api-accounts-update#Payout destinations and validation]] — separate Account update and attachment route.

## Raw Sources

- [[raw/stripe-api-external-account-bank-accounts-update-2026-11-07|Update a bank account, captured 2026-11-07]]

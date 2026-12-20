---
title: "Stripe — Create a connected account external card"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/external_account_cards/create"
raw_files:
  - "stripe-api-external-account-cards-create-2026-11-07.md"
tags: [stripe, api-v1, connect, external-accounts, cards, payouts]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/accounts/{account_id}/external_accounts` for a connected account's debit-card destination. The connected account must have `account.controller.requirement_collection=application`, which includes Custom accounts. The path requires the account ID. Stripe says it automatically validates the card supplied through the required `external_account` token or card-details dictionary (raw lines 5–7, 13–18 and 51–56).

## Currency default

The opening description says the new card becomes the default when there is no default destination card. It says an existing default does not change unless `default_for_currency=true`. The parameter section describes the currency default when the flag is true or this is the first external account added in the currency. The capture does not resolve precedence between an existing bank destination and a new card or specify deletion of an earlier destination (raw lines 7–9 and 56–58).

## Example and related routes

The request example sends a debit-card token with `Stripe-Version: 2026-10-28.endive`. The reference says it returns a Card object, but the illustrative response has `funding: credit`. That fixture does not establish that credit cards qualify or that the resulting card can receive a payout (raw lines 13–49 and 63–65).

- [[stripe-payouts#Supported Bank Account Types]] — payout destination context.
- [[source-stripe-api-cards-object#External-account cards]] — card object and separate external-card operation references.
- [[source-stripe-api-accounts-update#Payout destinations and validation]] — distinct Account-level destination update.

## Raw Sources

- [[raw/stripe-api-external-account-cards-create-2026-11-07|Create a card, captured 2026-11-07]]

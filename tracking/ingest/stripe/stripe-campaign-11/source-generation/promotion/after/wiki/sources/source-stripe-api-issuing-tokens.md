---
title: "Stripe Issuing — Tokens API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/tokens"
raw_files:
  - "stripe-api-issuing-tokens-2026-11-07.md"
tags: [stripe, issuing, tokens, wallets, api, events]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes a token created when an issued Card is added to a digital wallet. Issuers can view and manage these tokens. See the [Token management guide](https://docs.stripe.com/issuing/controls/token-management.md) and [[stripe-issuing#Wallet tokens]] (raw line 29).

## Management routes and events

The family lists [[source-stripe-api-issuing-tokens-update|Update token status]] at `POST /v1/issuing/tokens/{id}`, alongside Retrieve and List. The status update is a management operation for an existing token. The family does not list a provisioning action. See [[source-stripe-api-issuing-tokens-object]] for token attributes (raw lines 7–19 and 29).

`issuing_token.created` occurs when an Issuing digital-wallet token is created. `issuing_token.updated` occurs when one is updated. These trigger descriptions do not establish webhook delivery or a particular event for a given status request (raw lines 21–27).

## Related raw API references

- [[raw/stripe-api-issuing-tokens-retrieve-2026-11-07|Retrieve an Issuing Token — GET /v1/issuing/tokens/{id}]].
- [[raw/stripe-api-issuing-tokens-list-2026-11-07|List Issuing Tokens for a Card — GET /v1/issuing/tokens]].

## Raw Sources

- [[raw/stripe-api-issuing-tokens-2026-11-07|Issuing Tokens API family, captured 2026-11-07]]

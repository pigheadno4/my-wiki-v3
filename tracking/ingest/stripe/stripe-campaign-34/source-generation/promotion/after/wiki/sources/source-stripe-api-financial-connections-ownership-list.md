---
title: "Stripe — List Financial Connections Account owners"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/financial_connections/ownership/list"
raw_files:
  - "stripe-api-financial-connections-ownership-list-2026-11-07.md"
tags: [stripe, api-v1, financial-connections, account-ownership, pagination]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `GET /v1/financial_connections/accounts/{id}/owners` for a given Financial Connections Account. The required path ID identifies the account. The separate required `ownership` parameter identifies the ownership object to fetch owners from (raw lines 5–16 and 47–53).

## Pagination and response

Use `ending_before` or `starting_after` for object-ID cursors. `limit` is 1–100 and defaults to 10. The Returns description says `data` contains individual owner objects and is empty when no more are available (raw lines 55–66).

The request illustration uses `Stripe-Version: 2026-10-28.endive` and a secret-key placeholder. Its accompanying JSON instead nests another list in `data`. The inner and outer account URLs show different IDs, and the illustrated owner's `ownership` differs from the value in the request. The illustrated item also uses the discriminator `linked_account_owner` at List raw line 33. The dedicated Account Owner object reference instead documents `financial_connections.account_owner` (owner-object capture lines 27–28). The actual response shape and discriminator remain unresolved. The capture also leaves access prerequisites, data freshness, and error behavior unspecified (raw lines 11–45 and 64–66).

## Related

- [[source-stripe-api-financial-connections-accounts-object]] — Account fields and ownership reference.
- [[source-stripe-api-financial-connections-accounts#Account and refresh events]] — ownership refresh events.
- [[stripe-ach-direct-debit#Verification]] — separate ACH linking and verification scope.

- [[source-stripe-financial-connections-ownership#November 2026 Financial Connections account ownership]] — Ownership data permissions, refreshes and owner selection scope.

- [[source-stripe-financial-connections-ownership-match#November 2026 Financial Connections ownership matching]] — Ownership match inputs, comparisons and required permissions.

## Related raw API references

- [[raw/stripe-api-financial-connections-ownership-2026-11-07|Account Owners API family]]
- [[raw/stripe-api-financial-connections-ownership-owner-object-2026-11-07|Account Owner object, documented discriminator at lines 27–28]]

## Raw Sources

- [[raw/stripe-api-financial-connections-ownership-list-2026-11-07|List Account Owners, captured 2026-11-07]]

---
title: "November 2026 List Stripe Money Management v2 Inbound Transfers"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/money-management/inbound-transfers/list"
raw_files:
  - "stripe-api-v2-money-management-inbound-transfers-list-2026-11-07.md"
tags: [stripe, money-management, api-v2]
---

## Filter by creation time and page

`GET /v2/money_management/inbound_transfers` lists Inbound Transfers. The November parameter table lists optional `created` for a creation-time range, `limit` for page size and `page` for a page token. The Endive fixture sends `created[gte]` and `limit=10`. The response schema defines `data` plus nullable `next_page_url` and `previous_page_url`, each null at its corresponding boundary. The endpoint table lists generic 404 `not_found` and specifies no required Financial Account filter or sort order (raw lines 7, 11–17, 140–168).

## Response example and qualifications

The two illustrated v2 Inbound Transfers show bank-debit histories with queued, processing and succeeded entries. Those entries illustrate the histories of the example transfers (raw lines 21–138).

> [!warning] Contradiction
> Both illustrated transfer IDs have test prefixes, yet both objects display `livemode=true`. The two pagination fields in the example are opaque token-like strings, while the schema calls them URLs. The fixture leaves live outcomes and direct use of the illustrated page values unverified (raw lines 25–27, 77–81, 132–137, 148–162).

## Related Pages

- [[stripe|Stripe]]
- [[stripe-money-management-v2#Inbound Transfers]]
- [[source-stripe-api-v2-money-management-inbound-transfers]]
- [[source-stripe-api-v2-money-management-inbound-transfers-object]]
- [[source-stripe-api-v2-overview#Lists and response shaping]]
- [[source-stripe-api-treasury-inbound-transfers]] for the legacy v1 family.

## Raw Sources

- [[raw/stripe-api-v2-money-management-inbound-transfers-list-2026-11-07|List Inbound Transfers API reference]]

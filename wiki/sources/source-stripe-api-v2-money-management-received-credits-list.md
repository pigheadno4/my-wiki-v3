---
title: "November 2026 List Stripe Money Management v2 Received Credits"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/money-management/received-credits/list"
raw_files:
  - "stripe-api-v2-money-management-received-credits-list-2026-11-07.md"
tags: [stripe, money-management, api-v2]
---

## Creation-time filtering and page navigation

`GET /v2/money_management/received_credits` lists Received Credits. The optional parameters are `created` for creation-time filtering, `limit` for the page limit and `page` for the page token. The table specifies no account or status filter, default page limit or order. The response has `data` with nullable `next_page_url` and `previous_page_url`. Each URL is null when its direction has no further page. The only listed error is generic HTTP 404 `not_found` (raw lines 5–16, 93–121).

- [[source-stripe-api-v2-money-management-inbound-transfers-list#September 2026 preview Inbound Transfer history and list date filters]] — 2026-09-30.preview reference. Dated history readback and Inbound Transfer and Received Credit List filter changes.

## Endive example

The `2026-10-28.endive` request uses `created[gte]` and bearer authentication. This is the version in the operation example. Both ACH bank-transfer example records have `status=succeeded`, a success timestamp and `livemode=true`, and both page URLs are null. This dated fixture leaves sorting, real receipt of funds and live entitlement unverified (raw lines 11–16, 20–91).

## Related Pages

- [[stripe|Stripe]]
- [[stripe-money-management-v2#Received Credits]]
- [[source-stripe-api-v2-money-management-received-credits-object]]
- [[source-stripe-api-v2-overview#Lists and response shaping]]
- [[source-stripe-api-treasury-received-credits]] for the v1 family and its separately labeled preview navigation.

## Raw Sources

- [[raw/stripe-api-v2-money-management-received-credits-list-2026-11-07|List Received Credits API reference]]

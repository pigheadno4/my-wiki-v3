---
title: "November 2026 List Stripe Money Management v2 Received Credits"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/money-management/received-credits/list"
raw_files:
  - "stripe-api-v2-money-management-received-credits-list-2026-12-29.md"
  - "stripe-api-v2-money-management-received-credits-list-2026-11-07.md"
tags: [stripe, money-management, api-v2]
---

## December 29, 2026 · List Received Credits

`GET /v2/money_management/received_credits` lists Stripe Received Credits. Callers can filter by creation time with `created`, set the page limit with `limit` and supply a page token with `page`.

All three parameters are optional. The response contains `data`, `next_page_url` and `previous_page_url`. Each URL is null when no page remains in that direction. The only listed error is HTTP 404 `not_found`.

On 2026-11-07, the `2026-10-28.endive` example used `bank_transfer.origin_type` and nested ACH network and bank details under `bank_transfer.us_bank_account` (lines 12–15, 27–43, 59–75). On 2026-12-29, the `2026-12-16.endive` example adds `amount_received` alongside `amount`, shows `bank_transfer.originating_bank_account.type` as `aba`, places bank details including a null `account_holder_name` under `bank_transfer.originating_bank_account.aba` and moves the network to `bank_transfer.network` (lines 12–15, 27–50, 66–89). The documented parameters, pagination and error are unchanged (2026-11-07 lines 93–121, 2026-12-29 lines 107–135).

Evidence — [[raw/stripe-api-v2-money-management-received-credits-list-2026-12-29|List Received Credits, December 29]] · Request and Response, lines 9–50 and 66–89. Parameters, Response attributes and Error Codes, lines 107–135.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-api-v2-money-management-received-credits-list-2026-12-29|December 29, 2026 · List Received Credits]]

- [[raw/stripe-api-v2-money-management-received-credits-list-2026-11-07|List Received Credits API reference]]

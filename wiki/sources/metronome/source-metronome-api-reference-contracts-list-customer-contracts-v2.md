---
title: "Metronome API: List Customer Contracts (v2)"
type: source
date_ingested: 2026-09-13
date_updated: 2026-12-29
canonical_url: "https://docs.metronome.com/api-reference/contracts/list-customer-contracts-v2"
original_format: webpage
raw_files:
  - "metronome/api-reference/contracts/list-customer-contracts-v2-2026-12-29.md"
  - "metronome/api-reference/contracts/list-customer-contracts-v2-2026-08-28.md"
tags: [metronome, api-reference, contracts, customers, contract-history]
---

## December 29, 2026 · List customer contracts (v2)

`POST /v2/contracts/list` returns one customer’s contracts in chronological order, up to 20 per page. Pass each non-null response `cursor` in the next request’s JSON body to retrieve the next page.

- Use bearer authentication. The JSON schema requires a UUID in `customer_id`. The optional `limit` ranges from 1 to 20 contracts per page and defaults to 20. Read each page from `data` and stop when the response has no non-null `cursor`.
- Choose at most one RFC 3339 time filter. `starting_at` selects contracts that started on or after the timestamp. `covering_date` selects contracts active at that time. Pass the current time for active contracts now. Set `include_archived` to `true` to include archived contracts.
- `include_ledgers` adds commit and credit ledgers. `include_balance` adds their balances. Either option may slow the response.
- Embedded collections can be incomplete even on the final contract page. If a contract’s `has_more.commits` is true, use `/contracts/customerCommits/list` for the full commit list. If `has_more.credits` is true, use `/contracts/customerCredits/list` for the full credit list.

The 2026-08-28 reference described all of one customer’s contracts in chronological order and gave no page size or continuation cursor (lines 11–19 and 125–179). The 2026-12-29 reference retains chronological order and explicitly documents pagination. The optional `limit` ranges from 1 to 20 contracts per page and defaults to 20. Each non-null response `cursor` retrieves the next page when passed back in the request body. A null cursor marks the end of the list (lines 19–29 and 185–218).

Evidence — [[raw/metronome/api-reference/contracts/list-customer-contracts-v2-2026-12-29|List customer contracts (v2), December 29]] · The 2026-12-29 capture covers ordering and pagination at lines 19–29. Under `## OpenAPI`, lines 42–45 and 3480–3483 identify bearer authentication, lines 112–218 cover the operation, JSON filters and page traversal, and lines 387–396 and 927–947 cover `ContractV2.has_more` and the dedicated commit and credit list endpoints.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This API reference documents bearer-authenticated `POST /v2/contracts/list` for listing one customer's contracts in chronological order. Use it to determine whether a customer has a contract, inspect the current agreement, or build a history of the customer's contract tiers; use the distinct contract-get operation when selecting one contract by ID.

## Query-critical facts

- Within the JSON payload, `customer_id` is required. The optional `starting_at`, `covering_date`, and `include_archived` fields select the returned contract history; `starting_at` and `covering_date` cannot be supplied together.
- Passing `covering_date` equal to the current time is the documented way to list contracts active now. The page describes the overall result order as chronological.
- Optional `include_ledgers` and `include_balance` controls add commit/credit ledger or balance detail, and the page warns that either expansion may make the response slower.
- HTTP `200` places the contract array at `data`; each item routes to `components.schemas.ContractV2`.

## Material completeness boundary

> [!warning] Embedded commit and credit collections can be incomplete
> A returned contract can expose `has_more.commits` or `has_more.credits`. When either flag is true, use the respective dedicated list endpoint for the full collection rather than treating the embedded contract arrays as complete.

## API and raw-detail locators

- **Operation and authentication:** `## OpenAPI` -> document-level `security` -> `bearerAuth`, and `paths` -> `/v2/contracts/list` -> `post`.
- **Customer and history selection:** the operation's `requestBody` -> `application/json` -> `schema` documents required `customer_id` and the optional archive, time, ledger, and balance controls, including the mutually exclusive time filters.
- **Response placement and contract detail:** the operation's `responses` -> `200` -> `application/json` requires `data`, whose array items reference `components.schemas.ContractV2`; that schema routes the complete contract, pricing, grants, schedules, provider configuration, subscription, threshold, hierarchy, and feature-qualified detail.
- **Embedded collection completeness:** `components.schemas.HasMore` documents the commit and credit flags and names the dedicated list routes. The operation's `responses` -> `400` contains its documented error shape.

## Related

- Company: [[metronome]]
- Primary concept: [[metronome-customers-and-contracts]]
- Single-contract retrieval: [[source-metronome-api-reference-contracts-get-a-contract-v2]]

## Raw Sources

- [[raw/metronome/api-reference/contracts/list-customer-contracts-v2-2026-12-29|December 29, 2026 · List customer contracts (v2)]]

- [[raw/metronome/api-reference/contracts/list-customer-contracts-v2-2026-08-28|List customer contracts (v2)]] — complete collected documentation and embedded OpenAPI operation

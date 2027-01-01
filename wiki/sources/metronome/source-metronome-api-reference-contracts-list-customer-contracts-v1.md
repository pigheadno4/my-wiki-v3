---
title: "List customer contracts (v1)"
type: source
date_ingested: 2026-09-13
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.metronome.com/api-reference/contracts/list-customer-contracts-v1"
raw_files:
  - "metronome/api-reference/contracts/list-customer-contracts-v1-2026-12-29.md"
  - "metronome/api-reference/contracts/list-customer-contracts-v1-2026-08-28.md"
tags: [metronome, api-reference, contracts, customers]
---

## December 29, 2026 · List customer contracts (v1)

The December 29, 2026 reference documents `POST /v1/contracts/list` as returning up to 20 contracts per page for one customer. Metronome describes v1 as legacy and recommends v2 for new integrations.

- Supply the customer’s UUID as `customer_id`. It is the only required property of the JSON object. OpenAPI leaves `requestBody` itself unmarked for requiredness.
- Set the optional integer `limit` to a value from 1 through 20 to cap the page size. Read the contracts from `data` and pass the response’s non-null top-level `cursor` as `cursor` in the next JSON request for the same customer. Stop when `cursor` is `null`.
- Requesting ledgers or balances may slow the query.

> [!warning] Contradiction
> The December request body description still says “List all contracts for a customer” (line 129). The operation guidance and response schema specify one page per request. Follow the cursor to retrieve all matching contracts (lines 113–122 and 187–202).

The August 28, 2026 reference described retrieving all contracts for one customer and showed a `data` array without a cursor (lines 11, 89–99 and 105–160). The September 13, 2026 wiki overview repeated that description. The December 29, 2026 reference keeps the same v1 route and customer UUID selector and now documents a 20-contract page cap, a request `limit` and a response `cursor` for fetching subsequent pages (lines 19–24, 107–139, 168–178 and 187–202). The captures leave the timing of any runtime change unresolved.

Evidence — [[raw/metronome/api-reference/contracts/list-customer-contracts-v1-2026-12-29|List customer contracts (v1), December 29]] · December 29, 2026 lines 19–24 cover pagination and the v2 recommendation. OpenAPI lines 107–139 identify the operation and customer, lines 140–167 cover optional expansions and filters, and lines 168–178 define pagination inputs. Lines 182–202 define the HTTP `200` response. The `Contract` schema begins at line 373.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This API reference documents bearer-authenticated `POST /v1/contracts/list`, which retrieves all contracts for one customer for contract-history and current-agreement views. The response can include pricing and terms plus credits, commitments, optional ledgers, and optional balances.

> [!warning] Legacy version
> This is the legacy v1 operation. Metronome directs new integrations to the v2 endpoint for enhanced features; this source does not establish request or response compatibility between the versions.

## Query-critical routes

- Within a supplied JSON object, UUID `customer_id` is the only required property. The enclosing OpenAPI `requestBody` is not marked required.
- `starting_at` selects contracts whose `effective_at` is on or after an RFC 3339 timestamp, while `covering_date` selects contracts effective on a timestamp; the two filters cannot be supplied together. `include_archived` controls archived-contract inclusion.
- `include_ledgers` requests commit ledgers and `include_balance` requests credit and commit balances; Metronome warns that either option may make the query slower.
- HTTP `200` places an array of `Contract` objects at top-level `data`. Each `Contract` requires identity plus `initial`, `current`, and `amendments`; use the referenced component schemas for their exact nested pricing, term, credit, commitment, transition, subscription, threshold, hierarchy, and billing-provider fields.

## Raw-detail locators

- Operation identity, bearer security, version warning, and request selectors: OpenAPI `paths./v1/contracts/list.post`, especially `requestBody.content.application/json.schema` (raw lines 20-145).
- Success envelope and immediate contract placement: `paths./v1/contracts/list.post.responses.200.content.application/json.schema` (raw lines 147-160).
- Returned contract structure: `components.schemas.Contract`, `ContractWithoutAmendments`, and `ContractAmendment` (beginning at raw lines 330, 450, and 636).
- Optional commit and credit expansions: `components.schemas.Commit` and `Credit`; ledger variants are under `CommitLedger` and `CreditLedger`, and calculated balance semantics are under `BalanceForCommitsAndCredits` (raw lines 886-1223 and 2081-2161).

## Related

- Company: [[metronome]]
- Main concept: [[metronome-customers-and-contracts]]

## Raw Sources

- [[raw/metronome/api-reference/contracts/list-customer-contracts-v1-2026-12-29|December 29, 2026 · List customer contracts (v1)]]

- [[raw/metronome/api-reference/contracts/list-customer-contracts-v1-2026-08-28|2026-08-28 snapshot - legacy customer-contract listing operation, filters, response contract schemas, ledger variants, and balance semantics]]

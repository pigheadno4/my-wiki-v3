---
title: "November 2026 List Stripe Money Management v2 Inbound Transfers"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/money-management/inbound-transfers/list"
raw_files:
  - "stripe-changelog-endive-2026-09-30-removes-level-property-from-inbound-transfer-history-and-changes-date-filtering-syntax-for-list-endpoints-2026-11-07.md"
  - "stripe-api-v2-money-management-inbound-transfers-list-2026-11-07.md"
tags: [stripe, money-management, api-v2]
---

## Filter by creation time and page

`GET /v2/money_management/inbound_transfers` lists Inbound Transfers. The November parameter table lists optional `created` for a creation-time range, `limit` for page size and `page` for a page token. The Endive fixture sends `created[gte]` and `limit=10`. The response schema defines `data` plus nullable `next_page_url` and `previous_page_url`, each null at its corresponding boundary. The endpoint table lists generic 404 `not_found` and specifies no required Financial Account filter or sort order (raw lines 7, 11–17, 140–168).

### September 2026 preview Inbound Transfer history and list date filters

For `2026-09-30.preview`, Inbound Transfer List and [[source-stripe-api-v2-money-management-received-credits-list#Creation-time filtering and page navigation|Received Credit List]] replace the top-level filters `created_gt`, `created_gte`, `created_lt`, and `created_lte` with `created[gt]`, `created[gte]`, `created[lt]`, and `created[lte]` in REST and corresponding nested keys in SDKs. Exact timestamp equality via the old scalar `created` filter is removed. Both List methods change `created` from DateTime to an object. The direct REST upgrade pins `Stripe-Version: 2026-09-30.preview`. The changelog gives no exact rejection status, replacement equality query, or other version’s rollout (September preview raw lines 11–34 and 113–122).

The same preview separately removes `transfer_history[].level` from Inbound Transfer object responses. Stripe says the old values were `canonical` and `debug`, with only `canonical` used. See [[source-stripe-api-v2-money-management-inbound-transfers-object#Determine current status from history|Inbound Transfer object history]]. The [[raw/stripe-api-v2-money-management-inbound-transfers-object-2026-11-07|November object fixture]] still includes `level: canonical` in all three example entries and specifies no API version. Its version and relationship to the preview removal remain unresolved (September preview raw lines 9–19 and 25–29, November object raw lines 37–60).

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

- [[raw/stripe-changelog-endive-2026-09-30-removes-level-property-from-inbound-transfer-history-and-changes-date-filtering-syntax-for-list-endpoints-2026-11-07|September 30, 2026 preview Inbound Transfer history and List filters changelog]]
- [[raw/stripe-api-v2-money-management-inbound-transfers-list-2026-11-07|List Inbound Transfers API reference]]

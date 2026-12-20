---
title: "November 2026 Stripe Data API Schema Discovery"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/api/schemas"
raw_files:
  - "stripe-data-api-schemas-2026-11-07.md"
tags: [stripe, data-api, schema, api-v2]
---

## November 2026 Data API schema discovery

The November 7, 2026 [[stripe|Stripe]] guide describes table metadata in the `analytical` dataset. A `Schema` describes a table's name, columns, types, primary keys and foreign keys. List and Retrieve both require a restricted key with `data_queries_read`. This guide's sample requests pin `2026-09-30.preview`. The separate same-date Data API overview uses `2026-10-28.preview` in its authentication sample. [Schema purpose and permission](../../raw/stripe-data-api-schemas-2026-11-07.md#L5-L15) · [Schema examples](../../raw/stripe-data-api-schemas-2026-11-07.md#L26-L32) · [Overview authentication example](../../raw/stripe-data-api-2026-11-07.md#L63-L70)

### List or retrieve metadata

- `GET /v2/data/schemas` can filter by table `name` or by the supported `analytical` dataset. The page size defaults to 10 and accepts 1–1,000. Use `include[0]=columns` to receive columns in a list response. [List filters, page size and inclusion](../../raw/stripe-data-api-schemas-2026-11-07.md#L17-L32)
- Retrieve a schema by its ID, which can come from List or a column's foreign-key reference. Retrieve returns columns by default. Schema metadata includes `livemode` and `refreshed_at`, and can include `extended_description` and `relevant_reports`. For each column, `is_primary_key` signals primary-key membership, `foreign_keys_to` identifies referenced columns and `foreign_keys_from` identifies columns that refer to it. The fixture shows `balance_transactions.source_id` referencing the sample Charges schema's `id` and lists `balance.summary` as a relevant report. [Retrieve and fixture](../../raw/stripe-data-api-schemas-2026-11-07.md#L82-L132) · [Schema and column fields](../../raw/stripe-data-api-schemas-2026-11-07.md#L135-L156)

### Scope discovery and use the result

For an Organization API key, omit `Stripe-Context` to list schemas for the organization and set it to list schemas for one account. After discovery, use `schema.name` in a QueryRun's `query.sql`, or use an entry in `relevant_reports` to create a ReportRun. [Query and report routes](../../raw/stripe-data-api-schemas-2026-11-07.md#L158-L175) · [Organization listing scope](../../raw/stripe-data-api-schemas-2026-11-07.md#L178-L180)

## Related Pages

- [[source-stripe-api-v2-overview#Lists and response shaping|API v2 lists and response shaping]]
- [[source-stripe-api-includable-response-values#Summary|Includable response values]]
- [[source-stripe-data-api#November 2026 Stripe Data API overview|Data API overview]]
- [[source-stripe-data-api-query-runs#November 2026 ad-hoc Data API Query Runs|Ad-hoc SQL Query Runs]]
- [[source-stripe-data-api-reports#November 2026 Data API Reports v2|Report template runs]]

## Raw Sources

- [[raw/stripe-data-api-schemas-2026-11-07|November 7, 2026 Stripe Data API schema discovery]]

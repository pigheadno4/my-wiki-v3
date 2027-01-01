---
title: "Stripe — Stripe data schema"
type: source
date_ingested: 2026-12-31
original_format: webpage
tags: [stripe, stripe-financial-reporting]
canonical_url: "https://docs.stripe.com/data/schema"
raw_files:
  - "stripe-data-schema-2026-12-29.md"
  - "stripe-data-schema-2026-11-07.md"
---

## December 29, 2026 · Stripe data schema

The December 29, 2026 guide explains how to use the `Schemas API` to discover the analytical tables shown in Stripe Sigma and the browser explorer. The plaintext guide omits the interactive table and column list.

- Use a restricted API key with `data_queries_read` permission. Call `GET /v2/data/schemas` with `dataset=analytical` and `include[0]=columns` to list tables with their columns. Set `limit` up to 1,000 and follow `next_page_url` through all pages.
- For one table, use `dataset=analytical` and set `name` to the table name. Schema metadata describes tables and columns, including column types, primary key membership and incoming and outgoing foreign keys.
- Use the API reference to interpret column values. Confirm table and column existence with the `Schemas API` before querying, even when names match API objects or attributes. The guide points to Browse table schemas for the API version.

November 7, 2026 described tables and fields and pointed to a diagram of table relationships (lines 9–11). December 29, 2026 retains the data model description and replaces the diagram reference with an explanation of the browser explorer and instructions for retrieving and verifying the analytical schema through the `Schemas API` (lines 9–18). It also adds links to subject-specific query guides (lines 20–29). The edit documents a retrieval method without establishing an API launch or removal of the diagram.

Evidence — [[raw/stripe-data-schema-2026-12-29|Stripe data schema, December 29]] · Stripe data schema, December 29, 2026, lines 9–18 for schema discovery, permissions and verification, lines 20–29 for query guides.

## Related

[[stripe]] · [[stripe-financial-reporting]]

## Raw Sources

- [[raw/stripe-data-schema-2026-12-29|December 29, 2026 · Stripe data schema]]

- [[raw/stripe-data-schema-2026-11-07|Previous November 7 capture for comparison]]


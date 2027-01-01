---
title: "Metronome Preview Events API"
type: source
date_ingested: 2026-07-28
date_updated: 2026-12-29
canonical_url: "https://docs.metronome.com/api-reference/invoices/preview-events"
original_format: webpage
raw_files:
  - "metronome/api-reference/invoices/preview-events-2026-12-29.md"
  - "metronome/api-reference/invoices/preview-events-2026-08-28.md"
  - "metronome/api-reference/invoices/preview-events-2026-07-13.md"
tags: [metronome, invoices, usage-events, api-reference]
---

## December 29, 2026 · Preview events

The December 29, 2026 API reference raises the documented maximum from 100 to 500 proposed usage events per customer invoice preview. `POST /v1/customers/{customer_id}/previewEvents` generates draft invoices using the customer's current contract configuration so you can test the effect of new events before processing them.

- Metronome excludes customers on contracts with SQL billable metrics from invoice previews.
- The `PreviewEventsPayload` schema requires an `events` array with 1 to 500 entries in either mode. The default `replace` mode calculates the preview using only the supplied events. `merge` combines them with the customer's existing usage.
- When you supply a `transaction_id`, Metronome deduplicates the preview event against historical events from the past 34 days. Duplicate transaction IDs within one preview request cause an error according to the API reference (December 29, 2026, lines 463–471).

> [!warning] Contradiction
> The July 28, 2026 wiki entry reports that the Preview event cost guide describes deduplication of repeated transaction IDs within one preview request. The December 29, 2026 API reference says those duplicates return an error (lines 470–471). The discrepancy remains unresolved.

The July 13, 2026 capture (lines 191–205) and the August 28, 2026 capture (lines 191–205) both document 1 to 100 events per invoice preview. The December 29, 2026 capture documents 1 to 500 events per preview (lines 205–219). The minimum stayed at one.

Evidence — [[raw/metronome/api-reference/invoices/preview-events-2026-12-29|Preview events, December 29]] · The December 29, 2026 OpenAPI reference covers the preview operation and exclusions at lines 102–121, the customer UUID at lines 196–203, the event array and modes at lines 205–231, and transaction ID handling at lines 463–471.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This API endpoint previews how supplied usage events would affect a customer's invoices. `POST /v1/customers/{customer_id}/previewEvents` uses the customer's current contract configuration to generate draft invoices for testing before the events are processed.

## Key takeaways

- The request requires a UUID `customer_id` path parameter and an `events` array containing one to 100 preview events.
- `mode` defaults to `replace`, which ignores historical usage; `merge` combines supplied events with the customer's existing usage.
- Contracts with SQL billable metrics are not supported. A supplied `transaction_id` is checked against historical events from the past 34 days, and duplicate IDs in the same request cause an error.
- A successful response returns `data`, an array of draft invoice objects with invoice and customer identifiers, credit type, line items, status, total, and type.

## Details

Each preview event requires a nonempty `event_type`; it can include an RFC 3339 `timestamp` (the current time is used when absent), arbitrary `properties`, and an optional `transaction_id` of up to 128 characters. The request object disallows additional top-level properties. Set `skip_zero_qty_line_items` to omit zero-quantity line items from the response.

The preview returns invoice records rather than posting an invoice: the documented example returns `USAGE` invoices with `DRAFT` status, period timestamps, a contract ID, a credit type, a total, and usage line items. Line items include a name, total, credit type, and type, and can also carry quantity, unit price, product, commitment or credit, subscription, discount, and scheduling information when applicable. The API documents a `400` bad-request response and a `404` response when the specified resource is not found; the shared error schema requires a `message`.

> [!warning] Contradiction
> The guide [[source-metronome-guides-customers-billing-optimize-customer-experience-preview-event-cost]] says duplicate transaction IDs within one Preview Events request are deduplicated, while this API reference says same-request duplicates cause an error. Preserve both claims until current endpoint behavior is verified.

## Related

- Companies: [[metronome]]
- Concepts: [[metronome-event-ingestion]], [[metronome-invoicing]], [[metronome-usage-based-billing]]

## Raw Sources

- [[raw/metronome/api-reference/invoices/preview-events-2026-12-29|December 29, 2026 · Preview events]]

- [[raw/metronome/api-reference/invoices/preview-events-2026-08-28|Previous capture for comparison]]

- [[raw/metronome/api-reference/invoices/preview-events-2026-07-13|2026-07-13 snapshot — Preview Events API schema]]

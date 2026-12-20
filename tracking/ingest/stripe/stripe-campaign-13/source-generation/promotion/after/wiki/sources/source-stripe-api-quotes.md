---
title: "Stripe — Billing Quotes API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/quotes"
raw_files:
  - "stripe-api-quotes-2026-11-07.md"
tags: [stripe, api-v1, billing, quotes]
---

## Overview

This [[stripe|Stripe]] API family reference was captured on 2026-11-07. A [[stripe-billing-quotes|Billing Quote]] models prices offered to a customer. Acceptance creates an invoice, a subscription, or a subscription schedule. Payment collection is a separate outcome (line 66).

## Operations

The family maps Create and List under `/v1/quotes` and Retrieve and Update under `/v1/quotes/{id}`. The subroutes are `line_items`, `computed_upfront_line_items`, `accept`, `cancel`, `pdf`, and `finalize`. The ordinary and computed upfront item collections are separate GET routes (lines 7–47).

## Events

The capture lists `quote.created`, `quote.finalized`, `quote.accepted`, and `quote.canceled` for the corresponding actions. `quote.will_expire` occurs an Automations-determined number of days before a Quote’s scheduled expiry (lines 49–64).

## Related Pages

- [[source-stripe-api-quotes-object]] — Quote fields and states.
- [[source-stripe-api-quotes-create]], [[source-stripe-api-quotes-update]], and [[source-stripe-api-quotes-list]] — Quote requests and collection.
- [[source-stripe-api-quotes-finalize]], [[source-stripe-api-quotes-accept]], and [[source-stripe-api-quotes-pdf]] — Finalize, Accept, and PDF operations.
- [[source-stripe-api-quotes-line-items-list]] and [[source-stripe-api-quotes-line-items-upfront-list]] — ordinary and computed upfront item collections.
- [[source-stripe-api-events-types]] — public v1 snapshot event catalog.

- [[raw/stripe-api-quotes-cancel-2026-11-07]] — Cancel a Quote by ID. The error link is a separate reference.

- [[raw/stripe-api-quotes-retrieve-2026-11-07]] — Retrieve a Billing Quote by Quote ID.

## Raw Sources

- [[raw/stripe-api-quotes-2026-11-07|Billing Quotes API family, captured 2026-11-07]]

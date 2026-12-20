---
title: "Stripe Issuing — List authorizations"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/authorizations/list"
raw_files:
  - "stripe-api-issuing-authorizations-list-2026-11-07.md"
tags: [stripe, issuing, authorizations, api, pagination]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `GET /v1/issuing/authorizations` for listing Issuing Authorizations newest-created first. Filter by `card`, `cardholder`, creation interval (`created`) or `status` (raw lines 5–16 and 165–186).

## Status filter

> [!warning] Status summary and enum differ
> The `status` parameter summary lists `pending`, `closed` and `reversed`. The detailed enum also lists `expired` for an authorization that expired without capture. The capture does not resolve whether this filter accepts `expired` (raw lines 185–198).

The enum describes `closed` as declined or captured, and `pending` as awaiting either a decision or capture after approval. `reversed` means the merchant reversed it. See [[source-stripe-api-issuing-authorizations-object]] for the lifecycle fields (raw lines 188–198).

- [[source-stripe-api-issuing-authorizations-object#March 2025 Basil Issuing authorization expiry status]] — 2025-03-31.basil reference. Issuing authorization expired versus reversed and the List status enum.

## Pagination and example

`starting_after` and `ending_before` accept object IDs for the next and previous page, respectively. `limit` is 1–100, default 10. The `data` array contains Authorization objects and is empty when there are no more results. The `2026-10-28.endive` request example only sets `limit=3`. Its sample response shows a non-live declined, closed authorization with `has_more=false`, without exercising a status filter (raw lines 9–33, 114–163 and 176–202).

## Related

- [[stripe-issuing#Authorizations and transactions]] — Issuing lifecycle and source routes.
- [[source-stripe-radar-issuing]] — separate fraud risk scoring.
- [[source-stripe-api-pagination]] — v1 List pagination.

## Raw Sources

- [[raw/stripe-api-issuing-authorizations-list-2026-11-07|List Issuing Authorizations, captured 2026-11-07]]

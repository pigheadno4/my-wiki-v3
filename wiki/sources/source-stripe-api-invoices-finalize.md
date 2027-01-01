---
title: "Stripe — Finalize an Invoice"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoices/finalize"
raw_files:
  - "stripe-api-invoices-finalize-2026-12-29.md"
  - "stripe-api-invoices-finalize-2026-11-07.md"
tags: [stripe, billing, invoices, api, payment-collection]
---

## December 29, 2026 · Finalize an invoice

Use `POST /v1/invoices/{id}/finalize` to finalize a draft invoice by ID. Stripe returns `status=open` unless no amount is due after applying the customer’s credit balance or the amount due is below the minimum charge amount, in which case Stripe marks the invoice `paid` at finalization.

The optional `auto_advance` boolean controls automatic collection. If `false`, further state changes require explicit action. The non-live example shows `status=paid` with zero due and zero paid, so it does not demonstrate money collection.

On November 7, 2026, Returns described only `status=open` despite the zero-due `paid` example (lines 35–36, 105–109, 133). On December 29, 2026, Returns explicitly explains when finalization yields `paid`, resolving that ambiguity (lines 35–36, 105–109, 133). The request example also adds a trailing colon to the curl credential and changes `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive` (both captures, lines 21–23).

Evidence — [[raw/stripe-api-invoices-finalize-2026-12-29|Finalize an invoice, December 29]] · December 29, 2026, Request lines 18–23, Response lines 35–36, 85 and 105–109, Parameters lines 123–129, Returns lines 131–133.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/invoices/{id}/finalize` for explicitly finalizing a draft Invoice. It requires an Invoice ID. The optional `auto_advance` controls automatic collection. When false, subsequent state advancement requires explicit action (raw lines 5–7, 18–24 and 123–129).

## Return status

The Returns prose describes an Invoice with `status=open` (raw lines 131–133).

> [!warning] Example and prose
> The `2026-10-28.endive` request example sets up a Customer and Invoice, then finalizes by ID. Its non-live response shows zero due, zero paid, `collection_method=send_invoice`, `auto_advance=false` and `status=paid`, with both `finalized_at` and `paid_at` populated. The capture does not explain the status discrepancy or demonstrate money collection, email delivery or a universal return status (raw lines 9–24, 34–50 and 85–115).

- [[source-stripe-invoicing-integration-workflow-transitions#Invoice actions, events and resulting states]] — Invoice action-to-state transitions, automatic timing and historical field caveats.

## Related

- [[source-stripe-api-invoices#Invoice events]] — family triggers for finalization and finalization failure.
- [[source-stripe-subscriptions-webhooks#Invoice finalization and delivery]] — subscription webhook timing and failure handling.
- [[source-stripe-api-invoices-pay]] and [[source-stripe-api-invoices-send]] — separate payment and send operations.
- [[stripe-subscriptions-invoices#Working with the draft window]] — subscription draft guidance.

## Raw Sources

- [[raw/stripe-api-invoices-finalize-2026-12-29|December 29, 2026 · Finalize an invoice]]

- [[raw/stripe-api-invoices-finalize-2026-11-07|Finalize an Invoice, captured 2026-11-07]]

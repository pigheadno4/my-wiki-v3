---
title: "Stripe — Retrieve an Invoice"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoices/retrieve"
raw_files:
  - "stripe-api-invoices-retrieve-2026-11-07.md"
tags: [stripe, billing, invoices, api, payment-collection]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `GET /v1/invoices/{id}`. Supply a valid Invoice ID to return that Invoice. An invalid ID raises an API error. The `2026-10-28.endive` request example first creates a Customer and Invoice, then reads the Invoice by ID (raw lines 5–24 and 123–130).

- [[source-stripe-api-invoices-create-preview#November 2026 invoice preview guide]] — Dated invoice preview, pending items and proration scope.

## Line amounts and retrieval

The `lines` hash contains applied subscription and Invoice Item entries and automatically calculated prorations. A line's `amount` reflects what it contributes to the invoice total. Invoice Item and proration lines use the corresponding item's or proration's amount. A subscription line can differ from the regular plan price if the invoice covers a trial or a different period than the usual interval. The Retrieve prose describes `subtotal` before discounts and `total` after coupons. See [[source-stripe-api-invoices-object#Amounts and retry tracking]] for the distinct balance fields, and raw lines 132–134 for the Retrieve wording.

- [[source-stripe-subscriptions-invoices#Retrieve all invoice line items]] — the separate full paginated line collection.
- [[source-stripe-subscriptions-invoices#Retrieve the full subscription from an invoice (2026-11-07)]] — subscription expansion with its API version conditions.

## Next automatic attempt

`next_payment_attempt` is the Unix timestamp of the next automatic payment attempt. The reference says it is null for manual collection, closed invoices, or invoices that have reached the configured retry maximum. The non-live example also illustrates an unattempted draft with `charge_automatically`, `auto_advance=false`, empty line data and a null next attempt. The fixture does not define a retry schedule or predict the status of a different invoice (raw lines 35–50, 78–90, 104–111 and 136).

## Related

- [[source-stripe-api-invoices]] — Invoice API family and event triggers.
- [[stripe-subscriptions-invoices#Invoice lifecycle — renewals]] — subscription collection context.

## Raw Sources

- [[raw/stripe-api-invoices-retrieve-2026-11-07|Retrieve an Invoice, captured 2026-11-07]]

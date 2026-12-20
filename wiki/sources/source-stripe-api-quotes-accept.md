---
title: "Stripe — Accept a Billing Quote"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/quotes/accept"
raw_files:
  - "stripe-api-quotes-accept-2026-11-07.md"
tags: [stripe, api-v1, quotes, billing]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `POST /v1/quotes/{id}/accept` takes a required string [[stripe-billing-quotes|Billing Quote]] ID. Success returns an accepted Quote and creates an invoice, a subscription, or a subscription schedule. Otherwise, the call raises an error. The reference leaves the required starting state and billing-object selection rules unspecified (lines 5–7, 22–26 and 101–108).

- [[source-stripe-billing-subscriptions-sales-led-billing#Quote, negotiate and deploy a deal]] — November sales-led sequence from Quotes to the deployment path.

## Example scope

The `2026-10-28.endive` example creates a Quote with a monthly recurring Price and does not show a separate Finalize call. Its non-live response shows `accepted`, a populated invoice ID, and null values for `computed.recurring`, `subscription`, and `subscription_schedule`. The fixture does not establish direct acceptance from a draft, invoice-only handling of recurring Prices, or payment collection (lines 13–25, 44–55 and 67–91).

## Related Pages

- [[source-stripe-api-quotes]] — Billing Quotes API family.
- [[source-stripe-api-quotes-object]] and [[source-stripe-api-quotes-finalize]] — Quote states and finalization.
- [[source-stripe-api-invoices-object]] and [[stripe-subscriptions]] — related billing objects.

## Raw Sources

- [[raw/stripe-api-quotes-accept-2026-11-07|Accept a quote, captured 2026-11-07]]

---
title: "Stripe API: Billing Meters"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/billing/meter"
raw_files:
  - "stripe-api-billing-meter-2026-11-07.md"
tags: [stripe, billing, usage-based, meters, events]
---

## Overview

The November 7, 2026 [[stripe]] API overview describes Billing Meters that aggregate customer-action meter events over a billing period. Meters attach to prices and form the basis of the bill. See [[stripe-usage-based-billing#Core Objects|Usage-Based Billing]].

## Billing Meter lifecycle events

| Event | Meter action |
| --- | --- |
| `billing.meter.created` | Created |
| `billing.meter.deactivated` | Deactivated |
| `billing.meter.reactivated` | Reactivated |
| `billing.meter.updated` | Updated |

The event mappings appear on raw lines 33–45. See [[stripe-usage-based-billing#Meter Event Error Handling|Meter Event Error Handling]] for usage-ingestion errors.

- [[raw/stripe-changelog-basil-2025-03-31-billing-meter-webhooks-2026-11-07]] — 2025-03-31.basil reference. Four Billing Meter lifecycle webhook event types.

## Raw Sources

- [[raw/stripe-api-billing-meter-2026-11-07|Billing Meters API overview, 2026-11-07]]

## Related raw API references

The overview links to these operation references (raw lines 7–31).

- [[raw/stripe-api-billing-meter-create-2026-11-07|Create a billing meter]]
- [[raw/stripe-api-billing-meter-update-2026-11-07|Update a billing meter]]
- [[raw/stripe-api-billing-meter-retrieve-2026-11-07|Retrieve a billing meter]]
- [[raw/stripe-api-billing-meter-list-2026-11-07|List billing meters]]
- [[raw/stripe-api-billing-meter-deactivate-2026-11-07|Deactivate a billing meter]]
- [[raw/stripe-api-billing-meter-reactivate-2026-11-07|Reactivate a billing meter]]

- [[source-stripe-usage-based-billing-recording-usage-api#November 2026 Create a Billing Meter Event with v2 validation]] — Separate v2 Create contract with synchronous validation and asynchronous processing.


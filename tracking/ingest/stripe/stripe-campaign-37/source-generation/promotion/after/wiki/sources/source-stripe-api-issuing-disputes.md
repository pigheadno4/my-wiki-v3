---
title: "Stripe Issuing — Disputes API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/disputes"
raw_files:
  - "stripe-api-issuing-disputes-2026-11-07.md"
tags: [stripe, issuing, disputes, api, events]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes the issuer's ability to dispute card transactions that a cardholder does not recognize, suspects are fraudulent, or has other problems with. The Issuing Disputes namespace is separate from the merchant-side [[source-stripe-disputes-api|Disputes API]]. See the [Issuing disputes guide](https://docs.stripe.com/issuing/purchases/disputes.md) and [[stripe-issuing#Disputes]] for context (raw lines 49–51).

## API routes

- [[source-stripe-api-issuing-disputes-create|Create]] — `POST /v1/issuing/disputes`.
- [[source-stripe-api-issuing-disputes-update|Update]] — `POST /v1/issuing/disputes/{id}`.
- [[source-stripe-api-issuing-dispute-submit|Submit]] — `POST /v1/issuing/disputes/{id}/submit`.
- [[source-stripe-api-issuing-disputes-object|Issuing Dispute object]] — schema and status.

See raw lines 7–27 for the member directory.

## Event triggers

| Event | Trigger |
| --- | --- |
| `issuing_dispute.created` | A dispute is created. |
| `issuing_dispute.updated` | A dispute is updated. |
| `issuing_dispute.submitted` | A dispute is submitted. |
| `issuing_dispute.closed` | A dispute is won, lost or expired. |
| `issuing_dispute.funds_reinstated` | Funds are reinstated to your account. |
| `issuing_dispute.funds_rescinded` | Funds are deducted from your account. |

The captured taxonomy separates submission, closure and funds movement. It does not state that one event guarantees another or specify their delivery order. See raw lines 29–47 and [[source-stripe-api-events-types]] for the wider public v1 catalog.

- [[raw/stripe-changelog-acacia-2024-09-30-issuing-webhook-fund-deduction-2026-11-07]] — Acacia Issuing dispute funds-deduction event.

- [[source-stripe-issuing-purchases-disputes-provisional-credits]] — November 2026 Stripe guide — Provisional credits.

## Related raw API references

- [[raw/stripe-api-issuing-disputes-retrieve-2026-11-07|Retrieve an Issuing Dispute — GET /v1/issuing/disputes/{id}]].
- [[raw/stripe-api-issuing-disputes-list-2026-11-07|List Issuing Disputes — GET /v1/issuing/disputes]].

## Raw Sources

- [[raw/stripe-api-issuing-disputes-2026-11-07|Issuing Disputes API family, captured 2026-11-07]]

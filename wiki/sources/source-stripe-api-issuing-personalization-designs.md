---
title: "Stripe Issuing — Personalization Designs API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/personalization_designs"
raw_files:
  - "stripe-api-issuing-personalization-designs-2026-11-07.md"
tags: [stripe, issuing, cards, personalization, api, events]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference defines a Personalization Design as the combination of a Physical Bundle, card logo and carrier text representing a product line. See [[source-stripe-api-issuing-physical-bundles-object]] for the separate bundle object and [[stripe-issuing#Physical cards and personalization]] for context (raw line 51).

## Design routes and events

- [[source-stripe-api-issuing-personalization-designs-create|Create a design]] — `POST /v1/issuing/personalization_designs`.
- [[source-stripe-api-issuing-personalization-designs-update|Update a design]] — `POST /v1/issuing/personalization_designs/{id}`.
- [[source-stripe-api-issuing-personalization-designs-object|Design object]] — fields, review and status.

| Event | Trigger |
| --- | --- |
| `issuing_personalization_design.activated` | The design is activated following activation of its Physical Bundle. |
| `issuing_personalization_design.deactivated` | The design is deactivated following deactivation of its Physical Bundle. |
| `issuing_personalization_design.rejected` | Design review rejects the design. |
| `issuing_personalization_design.updated` | The design is updated. |

The reference lists the events separately from the test helpers and does not say those helpers emit them. See raw lines 7–49 and [[source-stripe-api-events-types]].

## Related raw API references

- [[raw/stripe-api-issuing-personalization-designs-retrieve-2026-11-07|Retrieve a design — GET /v1/issuing/personalization_designs/{id}]].
- [[raw/stripe-api-issuing-personalization-designs-list-2026-11-07|List designs — GET /v1/issuing/personalization_designs]].

### Test-mode design helpers

The family lists `POST /v1/test_helpers/issuing/personalization_designs/{id}/{action}` for three simulated actions (raw lines 25–35). The linked references specify each target status on line 7. These design statuses are separate from Card status.

- [[raw/stripe-api-issuing-personalization-designs-activate-testmode-2026-11-07|Activate → active]].
- [[raw/stripe-api-issuing-personalization-designs-deactivate-testmode-2026-11-07|Deactivate → inactive]].
- [[raw/stripe-api-issuing-personalization-designs-reject-testmode-2026-11-07|Reject → rejected]].

## Raw Sources

- [[raw/stripe-api-issuing-personalization-designs-2026-11-07|Issuing Personalization Designs API family, captured 2026-11-07]]

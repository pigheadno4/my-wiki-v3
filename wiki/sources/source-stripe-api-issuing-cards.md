---
title: "Stripe Issuing — Cards API"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/cards"
raw_files:
  - "stripe-changelog-2022-08-01-endpoints-shipping-status-cards-2026-11-07.md"
  - "stripe-api-issuing-cards-2026-11-07.md"
tags: [stripe, issuing, cards, api, shipping, test-mode]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] Issuing Cards API family describes issuing physical or virtual cards to cardholders. The standard routes create, update, retrieve and list Cards (raw lines 7–23 and 53). See [[stripe-issuing#Cardholders and cards]] for the separate resources.

## Card routes and events

| Operation | Route |
| --- | --- |
| [[source-stripe-api-issuing-cards-create|Create a Card]] | `POST /v1/issuing/cards` |
| [[source-stripe-api-issuing-cards-update|Update a Card]] | `POST /v1/issuing/cards/{id}` |
| [[source-stripe-api-issuing-cards-retrieve|Retrieve a Card]] | `GET /v1/issuing/cards/{id}` |
| [[raw/stripe-api-issuing-cards-list-2026-11-07|List Cards]] | `GET /v1/issuing/cards` |

The family lists `issuing_card.created` when a Card is created and `issuing_card.updated` when it is updated. It does not map a particular event to each shipping helper or specify delivery behavior. See [[source-stripe-api-issuing-cards-object]] for Card fields and states (raw lines 45–53).

- [[source-stripe-api-issuing-cards-object#November 2025 Clover Issuing fraud warnings]] — 2025-11-17.clover reference. Dated Issuing fraud warning fields and events.

## Test-mode shipping helpers

All five listed helpers use `POST /v1/test_helpers/issuing/cards/{id}/shipping/{action}`. These are separate tests and their listing does not establish a required shipping sequence (raw lines 25–43).

- Deliver — [[raw/stripe-api-issuing-cards-test-mode-deliver-2026-11-07|deliver helper]].
- Fail — [[raw/stripe-api-issuing-cards-test-mode-fail-2026-11-07|fail helper]].
- Return — [[source-stripe-api-issuing-cards-test-mode-return|return helper]].
- Ship — [[raw/stripe-api-issuing-cards-test-mode-ship-2026-11-07|ship helper]].
- Submit — [[raw/stripe-api-issuing-cards-test-mode-submit-2026-11-07|submit helper]].

- [[raw/stripe-changelog-acacia-2024-10-28-testmode-helper-shipping-status-2026-11-07]] — 2024-10-28.acacia reference. Physical Issuing Card test helper for the submitted state.

### August 2022 physical Issuing Card shipping test helpers

In API version `2022-08-01`, newly created physical Issuing Cards in test mode stopped automatically progressing from `pending` to `delivered`. The changelog introduced dedicated shipping simulation endpoints with the suffixes `ship`, `deliver`, `return`, and `fail` under `/v1/test_helpers/issuing/cards/:card/shipping/` (Changelog raw lines 5–18 and 22–29).

The changelog covers physical cards in test mode and lists four helpers. Use the November 2026 family routes above for the separate `submit` helper and the [[source-stripe-api-issuing-cards-object|Card object reference]] for shipping fields.

## Raw Sources

- [[raw/stripe-changelog-2022-08-01-endpoints-shipping-status-cards-2026-11-07|Physical Issuing Card shipping status test helpers, API 2022-08-01]]
- [[raw/stripe-api-issuing-cards-2026-11-07|Issuing Cards API family, captured 2026-11-07]]

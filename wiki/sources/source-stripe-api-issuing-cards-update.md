---
title: "Stripe Issuing — Update a card"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/cards/update"
raw_files:
  - "stripe-api-issuing-cards-update-2026-11-07.md"
tags: [stripe, issuing, cards, api, status]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/issuing/cards/{id}` to update an existing Issuing Card. It sets supplied parameters and leaves omitted parameters unchanged. The Card ID is required and a valid identifier returns an updated Card (raw lines 5–15, 100–103 and 141–143).

## Status and cancellation

The parameter table says past-due Cardholder requirements may block Card activation. Inactive Cards decline with `card_inactive`. Canceled Cards decline with `card_canceled`, and cancellation is permanent. When canceling for loss or theft, the reference says to provide the corresponding `cancellation_reason`. See [[source-stripe-api-issuing-cards-object#Card activation and cancellation]] (raw lines 105–112 and 129–139).

> [!warning] Omitted status
> The `status` row says the default is `inactive`. The Update introduction says omitted fields stay unchanged, and the `2026-10-28.endive` metadata-only example shows an active non-live Card. Do not treat omission of status as a deactivation request (raw lines 7, 9–16, 70–85 and 129–139).

- [[source-stripe-issuing-connect-cardholders-and-cards]] — November 2026 Stripe guide — Connected accounts, cardholders, and cards.

## Field locators

`financial_account` can reassign the Card to another Financial Account. The reference does not specify account eligibility. For PIN, shipping, spending controls and metadata clearing, see raw lines 114–127 and the linked field queries.

- [[raw/stripe-changelog-acacia-2024-09-30-issuing-address-validation-2026-11-07]] — Separate Acacia archived address validation mode for Issuing physical card shipping.

- [[source-stripe-issuing-cards-physical-address-validation]] — November 2026 Stripe guide — Physical cards address validation.

- [[source-stripe-issuing-cards-physical-ship-cards]] — November 2026 Stripe guide — Ship cards.

## Related

- [[source-stripe-api-issuing-cards]] — Cards API and events.
- [[source-stripe-api-issuing-cardholders-object]] — separate Cardholder states.
- [[stripe-issuing#Cardholders and cards]] — card resource context.

## Raw Sources

- [[raw/stripe-api-issuing-cards-update-2026-11-07|Update an Issuing Card, captured 2026-11-07]]

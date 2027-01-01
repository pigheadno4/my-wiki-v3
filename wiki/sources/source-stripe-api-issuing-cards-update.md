---
title: "Stripe Issuing — Update a card"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/cards/update"
raw_files:
  - "stripe-api-issuing-cards-update-2026-12-29.md"
  - "stripe-api-issuing-cards-update-2026-11-07.md"
tags: [stripe, issuing, cards, api, status]
---

## December 29, 2026 · Update a card

`POST /v1/issuing/cards/{id}` updates only the supplied fields of an existing Issuing `Card`. Omitting `status` leaves the card’s status unchanged.

- Past-due Cardholder requirements may prevent activation. Set `status` to `inactive` to decline authorizations with `card_inactive`.
- Cancellation is permanent and declines authorizations with `card_canceled`. For loss or theft, supply `lost` or `stolen` as the corresponding `cancellation_reason`.

On 2026-11-07, the optional `status` description said it defaulted to `inactive` despite the instruction that omitted parameters stay unchanged (lines 7 and 129–130). On 2026-12-29, Stripe removed that default statement and retained the omission rule (lines 7 and 129–130). The curl example also added a trailing colon to the secret key argument and changed `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive` (both captures, lines 12–15).

Evidence — [[raw/stripe-api-issuing-cards-update-2026-12-29|Update a card, December 29]] · 2026-12-29 lines 7–15, 100–115, 117–139 and 141–143 cover update semantics, the request, card identification, editable fields, status and the return value.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-api-issuing-cards-update-2026-12-29|December 29, 2026 · Update a card]]

- [[raw/stripe-api-issuing-cards-update-2026-11-07|Update an Issuing Card, captured 2026-11-07]]

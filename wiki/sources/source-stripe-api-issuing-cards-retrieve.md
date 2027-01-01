---
title: "Stripe Issuing — Retrieve a card"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/cards/retrieve"
raw_files:
  - "stripe-api-issuing-cards-retrieve-2026-12-29.md"
  - "stripe-api-issuing-cards-retrieve-2026-11-07.md"
tags: [stripe, issuing, cards, api, expand]
---

## December 29, 2026 · Retrieve a card

`GET /v1/issuing/cards/{id}` returns an Issuing `Card` for a valid Card ID. The December 29, 2026 reference no longer specifies the response for a deleted Card ID.

Supply the required string `id`. The example shows an active virtual Card with `livemode=false` and does not establish how deleted Cards are handled.

On November 7, 2026, Returns documented a subset of Card data with `deleted=true` for a deleted Card ID (line 104). On December 29, 2026, Returns omits that case (line 104). The required `id` is unchanged (both captures, lines 97–100). The cURL example adds a trailing colon to the secret key argument and changes `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive` (both captures, lines 12–14).

Evidence — [[raw/stripe-api-issuing-cards-retrieve-2026-12-29|Retrieve a card, December 29]] · Request lines 9–15, Response lines 17–22 and 64–82, Parameters and Returns lines 97–104

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `GET /v1/issuing/cards/{id}` to retrieve an Issuing Card by a required Card ID. A valid identifier returns an Issuing Card. A deleted Card ID returns a subset of the Card's data including `deleted=true`. The capture does not name the other fields in that subset or describe how to delete a Card (raw lines 5–15 and 97–104).

## Example and expansion

The `2026-10-28.endive` request example supplies only the Card ID. Its non-live response shows an active virtual Card without an expansion request or a deleted response example (raw lines 9–22 and 64–95).

The separate [[source-stripe-api-issuing-cards-object#Virtual-card credential fields|Issuing Card object reference]] requires explicit `expand` on Retrieve for full card number and CVC, and limits both includable fields to virtual Cards. See object capture lines 246–247 and 270–271, and [[source-stripe-api-expanding-objects]] for the general v1 expansion mechanism.

- [[source-stripe-issuing-cards-virtual]] — November 2026 Stripe guide — Virtual cards with Issuing.

## Related

- [[source-stripe-api-issuing-cards]] — family and event routes.
- [[stripe-issuing#Cardholders and cards]] — Card and Cardholder context.

- [[source-stripe-api-issuing-cards-object#April 2026 Dahlia Issuing Card fulfillment failure]] — 2026-04-22.dahlia reference. Dated Issuing Card fulfillment cancellation and replacement references.

## Raw Sources

- [[raw/stripe-api-issuing-cards-retrieve-2026-12-29|December 29, 2026 · Retrieve a card]]

- [[raw/stripe-api-issuing-cards-retrieve-2026-11-07|Retrieve an Issuing Card, captured 2026-11-07]]

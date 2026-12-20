---
title: "Stripe Issuing — Retrieve a card"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/cards/retrieve"
raw_files:
  - "stripe-api-issuing-cards-retrieve-2026-11-07.md"
tags: [stripe, issuing, cards, api, expand]
---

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

- [[raw/stripe-api-issuing-cards-retrieve-2026-11-07|Retrieve an Issuing Card, captured 2026-11-07]]

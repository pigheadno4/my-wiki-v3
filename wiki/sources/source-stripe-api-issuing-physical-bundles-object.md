---
title: "Stripe Issuing — Physical Bundle object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/physical_bundles/object"
raw_files:
  - "stripe-api-issuing-physical-bundles-object-2026-11-07.md"
tags: [stripe, issuing, cards, physical-bundles, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes `issuing.physical_bundle`. It exposes a bundle's available `features`, whether it can be used to create Cards, and who manages its design and inventory. See the [features query](https://docs.stripe.com/api/issuing/physical_bundles/object.md?query=features) for the linked detail (raw lines 24–42).

## Availability and fulfillment

| Status | Documented behavior |
| --- | --- |
| `active` | Can create cards that fulfill immediately. |
| `review` | Can create cards, but fulfillment waits for bundle activation. |
| `inactive` | Cannot be used to create cards. |

`standard` bundles are publicly available offerings with Stripe-managed design and inventory. A `custom` bundle is available only to the customer for whom it was made, and that customer manages its design and inventory. The non-live example illustrates one active standard bundle with a required logo and optional carrier text. Those feature settings are specific to the fixture (raw lines 9–22 and 41–60).

- [[source-stripe-api-issuing-cards-object#September 2025 Clover Issuing Card second line]] — 2025-09-30.clover reference. Dated optional physical card second-line text and bundle requirement.

- [[source-stripe-issuing-cards-choose-bundle]] — November 2026 Stripe guide — Choose your physical bundle.

- [[source-stripe-issuing-cards-physical]] — November 2026 Stripe guide — Physical cards.

- [[source-stripe-issuing-cards-physical-card-bundle-selections]] — November 2026 Stripe guide — Customize card bundle.

- [[source-stripe-issuing-cards-physical-order-custom-bundle]] — November 2026 Stripe guide — Order a custom bundle.

## Related

- [[source-stripe-api-issuing-personalization-designs-create]] — Physical Bundle input for design creation.
- [[source-stripe-api-issuing-personalization-designs-object]] — separate design and fulfillment states.
- [[stripe-issuing#Physical cards and personalization]] — issuer fulfillment context.

- [[source-stripe-api-issuing-personalization-designs]] — Personalization Designs API family, with configuration and test helpers.

## Related raw API references

- [[raw/stripe-api-issuing-physical-bundles-2026-11-07|Physical Bundles API family — retrieve and list routes]].

## Raw Sources

- [[raw/stripe-api-issuing-physical-bundles-object-2026-11-07|Issuing Physical Bundle object, captured 2026-11-07]]

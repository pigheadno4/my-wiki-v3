---
title: "Stripe Issuing — Personalization Design object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/personalization_designs/object"
raw_files:
  - "stripe-api-issuing-personalization-designs-object-2026-11-07.md"
tags: [stripe, issuing, cards, personalization, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes `issuing.personalization_design` and its expandable Physical Bundle, optional logo and carrier text. Logo and carrier text require support from the selected bundle. A logo is a File with purpose `issuing_logo`. Use a 1000 × 200 pixel binary PNG with a black logo on a white background. Grayscale is excluded (raw lines 31–43 and 60–61).

## Status and fulfillment

| Design status | Documented behavior |
| --- | --- |
| `active` | The design can create cards that fulfill immediately. |
| `review` | The design can create cards, which fulfill only after design activation. |
| `inactive` | A deactivated design cannot create cards. |
| `rejected` | A design rejected in review cannot create cards. |

These are design states. See the separate [[source-stripe-api-issuing-cards-object]] for card status and shipping (raw lines 69–82).

`preferences` describes whether the design is used when none is specified. `rejection_reasons` describes why review rejected it. Use the raw query links for nested fields. The example marked `livemode=true` shows a design in `review` with empty rejection arrays. It does not demonstrate approval, fulfillment, or a completed delivery (raw lines 9–29 and 63–67).

- [[source-stripe-issuing-cards-artwork-templates]] — November 2026 Stripe guide — Artwork templates.

- [[source-stripe-issuing-cards-choose-bundle]] — November 2026 Stripe guide — Choose your physical bundle.

- [[source-stripe-issuing-cards-physical]] — November 2026 Stripe guide — Physical cards.

- [[source-stripe-issuing-cards-physical-card-bundle-selections]] — November 2026 Stripe guide — Customize card bundle.

## Related

- [[source-stripe-api-issuing-personalization-designs]] — family routes, events and test helpers.
- [[source-stripe-api-issuing-physical-bundles-object]] — physical bundle options.
- [[stripe-issuing#Physical cards and personalization]] — design and physical fulfillment context.

## Raw Sources

- [[raw/stripe-api-issuing-personalization-designs-object-2026-11-07|Issuing Personalization Design object, captured 2026-11-07]]

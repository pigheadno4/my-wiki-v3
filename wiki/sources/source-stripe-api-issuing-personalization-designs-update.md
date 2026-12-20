---
title: "Stripe Issuing — Update a personalization design"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/personalization_designs/update"
raw_files:
  - "stripe-api-issuing-personalization-designs-update-2026-11-07.md"
tags: [stripe, issuing, cards, personalization, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/issuing/personalization_designs/{id}`. Supply the required design ID to receive the updated Personalization Design (raw lines 5–16, 44–47 and 77–79).

## Bundle options and lookup-key transfer

Update lists `physical_bundle` as optional (raw lines 68–69). The separate [[source-stripe-api-issuing-personalization-designs-create|Create operation]] requires it (Create capture lines 47–48). The Update capture does not specify eligibility by account, bundle or current design status.

- A Card logo requires a bundle that supports logos and a File with purpose `issuing_logo`. [Carrier text](https://docs.stripe.com/api/issuing/personalization_designs/update.md?query=carrier_text) also requires support from the bundle. For default-design fields, see the [preferences query](https://docs.stripe.com/api/issuing/personalization_designs/update.md?query=preferences) (raw lines 49–54 and 68–72).
- `lookup_key` is limited to 200 characters. `transfer_lookup_key=true` atomically removes the key from the existing design and assigns it to the target design (raw lines 55–58 and 74–75).
- An empty string sets the display name to null. The display name is limited to 200 characters. Empty values clear an individual metadata key or the entire map (raw lines 60–66).

The `2026-10-28.endive` example changes metadata only. The example response is marked `livemode=true` and shows `status=review`. It does not show a live execution, a review-state transition or the result of transferring a lookup key (raw lines 9–42).

## Related

- [[source-stripe-api-issuing-personalization-designs-create]] — requirements for a new design.
- [[source-stripe-api-issuing-personalization-designs-object]] — image, status and fulfillment rules.
- [[source-stripe-api-issuing-personalization-designs]] and [[stripe-issuing#Physical cards and personalization]] — design and physical-card context.

## Raw Sources

- [[raw/stripe-api-issuing-personalization-designs-update-2026-11-07|Update an Issuing Personalization Design, captured 2026-11-07]]

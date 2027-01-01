---
title: "Stripe Issuing — Create a personalization design"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/personalization_designs/create"
raw_files:
  - "stripe-api-issuing-personalization-designs-create-2026-11-07.md"
tags: [stripe, issuing, cards, personalization, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/issuing/personalization_designs`. It takes a required Physical Bundle ID and returns the created design. A logo file must have purpose `issuing_logo` and the selected bundle must support card logos. A bundle must also support carrier text for the optional `carrier_text` input (raw lines 5–7, 45–54 and 75–77). See [[source-stripe-api-issuing-physical-bundles-object]] for Physical Bundle fields and compatibility constraints.

## Lookup key and preferences

An optional `lookup_key` is a stable string for finding a design and is limited to 200 characters. With `transfer_lookup_key=true`, Stripe atomically removes the key from the existing design and assigns it to the new one. The capture gives no conflict handling contract when this flag is absent. See raw lines 56–73 for the lookup key, name, metadata and preferences controlling whether the design is used when no design is specified.

The `2026-10-28.endive` request example provides a name, non-default preference, logo and Physical Bundle. The response shows `livemode=true`, `status=review` and a lookup key. The example does not demonstrate transfer of a key, an actual live submission, or completion of design review (raw lines 9–43).

## Related

- [[source-stripe-api-issuing-personalization-designs]] and [[source-stripe-api-issuing-personalization-designs-update]] — design API and updates.
- [[source-stripe-api-issuing-physical-bundles-object]] — bundle options.
- [[source-stripe-api-issuing-cards-create]] — separate Card creation.
- [[stripe-issuing#Physical cards and personalization]] — issuer fulfillment context.

## Raw Sources

- [[raw/stripe-api-issuing-personalization-designs-create-2026-11-07|Create an Issuing Personalization Design, captured 2026-11-07]]

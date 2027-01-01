---
title: "Stripe — Create a Tax Location"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax/location/create"
raw_files:
  - "stripe-api-tax-location-create-2026-11-07.md"
tags: [stripe, api-v1, stripe-tax, tax-location]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/tax/locations` to create a location for [[stripe-tax|tax calculations]] on a service, ticket or other product. The API requires a physical `address` and a `type`. A venue or service `description` is optional. It returns a TaxLocation with its ID, address, type and description. The linked [address schema](https://docs.stripe.com/api/tax/location/create.md?query=address) locates the nested fields (raw lines 5–7, 11–22 and 44–60).

`performance` is the only supported type listed by this reference. Its tax basis is the location of the performance or event rather than the customer's address. The `2026-10-28.endive` secret-key fixture uses a performance location in Boulder, Colorado, and the sample response shows `livemode=true`. The fixture does not establish live execution, geographic rollout or how a given calculation selects the location (raw lines 11–42 and 49–53).

## Related Pages

- [[source-stripe-api-tax-location-object]] — Tax Location fields.
- [[source-stripe-api-tax-calculations-create]] — Separate calculation input and performance-location specimen.
- [[source-stripe-api-tax-calculations-line-items-object]] — Performance venue selection and conditional customer-address override.
- [[source-stripe-checkout-collect-taxes#Calculate Tax]] — Custom Tax API context.

## Raw Sources

- [[raw/stripe-api-tax-location-create-2026-11-07|Create a Tax Location API, captured 2026-11-07]]

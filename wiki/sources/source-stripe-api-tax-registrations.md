---
title: "Stripe — Tax Registrations API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax/registrations"
raw_files:
  - "stripe-api-tax-registrations-2026-11-07.md"
tags: [stripe, api-v1, stripe-tax, tax-registrations]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] API family describes a Tax Registration as the record that tells Stripe your business is registered to collect tax in a region, enabling [[stripe-tax|automatic tax collection]] there. Creating the Stripe record does not register your business with the relevant authorities (raw lines 25–27).

- [[raw/stripe-changelog-acacia-2024-10-28-tax-registration-new-countries-2026-11-07]] — 2024-10-28.acacia reference. Nine dated Tax Registration country_options additions on Create and object.

## Related Pages

- [[source-stripe-api-tax-registrations-create]] — Create a Stripe Tax Registration.
- [[source-stripe-api-tax-registrations-update]] — Update the registration.
- [[source-stripe-api-tax-registrations-object]] — Registration fields and status.
- [Retrieve a registration](https://docs.stripe.com/api/tax/registrations/retrieve.md) and [list registrations](https://docs.stripe.com/api/tax/registrations/all.md) — Additional family routes (raw lines 17–23).
- [Using the Registrations API](https://docs.stripe.com/tax/registrations-api.md) and [registering to collect tax](https://docs.stripe.com/tax/registering.md) — Separately linked guides (raw lines 25–29).

- [[raw/stripe-api-tax-registrations-all-2026-11-07]] — List Tax Registrations by documented status.

- [[raw/stripe-api-tax-registrations-retrieve-2026-11-07]] — Retrieve a Tax Registration by ID.

## Raw Sources

- [[raw/stripe-api-tax-registrations-2026-11-07|Tax Registrations API family, captured 2026-11-07]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-tax-registrations-api-2026-11-07|tax/registrations-api · 2026-11-07]] — Registrations API guide for adding, scheduling, and checking active tax registrations for Connect platform and Direct usage.
  - Connect platform `?tax-integration=connect-platform` (uncollected)
  - Direct usage `?tax-integration=direct` (uncollected)

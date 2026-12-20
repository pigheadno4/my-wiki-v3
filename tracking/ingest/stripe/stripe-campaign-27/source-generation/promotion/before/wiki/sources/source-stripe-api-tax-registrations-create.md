---
title: "Stripe — Create a Tax Registration"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax/registrations/create"
raw_files:
  - "stripe-api-tax-registrations-create-2026-11-07.md"
tags: [stripe, api-v1, stripe-tax, tax-registrations]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/tax/registrations` to create and return a [[stripe-tax|Tax Registration]]. Supply `active_from`, an ISO alpha-2 `country`, and `country_options` for that country. `active_from` accepts `now` or a future Unix-seconds timestamp. Optional `expires_at` ends activity at that timestamp. Without it, the registration remains active indefinitely once activated (raw lines 5–7 and 87–103). The [country options query](https://docs.stripe.com/api/tax/registrations/create.md?query=country_options) points to the nested schema.

Both `2026-10-28.endive` secret-key fixtures set `active_from=now`. One shows California state sales tax and the other Colorado admissions tax with jurisdiction `07850`. Their responses show `active`, `livemode=false` and no expiry. These are examples of recording registration in Stripe (raw lines 13–44 and 46–85).

- [[raw/stripe-changelog-acacia-2024-09-30-support-us-state-sales-tax-elections-api-2026-11-07]] — Acacia US state sales-tax election fields on registration creation.

- [[raw/stripe-changelog-acacia-2024-10-28-tax-registration-new-countries-2026-11-07]] — 2024-10-28.acacia reference. Nine dated Tax Registration country_options additions on Create and object.

- [[raw/stripe-changelog-acacia-2024-12-18-tax-registration-21-new-countries-2026-11-07]] — 2024-12-18.acacia reference. Tax Registration country and country-specific options matrix.

- [[raw/stripe-changelog-basil-2025-04-30-additional-tax-registration-countries-2026-11-07]] — 2025-04-30.basil reference. Twelve Tax Registration Create and object country_options additions. See raw lines 15–34 for the exact dated list.

- [[raw/stripe-changelog-clover-2025-10-29-stripe-tax-taiwan-remote-support-2026-11-07]] — 2025-10-29.clover reference. Dated Taiwan remote-seller Stripe Tax registration support.

## Related Pages

- [[source-stripe-api-tax-registrations]] — Tax Registrations family and the separate process of registering with authorities.
- [[source-stripe-api-tax-registrations-object]] — Activation, expiry and status fields.
- [[source-stripe-api-tax-registrations-update]] — Update activation and expiry.

## Raw Sources

- [[raw/stripe-api-tax-registrations-create-2026-11-07|Create a Tax Registration API, captured 2026-11-07]]

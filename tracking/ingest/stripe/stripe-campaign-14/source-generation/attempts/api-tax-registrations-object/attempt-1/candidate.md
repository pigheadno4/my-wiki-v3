---
title: "Stripe — Tax Registration object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax/registrations/object"
raw_files:
  - "stripe-api-tax-registrations-object-2026-11-07.md"
tags: [stripe, api-v1, stripe-tax, tax-registrations]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference defines the `tax.registration` object for [[stripe-tax|Stripe Tax]]. `active_from` is the activation time. The separate `created` field is the object creation time. Nullable `expires_at` ends registration activity when set. Without it, the object stays active indefinitely once activated. All three timestamps are in Unix seconds (raw lines 28–49).

`status` is a convenience value derived from `active_from` and `expires_at`. It is `scheduled` before activation, `active` while current, or `expired` when no longer active. `country` is an ISO alpha-2 code. The linked [country options schema](https://docs.stripe.com/api/tax/registrations/object.md?query=country_options) locates country-specific fields (raw lines 39–43 and 54–64).

The test-mode fixture shows a US California state-sales-tax entry with `status=active` and `expires_at=null`. The example supplies no live registration or filing outcome (raw lines 9–26).

## Related Pages

- [[source-stripe-api-tax-registrations]] — Registration family and separate external registration scope.
- [[source-stripe-api-tax-registrations-create]] and [[source-stripe-api-tax-registrations-update]] — Separate write operations.
- [[source-stripe-checkout-collect-taxes#Setup]] — Checkout tax integration context.

## Raw Sources

- [[raw/stripe-api-tax-registrations-object-2026-11-07|Tax Registration object API, captured 2026-11-07]]

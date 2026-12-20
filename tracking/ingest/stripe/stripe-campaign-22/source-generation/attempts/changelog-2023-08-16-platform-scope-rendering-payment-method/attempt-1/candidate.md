---
title: "Stripe — PaymentMethod object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/payment_methods/object"
raw_files:
  - "stripe-changelog-2023-08-16-platform-scope-rendering-payment-method-2026-11-07.md"
  - "stripe-api-payment-methods-object-2026-11-07.md"
tags: [stripe, api-v1, payment-methods, customers, redisplay]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference defines the `payment_method` response object. `type` identifies the same-named hash with method-specific details. Common fields include billing details, creation time, live mode and nullable metadata. The nullable, expandable `customer` identifies the Customer to which the method is saved. It is unset if no Customer owns the saved method (raw lines 51–57, 101–132, 170–177 and 254–255).

### August 2023 platform-scoped bank PaymentMethod fingerprints

The `2023-08-16` changelog says that when a Connect platform views a PaymentMethod of type `us_bank_account`, `acss_debit`, `sepa_debit`, `bacs_debit` or `au_becs_debit`, Stripe renders its fingerprint in the viewing platform's scope instead of the owning connected merchant's scope. The statement concerns the five listed types and the platform view (Changelog raw lines 5–13 and 17–24). The note points to the separate [[source-stripe-api-cards-object#January 2018 Connect fingerprint scope|January 2018 Card and Bank Account change]].

## Redisplay and custom methods

Checkout and Elements use the nullable `allow_redisplay` field to decide whether the method can be shown as saved. The documented value when the field was not set is `unspecified`. `always` allows redisplay and `limited` restricts it to an applicable context, such as a particular subscription. See [[stripe-saved-payment-methods]] for the separate product and consent rules (raw lines 71–81).

The `custom` type represents a user-defined method Stripe does not process. The object reference excludes its use in PaymentIntents and SetupIntents. See [[stripe-custom-payment-methods]] for the separate integration options (raw lines 128–129 and 308–309).

The non-live US bank example has `customer=null` and `allow_redisplay=unspecified`. The example and type enum do not establish account eligibility or payment success. The method-specific query links lead to separate field descriptions (raw lines 9–49 and 254–450).

## Related

- [[source-stripe-payment-methods#PaymentMethod object structure]] — General instrument structure and operations.
- [[stripe-payment-methods]] — Supported payment methods and integration routes.

## Raw Sources

- [[raw/stripe-changelog-2023-08-16-platform-scope-rendering-payment-method-2026-11-07|Platform-scoped fingerprints for five bank PaymentMethods, API 2023-08-16]]
- [[raw/stripe-api-payment-methods-object-2026-11-07|PaymentMethod object API, captured 2026-11-07]]

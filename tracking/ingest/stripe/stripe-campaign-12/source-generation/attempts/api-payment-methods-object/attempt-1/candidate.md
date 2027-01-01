---
title: "Stripe — PaymentMethod object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/payment_methods/object"
raw_files:
  - "stripe-api-payment-methods-object-2026-11-07.md"
tags: [stripe, api-v1, payment-methods, customers, redisplay]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference defines the `payment_method` response object. `type` identifies the same-named hash with method-specific details. Common fields include billing details, creation time, live mode and nullable metadata. The nullable, expandable `customer` identifies the Customer to which the method is saved. It is unset if no Customer owns the saved method (raw lines 51–57, 101–132, 170–177 and 254–255).

## Redisplay and custom methods

Checkout and Elements use the nullable `allow_redisplay` field to decide whether the method can be shown as saved. The documented value when the field was not set is `unspecified`. `always` allows redisplay and `limited` restricts it to an applicable context, such as a particular subscription. See [[stripe-saved-payment-methods]] for the separate product and consent rules (raw lines 71–81).

The `custom` type represents a user-defined method Stripe does not process. The object reference excludes its use in PaymentIntents and SetupIntents. See [[stripe-custom-payment-methods]] for the separate integration options (raw lines 128–129 and 308–309).

The non-live US bank example has `customer=null` and `allow_redisplay=unspecified`. The example and type enum do not establish account eligibility or payment success. The method-specific query links lead to separate field descriptions (raw lines 9–49 and 254–450).

## Related

- [[source-stripe-payment-methods#PaymentMethod object structure]] — General instrument structure and operations.
- [[stripe-payment-methods]] — Supported payment methods and integration routes.

## Raw Sources

- [[raw/stripe-api-payment-methods-object-2026-11-07|PaymentMethod object API, captured 2026-11-07]]

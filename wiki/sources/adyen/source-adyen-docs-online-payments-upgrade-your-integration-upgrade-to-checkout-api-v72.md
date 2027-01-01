---
title: "Adyen Checkout API v72 request-value upgrade checks"
type: source
date_ingested: 2026-10-15
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/upgrade-your-integration/upgrade-to-checkout-api-v72"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/online-payments/upgrade-your-integration/upgrade-to-checkout-api-v72/2026-12-27.md"
  - "adyen/docs/online-payments/upgrade-your-integration/upgrade-to-checkout-api-v72/2026-09-15.md"
tags: [adyen, online-payments, checkout-api, api-version, migration, validation]
---

## Overview

The December 27, 2026 guide requires online payments integrators to validate request values before using Checkout API v72. To continue sending enhanced scheme data, move its fields from `additionalData` to `enhancedSchemeData`. Retaining the old enhanced scheme fields in a v72 payment request causes a validation error (lines 19, 61).

## Key takeaways

The API credential needs the Checkout webservice role. The Customer Area user needs either Merchant admin or Manage API credentials (lines 25–28).

The validation table caps `captureDelayHours` at 672 hours (28 days), `reference` at 80 characters and metadata keys and values at 20 and 80 characters respectively. `returnUrl` must meet RFC 2396, fit within 1024 characters and use URL encoding for spaces or special letters. `dateOfBirth` requires YYYY-MM-DD, but the example `2005-03-01` conflicts with its 2025 caption (lines 36–57).

Update `/sessions` for Sessions or `/payments` for Advanced. With manual capture, also update `/payments/{paymentPspReference}/captures`. Make a test payment and check for a successful response (lines 65–75).

Use the airline, car rental, Level 2/3, lodging and temporary services mappings (lines 79–197). Temporary services requires `enhancedSchemeData.levelTwoThree` for customer reference and tax and `enhancedSchemeData.temporaryServices` for all other fields (lines 77, 189–197).

> [!info] Documentation changes
> On 2026-09-15, the guide described request-value validation and ended with the validation table (lines 19, 30–57). On 2026-12-27, it explicitly calls the changes breaking and requires integrators who continue sending enhanced scheme data to replace its `additionalData` fields before using v72. Old enhanced scheme fields in a v72 payment request cause a validation error (lines 19, 59–61). The revision adds separate Sessions and Advanced instructions, a manual capture step, a test response check and industry mappings (lines 63–197). The access requirements and validation rules remain unchanged (both captures, lines 25–28, 36–57). Both retain the conflicting `2005-03-01` example and March 1, 2025 caption (line 39 in each). September’s silence does not establish that v72 accepted the old fields then.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen guide is a **Checkout API v72 request-value validation checklist** for an online-payments integration using Checkout API. It says v72 introduces validation of values sent in API requests, so an upgrader must check the listed parameter values. The page does not name v71 as its only starting version, prescribe SDK-family migration steps, enumerate response error codes/actions, or prove a particular integration has upgraded or processed a payment successfully.

### Requirements and material checks · 2026-09-15

- The requirements table scopes the guide to an online-payments Checkout API integration. It lists the **Checkout webservice role** for the API credential and either **Merchant admin role** or **Manage API credentials** for the Customer Area user. These stated access prerequisites are not proof that an account has the roles or that a live request succeeds. See `Requirements`.
- `Validate the data that you send` lists exact per-parameter constraints. Examples include `captureDelayHours` at most **672** (28 days), `reference` at most **80** characters, `metadata` keys at most **20** and values at most **80** characters, and `returnUrl` in RFC 2396 format at most **1024** characters with required URL encoding for spaces/special letters. The table also covers address fields, `entityType`, `shopperEmail`, names, IP, social-security number and telephone number. Use the exact row in the raw snapshot for any implementation or validation decision.
- The `dateOfBirth` row states ISO-8601 date format `YYYY-MM-DD`, but its example `2005-03-01` is captioned March 1, **2025**. The mismatch is internal to this snapshot; do not treat the caption as the value's true year. See line 39.

### Evidence boundary · 2026-09-15

This page gives request-value constraints, not the v72 endpoint schema, a complete migration diff from a named previous version, SDK compatibility matrix, error-response contract, or hosted/provider runtime proof. Validation of local request construction cannot establish authorization, capture, webhook delivery, or live success. Related API-library or platform guides need their own evidence for those claims.

### Detail locators · 2026-09-15

- `Requirements`, lines 21–28: integration and role table.
- `Validate the data that you send`, lines 30–57: exact field lengths, formats, enum values and email rules; read the relevant row rather than assuming a constraint applies to another field.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]
- [[source-adyen-docs-online-payments-upgrade-your-integration]]

## Raw Sources

- [[raw/adyen/docs/online-payments/upgrade-your-integration/upgrade-to-checkout-api-v72/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/online-payments/upgrade-your-integration/upgrade-to-checkout-api-v72/2026-09-15|Adyen Checkout API v72 upgrade checks, 2026-09-15 snapshot]]

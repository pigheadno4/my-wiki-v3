---
title: "Stripe — Payment Method Configuration object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/payment_method_configurations/object"
raw_files:
  - "stripe-api-payment-method-configurations-object-2026-12-29.md"
  - "stripe-api-payment-method-configurations-object-2026-11-07.md"
tags: [stripe, api-v1, payment-method-configurations, connect, dynamic-payment-methods]
---

## December 29, 2026 · The Payment Method Configuration object

Stripe’s `payment_method_configuration` object now documents a nullable `vipps` attribute and explicitly includes sandbox objects among those with `livemode=false`. Check `active` to determine whether the configuration can be used for new payments.

- `is_default` identifies the configuration used when none is specified. For child configurations, `application` and `parent` identify the associated Connect application and parent configuration. Both fields are nullable.
- Vipps is a single-use card wallet used in Norway. Customers authenticate and approve payments in the Vipps app. The attribute alone does not establish merchant eligibility.

On November 7, 2026, `livemode` described live and test mode, and the attribute list went directly from `us_bank_account` to `wechat_pay` (lines 282–283, 369–373). On December 29, 2026, `livemode` explicitly covers all non-live objects, including sandbox objects, and the list adds nullable `vipps` (lines 282–283, 369–376).

Evidence — [[raw/stripe-api-payment-method-configurations-object-2026-12-29|The Payment Method Configuration object, December 29]] · Attributes, lines 183–184, 204–205, 261–262, 282–283, 309–310 and 372–373

Related — [[stripe]] · [[stripe-payment-method-configurations]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] reference defines the [[stripe-payment-method-configurations|Payment Method Configuration]] object. `active` indicates whether it can be used for new payments. `is_default` identifies the fallback when a configuration is unspecified. `livemode` distinguishes live from test mode, and `name` is the configuration's name (raw lines 172–184, 261–262, 282–283 and 294–295).

## Child links and payment methods

For child configurations, nullable `application` points to the associated Connect application and nullable `parent` points to the parent configuration. See [[source-stripe-payment-method-configurations|the implementation guide]] for the distinct charge-type selection, Dashboard workflows and integration-specific wallet notes (raw lines 204–205 and 309–310).

The schema lists nullable payment-method objects and links to their details. The test-mode fixture shows `available` and a `display_preference` with `overridable`, `preference` and `value`. Apple Pay, card, Google Pay and Link are available with the preference and value set to `on` in that fixture. Those values do not establish merchant eligibility, default wallet settings, or override resolution (raw lines 9–170 and 180–379).

- [[raw/stripe-changelog-acacia-2024-09-30-twint-support-payment-method-configuration-2026-11-07]] — Acacia archived Twint configuration and display preference scope.

- [[raw/stripe-changelog-basil-2025-04-30-add-pix-to-payment-method-configuration-2026-11-07]] — 2025-04-30.basil reference. Basil Pix Configuration Create, Update and object option for dynamic payment methods.

- [[source-stripe-pix#April 2025 Pix cross-border preview]] — 2025-04-30.preview reference. Historical US seller and Brazilian buyer Pix PaymentMethodConfiguration preview.

- [[raw/stripe-changelog-basil-2025-05-28-korea-payment-method-configuration-2026-11-07]] — 2025-05-28.basil reference. Five South Korean PaymentMethodConfiguration Create, Update and object branches.

- [[source-stripe-payment-method-configurations#November 2026 Connect multiple payment method configurations]] — Dated Connect account preferences and Checkout payment method configuration.

## Raw Sources

- [[raw/stripe-api-payment-method-configurations-object-2026-12-29|December 29, 2026 · The Payment Method Configuration object]]

- [[raw/stripe-api-payment-method-configurations-object-2026-11-07|Payment Method Configuration object API, captured 2026-11-07]]

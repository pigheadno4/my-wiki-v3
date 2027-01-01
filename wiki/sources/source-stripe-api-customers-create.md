---
title: "Stripe — Create a Customer"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/customers/create"
raw_files:
  - "stripe-api-customers-create-2026-12-29.md"
  - "stripe-changelog-clover-2025-09-30-customer-business-individual-names-2026-11-07.md"
  - "stripe-api-customers-create-2026-11-07.md"
tags: [stripe, customers, billing, invoicing, payment-methods, api]
---

## December 29, 2026 · Create a customer

Stripe’s `POST /v1/customers` creates a Customer and now documents support for up to 10 advertising attributions in the optional `marketing_attributions` array.

- When calculating taxes, supply `address`. Stripe recommends `tax` (lines 54–55, 122–123).
- Supply `source` when subscribing a customer without a valid source to automatic charges for a non-free plan. Passing `source` replaces and deletes any previous default source. To retain it, add the card through Card Create and select the default through Customer Update (lines 115–120).

The 2026-11-07 reference supported one attribution (lines 87–88). The 2026-12-29 reference supports up to 10 (lines 87–88). The curl example also changes from `2026-10-28.endive` to `2026-12-16.endive` and adds a trailing colon to the secret-key argument (both captures, lines 13–14). The examples do not establish a rollout date or minimum API version for the higher limit.

Evidence — [[raw/stripe-api-customers-create-2026-12-29|Create a customer, December 29]] · 2026-12-29 Parameters, lines 87–88 (`marketing_attributions`)

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The 2026-11-07 [[stripe|Stripe]] REST reference documents Customers v1 `POST /v1/customers` and returns a Customer on success. The `2026-10-28.endive` request sends a name and email, which the parameter list labels optional. The response illustrates a test-mode `cus_...` object (raw lines 5–50, 71–74, 93–96, 138–142).

### September 2025 Clover Customer business and individual names

The September 30, 2025 Clover changelog adds `business_name` and `individual_name` to Customers v1 Create and [[source-stripe-api-customers-update#Other billing inputs|Update]] inputs and to the [[source-stripe-api-customers-object#Response details|Customer object]]. If `name` is omitted on Create, Stripe uses `business_name` if supplied, then `individual_name`. The defaulting rule is stated for creation only. The Endive example above supplies `name` explicitly.

The direct API upgrade uses `Stripe-Version: 2025-09-30.clover`. The release gives no rule for explicit empty or null values, recomputing names on Update, older objects, character limits, or downstream display.

## Billing and payment inputs

- **Tax.** The address is required if calculating taxes. The separate `tax` object is recommended in that case. The reference links country-specific address requirements (raw lines 54–55, 122–135).
- **Invoice balance.** The optional `balance` integer is in the smallest currency unit. A negative value reduces the amount due on a future invoice, and a positive value increases it. It has its own field apart from the optional `cash_balance` configuration (raw lines 57–66).
- **Payment instrument.** Optional `payment_method` attaches a PaymentMethod by ID. The separate legacy `source` input takes a Token or Source. The reference requires a source when subscribing the Customer for automatic charges on a non-free plan if it lacks a valid source. Passing `source` creates a new source, sets it as the default, and deletes any previous default. The reference points to separate Card Create and Customer Update paths for adding another card and then choosing the default. Card validation on attachment does not establish a payment outcome (raw lines 101–102, 115–120).

- [[raw/stripe-changelog-2018-07-27-stripe-validates-email-addresses-customers-2026-11-07]] — 2018-07-27 archived Stripe API reference. Customer email validation.

- [[raw/stripe-changelog-2018-10-31-descriptions-customers-character-limit-2026-11-07]] — October 2018 archived 350-character limit for Customer `description`.

- [[source-stripe-api-customers-update#October 2024 Acacia automatic tax location validation]] — 2024-10-28.acacia reference. Customer Update tax.validate_location auto eligibility and HTTP 400 behavior.

## Return and error boundaries

The reference's return prose documents errors when an invoice payment is due and no source is passed, when a provided plan does not exist, or when a provided coupon does not exist or has expired. A returned `default_source` ID for an attached source can be expanded on retrieval. Raw lines 54–135 give the remaining identity, invoice, shipping, metadata, and test-clock fields (raw lines 138–142).

## Related

- [[stripe-subscriptions#Customer Models]] — Customers v1 and Accounts v2
- [[source-stripe-api-customers-object]] and [[source-stripe-api-customers-update]] — response and mutation details
- [[source-stripe-accounts-v2-use-accounts-as-customers]] — customer-configured Accounts v2
- [[source-stripe-inapp-finalize-payments-server#Saved cards and CustomerSession]] — mobile saved PaymentMethod context

## Raw Sources

- [[raw/stripe-api-customers-create-2026-12-29|December 29, 2026 · Create a customer]]

- [[raw/stripe-changelog-clover-2025-09-30-customer-business-individual-names-2026-11-07|September 30, 2025 Clover Customer business and individual names changelog]]
- [[raw/stripe-api-customers-create-2026-11-07|2026-11-07 Create a customer API reference]]

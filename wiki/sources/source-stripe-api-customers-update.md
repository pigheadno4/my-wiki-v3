---
title: "Stripe — Update a Customer"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/customers/update"
raw_files:
  - "stripe-api-customers-update-2026-12-29.md"
  - "stripe-changelog-acacia-2024-10-28-tax-validate-location-auto-2026-11-07.md"
  - "stripe-api-customers-update-2026-11-07.md"
tags: [stripe, customers, billing, payment-sources, invoicing, api]
---

## December 29, 2026 · Update a customer

`POST /v1/customers/:id` updates the specified Customer and leaves omitted parameters unchanged. The optional `marketing_attributions` array accepts up to 10 advertising attributions and can be set only once.

- Passing `source` replaces and deletes any previous default source. To retain it, add the card separately and select the attached source with `default_source`.
- A new valid card passed through `source` retries the latest open invoice with automatic collection enabled for each current automatically billed `past_due` subscription. This does not count as an automatic retry or change the next scheduled payment. Changing `default_source` does not trigger it.

On 2026-11-07, `invoice_settings` was followed directly by `metadata` (lines 106–110). On 2026-12-29, the reference adds optional `marketing_attributions` between them, with a one-time limit of 10 entries (lines 106–113). The curl example changes from `2026-10-28.endive` to `2026-12-16.endive` and adds a trailing colon to the secret-key argument (both captures, lines 21–24). The example does not establish when the field became available.

Evidence — [[raw/stripe-api-customers-update-2026-12-29|Update a customer, December 29]] · 2026-12-29 lines 7, 18–25, 64–68, 81–88, 106–113, 134–142 and 151–153.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The 2026-11-07 [[stripe|Stripe]] Customers v1 REST reference documents `POST /v1/customers/:id` with a required Customer ID. It sets supplied parameters and leaves omitted parameters alone. It returns the updated Customer or raises an error for invalid parameters, such as an invalid source (raw lines 5–9, 18–25, 62–65, 148–150).

## Legacy source changes and invoice retries

- Supplying `source` creates a new source, makes it the Customer's default source, and deletes the prior default if one exists. `default_source` chooses a source already attached to the Customer. The reference points PaymentMethods users to `invoice_settings.default_payment_method` (raw lines 81–88, 131–136). See [[source-stripe-payment-methods#Attach a PaymentMethod API]] for the separate PaymentMethod attachment operation and defaulting boundary.
- Supplying a new valid card through `source` retries the latest open invoice with automatic collection enabled for each current subscription that bills automatically and is `past_due`. The retry does not count as an automatic retry and does not affect the next scheduled payment for that invoice. Changing `default_source` does not trigger this retry (raw line 7).
- The `source` input is described as required if the Customer has no valid source and is being subscribed to an automatically charged non-free plan. The reference says card attachment triggers card validation (raw lines 131–136).

## Other billing inputs

`address` is required if calculating taxes and `tax` is recommended in that case. The optional invoice `balance` is in the smallest currency unit, with negative reducing future invoice amounts and positive increasing them. See raw lines 67–110 and 112–146 for billing, identity and metadata inputs. The fixture creates a Customer and then changes one metadata field with `2026-10-28.endive`. It illustrates a test-mode Customer and does not show a retry (raw lines 11–60).

- [[raw/stripe-changelog-2018-07-27-stripe-validates-email-addresses-customers-2026-11-07]] — 2018-07-27 archived Stripe API reference. Customer email validation.

- [[raw/stripe-changelog-2018-10-31-descriptions-customers-character-limit-2026-11-07]] — October 2018 archived 350-character limit for Customer `description`.

- [[source-stripe-api-customers-create#September 2025 Clover Customer business and individual names]] — 2025-09-30.clover reference. Dated Customers v1 name fields and separate request and response paths.

### October 2024 Acacia automatic tax location validation

The `2024-10-28.acacia` changelog adds `auto` to Customers v1 Update `tax.validate_location`. With `auto`, an update to an unrecognized location returns HTTP `400` after that customer's tax location has been verified. Stripe recommends the option for new Stripe Tax integrations and qualifies the release-era behavior to customers with automatic-tax-enabled subscriptions. The stated aim is to avoid invoice finalization errors caused by invalid locations (changelog raw lines 5–23, 61–68).

For validation as the address is collected, the same note gives `tax[validate_location]=immediately` on [[source-stripe-api-customers-create#Billing and payment inputs|Customer Create]]. See [[source-stripe-billing-taxes-collect|Billing tax collection]] for the subscription integration route (changelog raw line 11).

## Related

- [[stripe-subscriptions-invoices#Saved-default payment method fallback]] — invoice collection fallback
- [[stripe-subscriptions#Customer Models]] — Customers v1 and Accounts v2 routing
- [[source-stripe-api-customers-create]] and [[source-stripe-api-customers-object]] — Create and response contracts
- [[source-stripe-checkout-update-customer]] — separate attachment of a Customer to an existing Checkout Session

## Raw Sources

- [[raw/stripe-api-customers-update-2026-12-29|December 29, 2026 · Update a customer]]

- [[raw/stripe-changelog-acacia-2024-10-28-tax-validate-location-auto-2026-11-07|Customer Update tax location validation, 2024-10-28.acacia]]
- [[raw/stripe-api-customers-update-2026-11-07|2026-11-07 Update a customer API reference]]

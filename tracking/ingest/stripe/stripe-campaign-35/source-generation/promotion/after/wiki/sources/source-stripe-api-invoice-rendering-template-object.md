---
title: "Stripe — Invoice Rendering Template object"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoice-rendering-template/object"
raw_files:
  - "stripe-invoicing-invoice-rendering-template-2026-11-07.md"
  - "stripe-api-invoice-rendering-template-object-2026-11-07.md"
tags: [stripe, api-v1, invoices, rendering-templates, billing]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes `invoice_rendering_template`. Its nullable `nickname` is a brief description hidden from customers. The template's `status` is `active` or `archived`. Its integer `version` increases by one when a template update changes a field that controls invoice rendering (raw lines 21–48).

The non-live object fixture shows an active template at version 1. The capture does not list every field that controls rendering. A template's revision number is separate from the API version used by the request (raw lines 9–19 and 41–48). The separate [2024-09-30 Acacia release note](https://docs.stripe.com/changelog/acacia/2024-09-30/invoice-rendering-template-version) documents `template_version` on Invoice rendering in create, update and object surfaces (Acacia capture lines 15–21).

- [[raw/stripe-changelog-acacia-2024-09-30-invoice-rendering-template-version-2026-11-07]] — Pinned Acacia note on template revision version, separate from the November Retrieve selector.

- [[raw/stripe-changelog-acacia-2024-09-30-invoice-rendering-template-parameter-2026-11-07]] — Acacia template field on Customer and Invoice.

- [[raw/stripe-changelog-acacia-2024-09-30-invoice-rendering-template-resource-2026-11-07]] — Acacia introduction of the Invoice Rendering Template resource.

- [[source-stripe-invoicing-group-line-items#November 2026 invoice line grouping with CEL]] — Invoice rendering line grouping, expression rules and dated scope.

## November 2026 applying invoice rendering templates

The [November 2026 guide](https://docs.stripe.com/invoicing/invoice-rendering-template) says template creation is available only in Dashboard **Billing settings → Invoices → Templates**. The API can assign existing templates to draft invoices or set customer defaults. Templates reuse memo, footer and custom field values and can define line item groups through Common Expression Language (CEL) rules. The guide puts grouping rule configuration inside rendering templates. Preview with an applicable invoice ID. Values set directly on that invoice override corresponding template values in the preview. See [[source-stripe-invoicing-customize#November 2026 Stripe invoice customization|invoice customization]] and [[source-stripe-invoicing-group-line-items#November 2026 invoice line grouping with CEL|CEL line grouping]].

- **Dashboard.** Apply a template in the Invoice editor, in the Subscription editor for the subscription's invoices, or in a customer's invoice settings for their future invoices.
- **Draft invoices through the API.** The Invoice create examples use `rendering.template` with `customer_account` for a customer-configured Account or `customer` for a Customers v1 record. The guide permits template assignment while an invoice is in draft.
- **Customer defaults through the API.** On a customer-configured Account, set `configuration.customer.billing.invoice.rendering.template` at create or update. The Account create example separately pins `2026-10-28.preview`. On a Customers v1 record, set `invoice_settings.rendering_options.template` at create or update. Both defaults cover the customer's future invoices, including subscription-generated invoices. The guide says the API cannot apply templates directly to subscriptions, subscription schedules or quotes.
- **Accounts v2 availability in this capture.** The guide says Accounts v2 is generally available for Connect users and in public preview for other Stripe users. Preview participants specify a preview version. The guide directs users joining the preview to enable **Reusable payment methods for Global Payouts** in the Dashboard's account previews and features.

For each field, the guide orders applicable values from highest to lowest:

| Priority | Setting |
| --- | --- |
| 1 | Value directly on the invoice (Dashboard or API) or subscription (Dashboard only) |
| 2 | Template applied to the invoice (Dashboard or API) or subscription (Dashboard only) |
| 3 | Template attached to the customer (Dashboard or API) |
| 4 | Invoice settings on the customer (API only) |
| 5 | Invoice settings on the account (Dashboard only) |

The table groups invoice and subscription values within tiers 1 and 2 and leaves tie-breaking within those tiers unspecified. Updating or replacing a template applies its values to future associated invoices, subject to higher-priority settings. For example, a customer template change reaches future invoices for existing subscriptions unless a subscription template overrides the setting.

## Related

- [[source-stripe-api-invoice-rendering-template-retrieve]] — latest version and historical retrieval.
- [[source-stripe-api-invoice-rendering-template-archive]] and [[source-stripe-api-invoice-rendering-template-unarchive]] — template lifecycle operations.
- [[stripe-subscriptions-invoices]] — Invoice lifecycle, separate from template revisions.
- [[source-stripe-checkout-receipts#Invoice Creation]] — Checkout paid invoice configuration.

- [[source-stripe-api-invoices-object#April 2024 Invoice rendering field migration]] — 2024-04-10 reference. April 2024 Invoice rendering field rename.

- [[raw/stripe-changelog-acacia-2024-09-30-invoice-rendering-template-methods-2026-11-07]] — Acacia Invoice Rendering Template operation routes.

- [[source-stripe-invoicing-customize#November 2026 Stripe invoice customization]] — Invoice branding, customization and rendering context.

- [[source-stripe-api-invoice-rendering-template-object#November 2026 applying invoice rendering templates]] — Invoice rendering template defaults, version and precedence scope.

- [[source-stripe-invoicing-line-item-grouping#Early access and draft invoice summary items]] — Early-access draft summary-item API and separate line visibility rules.

## Related raw API references

- [[raw/stripe-api-invoice-rendering-template-2026-11-07|Invoice Rendering Templates API family]]

## Raw Sources

- [[raw/stripe-invoicing-invoice-rendering-template-2026-11-07|November 2026 applying invoice rendering templates guide]]
- [[raw/stripe-api-invoice-rendering-template-object-2026-11-07|Invoice Rendering Template object, captured 2026-11-07]]

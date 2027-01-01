---
title: "Stripe — Invoice Rendering Template object"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoice-rendering-template/object"
raw_files:
  - "stripe-invoicing-invoice-rendering-template-2026-12-29.md"
  - "stripe-invoicing-invoice-rendering-template-2026-11-07.md"
  - "stripe-api-invoice-rendering-template-object-2026-11-07.md"
tags: [stripe, api-v1, invoices, rendering-templates, billing]
---

## December 29, 2026 · Invoice rendering templates

Stripe’s Dashboard template editor lets you reorder supported invoice PDF sections and add up to 12 plain-text content blocks with fixed text or conditional CEL expressions. You can reuse templates across invoices and customers, including future subscription invoices.

- Create templates only in Dashboard Settings → Billing → Invoices → Templates. Configure memo, footer, custom fields or line item groups. Grouping rules require a rendering template. Select an invoice to preview, where direct invoice values override corresponding template values, then save the template (lines 15–28, 79–82).
- In the Dashboard, apply a template through the Invoice editor, Subscriptions editor or customer invoice settings. The API supports `rendering.template` on draft invoices and customer defaults through `configuration.customer.billing.invoice.rendering.template` for Accounts v2 or `invoice_settings.rendering_options.template` for Customers v1. Customer defaults include future subscription invoices. Direct API assignment to subscriptions, subscription schedules and quotes is unavailable in this guide (lines 84–169).
- The guide describes Accounts v2 as generally available for Connect and Global Payouts and in public preview for other Stripe users. Preview participants must specify a preview version. To join, enable **Reusable payment methods for Global Payouts** in Dashboard account previews and features (lines 96–102).
- For memo, footer and custom fields, direct invoice or subscription values take precedence over invoice or subscription templates, then customer templates, customer invoice settings and account invoice settings. Subscription settings and templates are Dashboard-only, customer invoice settings are API-only and account invoice settings are Dashboard-only. Template updates affect future associated invoices subject to higher-priority settings (lines 171–187).

On November 7, 2026, setup covered creating a template, configuring fields and optional CEL line groups, then entering an invoice ID to preview it (lines 22–31). On December 29, 2026, the guide also covers editing an existing template, rearranging supported PDF sections and adding up to 12 plain-text blocks with static or CEL-driven content. It describes selecting a preview invoice and saving a new or updated template (lines 22–82). The Accounts v2 general availability wording expands from Connect to Connect and Global Payouts, and the Account creation example changes from `2026-10-28.preview` to `2026-12-16.preview` (November 7 lines 47–51, 73, December 29 lines 98–102, 124). Neither the example nor the documentation dates establish a mandatory version or rollout date. Dashboard-only creation, API assignment limits and field precedence remain unchanged (November 7 lines 24, 118–136, December 29 lines 24, 169–187).

Evidence — [[raw/stripe-invoicing-invoice-rendering-template-2026-12-29|Invoice rendering templates, December 29]] · December 29, 2026 lines 22–43 for Dashboard setup and PDF layout, 45–77 for dynamic CEL examples, 79–82 for preview and save, 84–169 for assignment and Accounts v2 scope, 171–187 for precedence and updates.

Related — [[stripe]] · [[stripe-invoicing]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-invoicing-invoice-rendering-template-2026-12-29|December 29, 2026 · Invoice rendering templates]]

- [[raw/stripe-invoicing-invoice-rendering-template-2026-11-07|November 2026 applying invoice rendering templates guide]]
- [[raw/stripe-api-invoice-rendering-template-object-2026-11-07|Invoice Rendering Template object, captured 2026-11-07]]

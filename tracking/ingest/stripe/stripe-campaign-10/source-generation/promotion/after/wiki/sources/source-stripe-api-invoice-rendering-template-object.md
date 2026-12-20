---
title: "Stripe — Invoice Rendering Template object"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoice-rendering-template/object"
raw_files:
  - "stripe-api-invoice-rendering-template-object-2026-11-07.md"
tags: [stripe, api-v1, invoices, rendering-templates, billing]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes `invoice_rendering_template`. Its nullable `nickname` is a brief description hidden from customers. The template's `status` is `active` or `archived`. Its integer `version` increases by one when a template update changes a field that controls invoice rendering (raw lines 21–48).

The non-live object fixture shows an active template at version 1. The capture does not list every field that controls rendering. A template's revision number is separate from the API version used by the request (raw lines 9–19 and 41–48). The separate [2024-09-30 Acacia release note](https://docs.stripe.com/changelog/acacia/2024-09-30/invoice-rendering-template-version) documents `template_version` on Invoice rendering in create, update and object surfaces (Acacia capture lines 15–21).

## Related

- [[source-stripe-api-invoice-rendering-template-retrieve]] — latest version and historical retrieval.
- [[source-stripe-api-invoice-rendering-template-archive]] and [[source-stripe-api-invoice-rendering-template-unarchive]] — template lifecycle operations.
- [[stripe-subscriptions-invoices]] — Invoice lifecycle, separate from template revisions.
- [[source-stripe-checkout-receipts#Invoice Creation]] — Checkout paid invoice configuration.

## Related raw API references

- [[raw/stripe-api-invoice-rendering-template-2026-11-07|Invoice Rendering Templates API family]]

## Raw Sources

- [[raw/stripe-api-invoice-rendering-template-object-2026-11-07|Invoice Rendering Template object, captured 2026-11-07]]

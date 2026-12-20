---
title: "Stripe — Unarchive an invoice rendering template"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoice-rendering-template/unarchive"
raw_files:
  - "stripe-api-invoice-rendering-template-unarchive-2026-11-07.md"
tags: [stripe, api-v1, invoices, rendering-templates, billing]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/invoice_rendering_templates/{id}/unarchive`. Unarchiving makes a template usable on new Stripe objects again. The request requires the template ID. Success returns the updated template. Otherwise the call raises an error (raw lines 5–7 and 31–38).

## Example and related routes

The illustrative request uses a secret-key placeholder and `Stripe-Version: 2026-10-28.endive`. Its non-live response shows `status: active` and `version: 1`. The capture does not say how the operation handles an already-active template, changes any revision or affects existing invoices. It does not name specific errors (raw lines 11–29 and 36–38).

- [[source-stripe-api-invoice-rendering-template-archive]] — separate archive operation and existing assignment behavior.
- [[source-stripe-api-invoice-rendering-template-object]] — status and rendering revisions.
- [[stripe-subscriptions-invoices]] — overall Invoice lifecycle.

## Related raw API references

- [[raw/stripe-api-invoice-rendering-template-2026-11-07|Invoice Rendering Templates API family]]

## Raw Sources

- [[raw/stripe-api-invoice-rendering-template-unarchive-2026-11-07|Unarchive an invoice rendering template, captured 2026-11-07]]

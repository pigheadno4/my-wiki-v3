---
title: "Stripe — Retrieve an invoice rendering template"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoice-rendering-template/retrieve"
raw_files:
  - "stripe-api-invoice-rendering-template-retrieve-2026-11-07.md"
tags: [stripe, api-v1, invoices, rendering-templates, billing]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `GET /v1/invoice_rendering_templates/{id}`. The required ID identifies the template. The endpoint returns the latest template revision by default and says a specific version can be requested to retrieve an earlier revision (raw lines 5–7, 11–15 and 31–34).

## Revision selector and example

The Parameters section lists only the ID. It does not define a revision selector's name, syntax, allowed values or errors. The `Stripe-Version: 2026-10-28.endive` header in the example identifies the API version. The non-live response illustrates an active template with `version: 1` and no explicit template revision selection in the request (raw lines 11–34).

The capture says a valid ID returns an `invoice_rendering_template` and otherwise raises an error. It does not specify access to archived templates (raw lines 36–38).

## Related

- [[source-stripe-api-invoice-rendering-template-object]] — version rules and template status.
- [[source-stripe-api-invoice-rendering-template-archive]] and [[source-stripe-api-invoice-rendering-template-unarchive]] — template lifecycle operations.
- [[stripe-subscriptions-invoices]] — invoice context.

## Related raw API references

- [[raw/stripe-api-invoice-rendering-template-2026-11-07|Invoice Rendering Templates API family]]

## Raw Sources

- [[raw/stripe-api-invoice-rendering-template-retrieve-2026-11-07|Retrieve an invoice rendering template, captured 2026-11-07]]

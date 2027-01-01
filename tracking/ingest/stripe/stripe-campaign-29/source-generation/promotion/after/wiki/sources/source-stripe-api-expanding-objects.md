---
title: "Stripe — Expand API v1 responses"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/expanding_objects"
raw_files:
  - "stripe-api-expanding-objects-2026-11-07.md"
tags: [stripe, api-v1, expand, response-shaping, pagination]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes `expand` for returning more information in a v1 API response. It can replace an expandable related-object ID with the object inline or request a field omitted by default. The setting applies only to that request's response (raw lines 39–40). The separate [[source-stripe-api-v2-overview#Lists and response shaping|API v2 overview]] says v2 does not support `expand`; some v2 endpoints instead use [[source-stripe-api-includable-response-values|`include`]] (API v2 overview capture lines 32–34).

## Paths and limits

- Send several paths in the `expand` array and use dots for nested fields. The reference limits depth to four and gives `data.payment_intent.customer.default_source` as its deepest Charge list example (raw lines 41–42).
- Use the `data` prefix for list expansions. Endpoints can return expandable fields on list, create or update. Stripe warns that deep expansions on numerous list requests might slow processing (raw lines 43–44).

- [[source-stripe-api-pagination#March 2025 Basil List total_count expansion removal]] — The dated Basil List total_count removal is separate from ordinary object expansion and Search pagination.

- The reference uses Issuing Card `number` and `cvc` as examples of fields omitted by default and requestable through expansion. Field-specific access rules are outside this capture (raw line 40).

The cURL example fetches a Charge and requests both `customer` and `payment_intent.customer`. The response excerpt illustrates inline objects and contains omissions (raw lines 7–38).

- [[source-stripe-api-invoices-object#April 2026 Dahlia expandable invoicing Tax Rates]] — 2026-04-22.dahlia reference. Dated expandable tax rate on invoicing and Credit Note tax details.

- [[source-stripe-api-subscription-items-object#May 2026 preview Subscription Item billed_until expansion]] — 2026-05-27.preview reference. Dated opt-in billed_until response and later type qualification.

- [[source-stripe-api-charges-object#September 2026 Endive card Charge mandate expansion]] — 2026-09-30.endive reference. Dated Charge card-payment mandate expansion.

## Related

- [[stripe-cli#Checkout-Relevant Workflows]] — direct requests and expansion in the CLI.
- [[source-stripe-api-v2-overview]] — v1/v2 response shaping and request conventions.

## Raw Sources

- [[raw/stripe-api-expanding-objects-2026-11-07|Expanding Responses, captured 2026-11-07]]

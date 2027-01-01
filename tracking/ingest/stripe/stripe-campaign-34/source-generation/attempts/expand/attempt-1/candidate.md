---
title: "Stripe — Expand API v1 responses"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/api/expanding_objects"
raw_files:
  - "stripe-expand-2026-11-07.md"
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

## November 2026 response expansion guide

The separate November 7 `/expand` guide uses API v1 Checkout Sessions to illustrate replacing supported IDs with inline objects or including fields omitted by default. Check each property's **Expandable** label. Supply multiple array entries, use dots for nested paths and use `data` at the list position, such as `data.payment_method`. Each path has at most four properties. Deep expansions on lists can affect performance (guide raw lines 16–72, 74–142, 170–181 and 251).

Its Checkout Session retrieval requests `expand[]=line_items`. For customers represented by customer-configured Accounts v2, the guide instead points to the appropriate [[source-stripe-api-includable-response-values|v2 include parameter]] (guide raw line 20 and lines 253–261). See the [[source-stripe-api-checkout-sessions-object|Checkout Session object reference]] for the separate resource contract.

### Webhook expansion and stripe-node types

Webhook event properties cannot be auto-expanded. The guide directs webhook handlers to retrieve the object separately when they need nested expandable values. In stripe-node TypeScript, an expandable field can be an ID or object. The Customer example additionally allows `Stripe.DeletedCustomer` and `null` alongside `string` and `Stripe.Customer`. The example requests expansion before casting the field. The cast supplies compile-time typing (guide raw lines 263–283).

## Related

- [[stripe-cli#Checkout-Relevant Workflows]] — direct requests and expansion in the CLI.
- [[source-stripe-api-v2-overview]] — v1/v2 response shaping and request conventions.

## Raw Sources

- [[raw/stripe-expand-2026-11-07|November 2026 capture]]

- [[raw/stripe-api-expanding-objects-2026-11-07|Expanding Responses, captured 2026-11-07]]

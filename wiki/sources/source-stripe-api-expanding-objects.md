---
title: "Stripe — Expand API v1 responses"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/expanding_objects"
raw_files:
  - "stripe-expand-2026-12-29.md"
  - "stripe-api-expanding-objects-2026-12-29.md"
  - "stripe-expand-2026-11-07.md"
  - "stripe-expand-use-cases-2026-11-07.md"
  - "stripe-api-expanding-objects-2026-11-07.md"
tags: [stripe, api-v1, expand, response-shaping, pagination]
---

## December 29, 2026 · Expanding responses guide

Stripe API v1 callers can use `expand` to retrieve linked objects inline or request properties omitted by default. API v2 uses `include` instead, and some v2 endpoints return unrequested includable properties as `null`.

- Check the API reference for **Expandable** linked properties and **Includable** properties omitted by default. For example, pass `expand[]=line_items` when retrieving a v1 Checkout Session to include its line items.
- Supply separate array entries for multiple paths. Use dots for nesting and `data` wherever a path enters a list. Each path permits at most four levels. Many nested list expansions can slow requests.
- Webhook events cannot arrive with properties auto-expanded. Retrieve the object separately in the handler to access nested expandable values.
- In `stripe-node` with TypeScript, request expansion before casting the field to the expected object type. The PaymentIntent `customer` example also permits an ID, a deleted Customer or `null` in its declared type.

The November 7, 2026 guide directed callers representing customers with customer-configured Account objects to use `include` and illustrated `expand` with Checkout Session `line_items` (lines 20 and 253–261). The December 29, 2026 guide explains the distinction across API versions, including omission in v1 and default `null` on some v2 endpoints. It identifies the **Includable** label and adds a `line_items` response example (lines 20–24 and 257–294). The webhook definition changed, while the separate retrieval requirement remained (November 7 line 265 and December 29 line 298). These edits clarify how to select a parameter and interpret the response without establishing a runtime change.

Evidence — [[raw/stripe-expand-2026-12-29|Expanding responses guide, December 29]] · December 29, 2026 lines 20–24, 36–65, 67–88, 142–182 and 255–316 cover API versions, expansion paths, list performance, includable properties, webhooks and TypeScript.

## December 29, 2026 · Expanding Responses

Stripe API v1 callers can use `expand` to replace an expandable related-object ID with the object inline or request a supported field omitted by default. Expansion affects only that request’s response.

- Check the `expandable` label for ID fields. Use separate `expand` array entries for multiple paths and dots for nested fields, up to four levels deep.
- Start list paths with `data`, which counts toward the four levels. Deep expansions across numerous list requests can slow processing.

The November 7, 2026 reference used `data.customers` in the Charge list example (line 44). The December 29, 2026 reference uses `data.customer` (line 44). Both retain the `data` prefix and four-level limit (lines 42–44 in both captures). The example revision does not establish a runtime change.

Evidence — [[raw/stripe-api-expanding-objects-2026-12-29|Expanding Responses, December 29]] · Expanding Responses, lines 7–38 for the v1 Charge example and lines 40–44 for field eligibility, request scope, nesting and list paths.

Related — [[stripe]] · [[stripe-api-operations]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[source-stripe-api-expanding-objects#November 2026 response expansion use cases]] — Response expansion use cases, including payouts and source-object access.

## November 2026 response expansion guide

The separate November 7 `/expand` guide uses API v1 Checkout Sessions to illustrate replacing supported IDs with inline objects or including fields omitted by default. Check each property's **Expandable** label. Supply multiple array entries, use dots for nested paths and use `data` at the list position, such as `data.payment_method`. Each path has at most four properties. Deep expansions on lists can affect performance (guide raw lines 16–72, 74–142, 170–181 and 251).

Its Checkout Session retrieval requests `expand[]=line_items`. For customers represented by customer-configured Accounts v2, the guide instead points to the appropriate [[source-stripe-api-includable-response-values|v2 include parameter]] (guide raw line 20 and lines 253–261). See the [[source-stripe-api-checkout-sessions-object|Checkout Session object reference]] for the separate resource contract.

### Webhook expansion and stripe-node types

Webhook event properties cannot be auto-expanded. The guide directs webhook handlers to retrieve the object separately when they need nested expandable values. In stripe-node TypeScript, an expandable field can be an ID or object. The Customer example additionally allows `Stripe.DeletedCustomer` and `null` alongside `string` and `Stripe.Customer`. The example requests expansion before casting the field. The cast supplies compile-time typing (guide raw lines 263–283).

## November 2026 response expansion use cases

The November 7 companion guide uses `latest_charge.balance_transaction` to retrieve the fee-bearing Balance Transaction once a PaymentIntent was captured, succeeded and the ledger object is available. With `automatic_async`, which the guide dates as the default since `2024-04-10`, the balance transaction can be null immediately after confirmation, even if expanded. Watch for `charge.updated` with a populated `balance_transaction` reference. For IC+ payment fee information, use the Payment fees report (use-case raw lines 9–47).

The older sample uses `charges.data.balance_transaction` for users on `2022-08-01` or earlier. See [[source-stripe-api-payment-intents-object#November 2022 PaymentIntent charges field removal|the November 2022 field-removal note]] for the separate release history (use-case raw lines 28–37).

### Payout reconciliation expansions

For an automatic payout, the standard example lists Balance Transactions filtered by `payout` and `type=charge`, with `expand[]=data.source`. The guide excludes manual payouts from this transaction attribution. In a Connect destination-charge payout, the connected account's balance entry instead links to the transfer's payment. The connected-account example sends `Stripe-Account`, filters `type=payment`, and expands `data.source.source_transfer.source_transaction` to reach the originating Charge (use-case raw lines 49–80).

See [[source-stripe-payouts-reconciliation#API Flow|the payout reconciliation API workflow]] and [[source-stripe-api-payouts-object#Reconciliation|the Payout object's separate reconciliation readiness field]].

## Related

- [[stripe-cli#Checkout-Relevant Workflows]] — direct requests and expansion in the CLI.
- [[source-stripe-api-v2-overview]] — v1/v2 response shaping and request conventions.

## Raw Sources

- [[raw/stripe-expand-2026-12-29|December 29, 2026 · Expanding responses guide]]

- [[raw/stripe-api-expanding-objects-2026-12-29|December 29, 2026 · Expanding Responses]]

- [[raw/stripe-expand-2026-11-07|November 2026 capture]]

- [[raw/stripe-expand-use-cases-2026-11-07|November 2026 capture]]

- [[raw/stripe-api-expanding-objects-2026-11-07|Expanding Responses, captured 2026-11-07]]

---
title: "Stripe Billing Quotes"
type: concept
category: technology
tags: [stripe, billing, quotes, invoices, subscriptions]
---

## Overview

Stripe Billing Quotes model prices offered to a customer. The [[source-stripe-api-quotes|2026-11-07 Quotes API reference]] says acceptance creates an invoice, a subscription, or a subscription schedule.

## Quote lifecycle

- The [[source-stripe-api-quotes#Events|Quotes API family]] says `quote.will_expire` occurs an Automations-determined number of days before scheduled expiry.
- [[source-stripe-api-quotes-finalize|Finalize]] returns an `open` Quote on success. An optional future `expires_at` sets when it is canceled if still `open` or `draft`.
- The [[source-stripe-api-quotes-object#Lifecycle and billing outcomes|Quote object reference]] distinguishes `open`, finalized and awaiting customer action, from `accepted`, with an invoice, subscription, or subscription schedule created.

## Recipients and line items

- [[source-stripe-api-quotes-line-items-list|List Quote line items]] pages through the full ordinary line-item collection. The includable `line_items` property on Quote retrieval contains the first items only.
- [[source-stripe-api-quotes-line-items-upfront-list|List upfront Quote line items]] pages through the separate computed upfront collection. On Quote retrieval, `computed.upfront.line_items` previews its first items.
- The [[source-stripe-api-quotes-object#Recipients and line items|Quote object reference]] says in the `customer` field’s description that a Customer is required before finalization. The `customer_account` field’s description says a Customer or account is required. Each supplied value cannot change once specified. Account-only finalization and precedence when both are supplied remain unresolved.

- [[source-stripe-billing-scripts-discount-calculation]] — Early-access self-authored Billing discount scripts, including the distinct Quote-level and direct line-item paths.

## Resulting billing objects

- The [[source-stripe-api-quotes-create|Quote Create reference]] says that when the Quote produces a subscription or schedule, a future `subscription_data[effective_date]` selects a schedule and otherwise selects a subscription.
- The [[source-stripe-api-quotes-object|Quote object reference]] requires at least one recurring-price line item to create a subscription or subscription schedule.

- [[source-stripe-subscriptions-schedules#July 2026 Dahlia invoice customization and schedule phases|July 2026 Dahlia invoice customization and schedule phases]] — Dahlia Quote invoice settings on Create, Update and readback, with separate Subscription Schedule defaults and phase paths.

## Related routes

- [[source-stripe-api-quotes-pdf|Download Quote PDF]] — the 2026-11-07 reference uses the files host and requires a finalized Quote.

- [[source-stripe-billing-subscriptions-sales-led-billing]] — Sales negotiation, Quote approval and conversion into an invoice, subscription or multiphase plan, with feature-specific preview labels.

## Sources

- [[source-stripe-quotes]] — November 7, 2026 Dashboard and API guide to quote statuses, revision numbering, acceptance outcomes, cancellation and streamed PDF downloads.

> [!warning] Contradiction
> The no-code subscription instructions described finalization as acceptance, while this guide distinguished an open finalized quote from an accepted quote. See [[source-stripe-quotes]].

- [[source-stripe-quotes-clone]] — November 7, 2026 Dashboard and API guide to quote revisions, automatic cancellation and independent duplication.

- [[source-stripe-no-code-quotes]] — November 7, 2026 no-code Dashboard guide to sending quote PDFs for review and converting accepted quotes into invoices or subscriptions. Its subscription instructions describe finalization as acceptance, while the Quotes API distinguishes an `open` finalized quote from an `accepted` quote.


- [[source-stripe-api-quotes]] — 2026-11-07 API family, event triggers, and endpoint routes.

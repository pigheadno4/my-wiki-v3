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
- The November 7 [[source-stripe-api-quotes-object#Recipients and line items|Quote object reference]] says in the `customer` field’s description that a Customer is required before finalization. The `customer_account` field’s description says a Customer or account is required. Each supplied value cannot change once specified. That reference alone leaves Account-only finalization unclear. The [[source-stripe-quotes-create#December 29, 2026 · Create and send a quote|December 29 quote guide]] allows a customer-configured Account or a Customer. A draft can omit the recipient and line items, but finalization requires the recipient and at least one line item. The guide describes Accounts v2 as generally available for Connect and Global Payouts and in public preview for other Stripe users. Preview participants must specify a preview version. Precedence when both recipient fields are supplied remains unspecified.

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

## December 2026 documentation

- [[source-stripe-quotes-create#December 29, 2026 · Create and send a quote|Create and send a quote]] — December 29, 2026 Stripe Dashboard and API guide to creating, finalizing, emailing and accepting quotes for one-time invoices and subscriptions.

- [[source-stripe-billing-subscriptions-sales-led-billing#December 29, 2026 · Sales-led B2B billing|Sales-led B2B billing]] — December 29, 2026 sales-led B2B billing guide covering Quote negotiation, conversion and private-preview access requirements.

- [[source-stripe-quotes#December 29, 2026 · How quotes work|How quotes work]] — December 29, 2026 Stripe guide to quote statuses, edit limits, numbering, acceptance outcomes and separate contract creation.
- [[source-stripe-no-code-quotes#December 29, 2026 · Send quotes|Send quotes]] — December 29, 2026 Stripe Dashboard guide to sending quote PDFs, recording acceptance and choosing an invoice, subscription or subscription schedule.
- [[source-stripe-quotes-clone#December 29, 2026 · Renegotiate a quote|Renegotiate a quote]] — December 29, 2026 Dashboard and API guide to linked quote revisions, automatic cancellation and independent duplication.

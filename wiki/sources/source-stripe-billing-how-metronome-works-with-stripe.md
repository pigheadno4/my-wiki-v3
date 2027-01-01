---
title: "How Metronome Works with Stripe"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/how-metronome-works-with-stripe"
raw_files:
  - "stripe-billing-how-metronome-works-with-stripe-2026-12-29.md"
  - "stripe-billing-how-metronome-works-with-stripe-2026-11-07.md"
tags: [stripe, metronome, usage-based-billing, invoicing, payments]
---

## December 29, 2026 · How Metronome works with Stripe

Metronome can manage all billing or handle usage alongside Stripe Subscriptions. In both patterns, Metronome finalizes its invoice before creating the corresponding Stripe invoice, which can remain a draft for manual finalization.

- With Stripe Subscriptions, keep existing recurring signup flows and issue separate recurring and usage invoices on the same Stripe Customer. Independent Metronome billing requires custom integration for some Stripe products, including Checkout (lines 54–60).
- Customers pay Metronome invoices through Stripe automatic collection or the hosted invoice page. Checkout handles subscription signups and one-time payments (line 80).
- Stripe Data Pipeline and Stripe Sigma cover Stripe invoice, charge and payment data. Metering events, contract state and credit ledgers require Metronome data export (line 79).

The November 7, 2026 guide gave customer ID mapping and invoice total validation instructions inline, along with payment failure and voiding procedures (lines 65–70, 95–104 and 135–157). The December 29, 2026 guide directs readers to separate setup and invoice payment references for those details (lines 64–70 and 95–99). It retains the two billing patterns and clarifies that invoices created directly in Stripe do not sync to Metronome, while payment status returns for Metronome-created invoices (November lines 42–49 and 99–104, December lines 54–62).

Evidence — [[raw/stripe-billing-how-metronome-works-with-stripe-2026-12-29|How Metronome works with Stripe, December 29]] · Integration patterns, lines 50–70. Stripe product compatibility, lines 72–80. Setup and invoice payment reference links, lines 95–99.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The [[stripe|Stripe]] guide captured November 7, 2026 describes using [[metronome|Metronome]] for usage metering, rating, contracts and credit rules, and Stripe for payment collection and related services. It describes two architectures (raw lines 7–11 and 40–70).

- **Metronome independently**. Send usage to Metronome. It meters and rates usage, applies contract logic, and pushes finalized Metronome invoices through Stripe Invoicing. Stripe handles collection, tax, revenue recognition and reporting. Products such as Checkout can require custom integration work in this path.
- **Metronome alongside Stripe Subscriptions**. Existing Stripe recurring seat or flat-rate flows can continue through Checkout, Adaptive Pricing or Payment Links. Metronome creates separate usage invoices on the same Stripe Customer. Metronome invoice payment uses Stripe Invoicing collection or its hosted invoice page (raw lines 42–70 and 72–80).

- [[raw/stripe-billing-usage-based-2026-11-07]] — Usage-based billing.

## Invoice and data ownership

Invoice data flows from Metronome to Stripe. Stripe payment status syncs back through webhooks. Metronome creates Invoice Items before the Stripe invoice, checks the invoice total within a rounding tolerance, and can auto-finalize or leave a draft for review. It may defer finalization for tax. Metronome controls billed line items and service periods. Stripe controls payment methods and invoice presentation. Stripe Data Pipeline and Sigma cover Stripe-side data, while metering events, contract state and credit ledgers require Metronome export (raw lines 47–49, 72–80 and 95–122).

The November Stripe architecture guide describes the integration creating Invoice Items first and attaching pending items in its `POST /v1/invoices` call (raw lines 97–104). The separate [[source-stripe-api-invoices-create|Invoice Create API contract]] defaults `pending_invoice_items_behavior` to `exclude` and documents `include` to attach pending items ([November Invoice Create raw, lines 204–211](../../raw/stripe-api-invoices-create-2026-11-07.md#L204-L211)). The architecture guide does not show Metronome’s actual create request body.

The Stripe architecture attribute table lists `metronome_invoice_id`, `client_id` and `environment` (raw line 114). The [[source-metronome-integrations-invoice-integrations-stripe|August Metronome Stripe integration guide]] identifies `metronome_id` as a default invoice correlation key ([native raw, lines 71–82](../../raw/metronome/integrations/invoice-integrations/stripe-2026-08-28.md#L71-L82)). The captures do not settle which keys can appear together or whether any are aliases.

- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-design-your-migration]] — Migration design companion for responsibility and invoice ownership choices.

## Collection, gated credits and failures

Stripe manages automatic collection, enabled retries, and sent-invoice dunning. Metronome tracks Stripe invoice outcomes. Payment-gated commits release credits after the Stripe invoice is paid. The guide includes a 13-day payment window for ACH on payment-gated commits. When payment-gated auto-recharge fails, Metronome voids the invoice and disables the contract’s auto-recharge. The merchant follows up and re-enables it manually. Metronome emits `invoice.billing_provider_error` for its invoice transmission errors, while Stripe reports errors within its systems through Stripe webhooks (raw lines 124–149). Independent invoice records require voiding in both systems to keep them aligned (raw lines 151–157).

## Related Pages

- [[stripe-usage-based-billing]] — Stripe-native meter routes and Metronome architecture.
- [[metronome-invoicing]] — Native Metronome invoice lifecycle.
- [[source-metronome-integrations-invoice-integrations-stripe]] — Metronome-side Stripe integration.
- [[source-metronome-guides-customers-billing-optimize-customer-experience-prepaid-balance-thresholds]] — Recharge setup and failure recovery.
- [[source-stripe-api-invoices-create]] — Separate Stripe Invoice Create parameter reference.

- [[source-stripe-billing-subscriptions-usage-based-compare-metronome#Stripe product compatibility]] — Separate Billing Meters and Metronome product comparison, including the Checkout scope.

- [[source-stripe-billing-token-billing]] — Bill for LLM tokens.

- [[source-stripe-billing-token-billing-ai-prices]] — Tokens and pricing.

## Raw Sources

- [[raw/stripe-billing-how-metronome-works-with-stripe-2026-12-29|December 29, 2026 · How Metronome works with Stripe]]

- [[raw/stripe-billing-how-metronome-works-with-stripe-2026-11-07|Stripe guide captured November 7, 2026]]

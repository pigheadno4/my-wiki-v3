---
title: "Stripe — Set Up Metronome for a Usage-Based Billing Migration"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/usage-based/migrate-to-metronome/set-up"
raw_files:
  - "stripe-billing-subscriptions-usage-based-migrate-to-metronome-set-up-2026-11-07.md"
tags: [stripe, metronome, usage-based-billing, migration]
---

## Catalog setup and dependencies

The November 7, 2026 [[stripe|Stripe]] migration guide covers setting up [[metronome|Metronome]] to match or extend an existing [[stripe-usage-based-billing|basic usage-based billing]] configuration after scoping and design. Create Billable Metrics, Products, Rate Cards, Customers, and Contracts in that order. Match the metric filter exactly to the application's `event_type`. Group keys, aggregation type, and event type filter are fixed after metric creation. Stripe advises avoiding high-cardinality grouping properties such as request IDs and contacting Metronome if cardinality approaches 1,000 (raw lines 9–36).

Use one Product per billable SKU or item, with its metric for a Usage product. A pricing group key selects prices by dimension value. A presentation group key groups invoice line items at the same rate. Create the Rate Card with rates for each product and dimension value as applicable (raw lines 40–69).

## Stripe connection and customer billing handoff

Connect the Stripe account in the Metronome Dashboard, configure entity mappings for multiple Stripe entities, and set the collection method preference at the appropriate account or customer level. This setup is distinct from setting Stripe as the individual Metronome Customer's billing provider (raw lines 71–79 and 133–139).

Start end-to-end validation with new customers. Set each Metronome Customer's linked Stripe Customer ID, and consider adding an ingest alias. The setup guide says to leave the customer billing provider unset until ready for live billing and after Stripe basic usage-based billing stops charging those customers. Its contract step selects a Rate Card, sets start and end dates, and references that customer's Stripe billing-provider configuration. Apply that contract instruction within the guide's customer-provider timing boundary. The guide gives no independent guarantee about when a configuration change enables billing (raw lines 129–159).

The separate [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-migrate-existing-customers#Prepare customer and contract records|existing-customer guide]] configures the Stripe provider after first setting the Metronome Customer unbillable. Its parallel-run invoices stay in Metronome for parity checks. Preserve the two sequences in their documented scopes ([Existing customers raw, lines 11–39](../../raw/stripe-billing-subscriptions-usage-based-migrate-to-metronome-migrate-existing-customers-2026-11-07.md#L11-L39)).

## Parallel event delivery and monitoring

During a parallel run, send usage events to both systems. The examples map Stripe `event_name`, `stripe_customer_id`, integer Unix time and string payload values to Metronome `event_type`, Metronome Customer UUID or ingest alias, RFC 3339 timestamps and typed properties. Metronome requires a unique `transaction_id` per event in this guide. Set any ingest alias when creating the Metronome Customer (raw lines 81–127).

Set up Metronome alerts and webhooks, distinguish Stripe and Metronome event origins during parallel operation, and track payment-status webhooks when using payment-gated commits. The guide points to Metronome dashboards and data exports for reporting, and to the existing-customer guide for Credit Grant migration (raw lines 163–186).

## Related Pages

- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-scope-your-migration]] — migration inventory and path selection.
- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-design-your-migration]] — object mappings and invoicing architecture.
- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-migrate-existing-customers]] — existing customers, parity, credit grants and cutover.
- [[source-metronome-integrations-invoice-integrations-stripe]] — native Stripe invoicing setup.
- [[metronome-integrations#Native Stripe invoicing boundary]] — cross-provider invoice configuration scope.

## Raw Sources

- [[raw/stripe-billing-subscriptions-usage-based-migrate-to-metronome-set-up-2026-11-07|Stripe — Set Up Metronome for a Usage-Based Billing Migration, captured November 7, 2026]]

---
title: "Stripe — Design a Migration to Metronome"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/usage-based/migrate-to-metronome/design-your-migration"
raw_files:
  - "stripe-billing-subscriptions-usage-based-migrate-to-metronome-design-your-migration-2026-11-07.md"
tags: [stripe, metronome, billing, usage-based, migration]
---

## Map the billing objects

The November 7, 2026 [[stripe|Stripe]] design guide starts from the existing Billing setup. In Metronome, metering and rating are separate, so pricing and event instrumentation can evolve independently. The design path runs from Usage Events through Billable Metrics, Products, Rate Cards and Contracts to Invoices. Packages can capture reusable rate-card and contract details for onboarding new customers (raw lines 9–37).

| Stripe billing concept | Metronome migration counterpart |
| --- | --- |
| Billing Meter and Meter Event | Billable Metric and Usage Event. The event’s `transaction_id` supports deduplication. |
| Product and usage Price | A Metronome Usage Product maps to a Billable Metric, and a Rate prices that Product on a Rate Card. |
| Subscription and Subscription Schedule | Contract, with rate-card references and optional commits, credits, discounts and overrides. Contract edits can schedule future changes. |
| Credit Grant | Prepaid Commit or Credit. Commits have an invoice schedule, while credits are complimentary. |
| Invoice | Metronome generates the usage invoice and sends it to Stripe for payment collection. |

These are design mappings rather than interchangeable object schemas (raw lines 39–52).

## Metrics, dimensions and rates

The guide recommends streaming metrics for most use cases and maps Stripe SUM and COUNT to Metronome SUM and COUNT, Stripe LAST to LATEST, and legacy MAX to MAX. It routes distinct counts and complex calculations such as weighted formulas to SQL metrics. Group keys, aggregation type and event-type filter are fixed after creation. Consider Stripe meter segments and event properties before finalizing the metric. Approaching 1,000 values for a group key is a point to consult Metronome, and the guide recommends avoiding unbounded IDs (raw lines 58–86).

Pricing group keys vary a rate by attribute value. Presentation keys break out usage on invoices without changing its price. Product group keys must be a subset of the metric’s keys. The guide lists Usage, Subscription, Composite and Fixed Products, plus quantity and rounding conversions. A Rate Card uses one fiat currency. Shared rate changes propagate to Contracts that reference the card, while customer-specific terms use Contract overrides. The guide also describes tiered and commit-specific pricing and Custom Pricing Unit conversion (raw lines 88–136).

## Invoicing and integration patterns

The described Metronome invoice lifecycle accumulates usage in draft, applies a default 24-hour grace period after the billing period for late usage or corrections, and finalizes the Metronome invoice before sending it to Stripe. Stripe owns collection and payment status in this design. The guide describes per-customer collection method, tax at Stripe finalization and payment-status webhooks for payment-gated commits (raw lines 138–153).

- **Metronome independently** manages all billing and metering and sends finalized invoices to Stripe for collection.
- **Metronome with Stripe Subscriptions** keeps recurring flat-rate or seat-based charges on Stripe Subscriptions. Existing non-usage Checkout, customer portal and Payment Links stay in that Stripe flow. Metronome meters and invoices usage separately, using the same Stripe Customer.

The choice is a design step before setup and migration. The capture supplies no executed cutover, tax result or collection outcome (raw lines 155–177).

- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-set-up]] — Set up Metronome.

## Related Pages

- [[stripe-usage-based-billing#Definition]] — basic Billing Meters versus Metronome.
- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-scope-your-migration]] — scope the migration first.
- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-migrate-existing-customers]] — customer cutover.
- [[source-stripe-billing-how-metronome-works-with-stripe#Overview]] — standalone and side-by-side architecture.
- [[metronome-billable-metrics]] — metric configuration.
- [[metronome-products-and-rate-cards]] — Metronome catalog and rates.
- [[source-metronome-integrations-invoice-integrations-stripe]] — Stripe invoice configuration.

- [[raw/stripe-billing-subscriptions-usage-based-migrate-to-metronome-2026-11-07]] — Full migration workflow and stage order.

- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-test-and-deploy]] — Test and deploy.

## Raw Sources

- [[raw/stripe-billing-subscriptions-usage-based-migrate-to-metronome-design-your-migration-2026-11-07|Stripe guide captured November 7, 2026]]

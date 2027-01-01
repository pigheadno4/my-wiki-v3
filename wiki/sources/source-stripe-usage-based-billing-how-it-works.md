---
title: "Stripe: How Usage-Based Billing Works"
type: source
date_ingested: 2026-11-08
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/usage-based/how-it-works"
raw_files:
  - "stripe-billing-subscriptions-usage-based-how-it-works-2026-12-29.md"
  - "stripe-billing-subscriptions-usage-based-2026-11-07.md"
  - "stripe-billing-subscriptions-usage-based-how-it-works-2026-11-07.md"
  - "stripe-usage-based-billing-how-it-works-2025.md"
tags: [stripe, billing, usage-based, meters, subscriptions, pricing]
---

## December 29, 2026 · How usage-based billing works

Stripe recommends Metronome for new usage-based integrations, including adding usage pricing to existing flat-rate subscriptions, unless you’re maintaining an existing Billing Meters integration. This guide explains the basic `Billing Meters API` lifecycle and its six core concepts.

- For basic billing, send customer usage as meter events, configure prices, subscribe customers to those prices and monitor usage thresholds. Stripe aggregates usage at the end of the billing period for invoicing.
- Basic billing credits reconcile at invoice time, so customers can exceed their balance during a cycle. Meter Event Summaries provide asynchronous usage totals for a chosen period. Metronome provides real-time metering and credit burndown.
- Metronome handles rating and contract management and passes finalized charges to Stripe for invoicing and payment collection.

On 2026-11-07 and 2026-12-29, Stripe recommended Metronome for new integrations with the same maintenance exception and described the same billing responsibilities (both captures, lines 11–20). December rephrased the comparison and meter definition and consolidated table entries without changing event fields or asynchronous summary processing (November lines 57–70, December lines 57–62). No implementation change is indicated.

Evidence — [[raw/stripe-billing-subscriptions-usage-based-how-it-works-2026-12-29|How usage-based billing works, December 29]] · Metronome versus basic usage-based billing, lines 11–24 and 28–33. Lifecycle, lines 35–49. Usage-based billing concepts, lines 51–62.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

This guide explains **basic usage-based billing with Stripe Billing Meters**: its four-part lifecycle and six core objects. The 2026-11-07 capture adds Stripe's recommendation to use Metronome for a new usage-based integration unless maintaining an existing Billing Meters integration, including when adding usage pricing to a flat-rate subscription. It is a captured product-selection recommendation, not a Meter API deprecation, mandatory migration, or account-eligibility determination. The 2026-05-05 capture described the basic Meter path without that Metronome recommendation.

> [!warning] Contradiction
> The earlier source summary called the Meter API the “new v2 approach,” and the linked concept called it the “current approach.” The November guide instead presents Billing Meters as the **basic** path and recommends Metronome for new integrations. These dated descriptions do not establish that Billing Meters stopped working or that any account is eligible for Metronome.

## Metronome versus basic Billing Meters

In Stripe's November comparison, the basic path sends meter events to Stripe and aggregates usage with Billing Meters for invoicing. Metronome is described as handling event ingestion, real-time metering and rating, and contract management, then passing finalized charges to Stripe for invoicing and payment collection. This describes the component boundary; no merchant invoice or payment outcome was observed.

The same capture attributes live usage and credit-balance visibility, real-time credit burndown, enterprise commits/minimum spend/ramps, and dimensional or composite pricing to Metronome. It says basic billing credits reconcile at invoice time and could be exceeded during a cycle. The page also documents **Meter Event Summaries** for a custom time period, updated asynchronously. Thus its absence-of-live-totals statement concerns real-time visibility, not a prohibition on querying a processed mid-cycle summary. The linked feature comparison is outside this pinned evidence, so these are the page's comparative claims rather than a complete feature matrix or account-specific verification. See [[source-stripe-billing-subscriptions-usage-based-compare-metronome#Stripe product compatibility]] for the separately reviewed comparison matrix and its product-specific scopes.

- [[raw/stripe-billing-subscriptions-usage-based-advanced-compare-2026-11-07]] — November navigator for comparing advanced Billing with basic Billing Meters.

## November 2026 usage-based billing routes

The [November 7, 2026 Basic usage-based billing overview](https://docs.stripe.com/billing/subscriptions/usage-based) calls Metronome Stripe’s primary usage-based billing platform and recommends it for new integrations, including adding usage pricing to an existing flat-rate subscription. It also points to Metronome for prepaid credits or burndown, enterprise contracts with commits or ramps, dimensional or composite pricing, real-time usage visibility and high-volume ingestion (overview raw lines 15–27).

Stripe calls Billing Meters the fully supported basic path for existing users and says they need not migrate. The overview says basic usage-based billing offers **fuller compatibility with Connect, Checkout, Adaptive Pricing and Workflows**. That is a relative compatibility statement. This top-level guide gives no individual compatibility matrix, eligibility condition, migration result or evidence of a mandatory move (overview raw lines 17–33).

Use the overview’s comparison and migration links to explore that choice. It separately routes to usage recording, Billing credits and threshold monitoring for basic Billing Meters, and to legacy usage records for older integrations. Those linked pages provide navigation (overview raw lines 31–43).

- [[source-stripe-billing-subscriptions-usage-based-compare-metronome]] — Separate November product comparison and compatibility matrix.

- [[source-stripe-billing-how-metronome-works-with-stripe]] — Separate Stripe–Metronome architecture with invoice ownership and data boundaries.

- [[raw/stripe-billing-subscriptions-usage-based-migrate-to-metronome-2026-11-07]] — Navigation across the stages of Stripe-to-Metronome migration.

- [[source-stripe-billing-subscriptions-usage-based-legacy]] — Legacy Usage Records guide alongside basic Billing Meters and Metronome.

## Key details

### Four-component basic lifecycle

1. **Ingestion** — send customer usage to Stripe as meter events.
2. **Product catalog** — create usage-based and recurring prices.
3. **Billing** — subscribe the customer to prices; the documented workflow invoices consumed usage.
4. **Monitoring** — threshold alerts and usage analytics.

The November text diagram connects customer action, meter event and aggregation, price rating, subscription, invoice, and Meter Event Summaries. It illustrates the architecture; it is not evidence of an executed ingest or invoice.

### Six core concepts

| Term | Definition |
| --- | --- |
| **Customer-configured Account or Customer** | Alternative billing identities: a customer-configured Accounts v2 `Account` or a Customers v1 `Customer`. This table does not make their API parameters interchangeable in every operation. |
| **Subscription** | Recurring relationship with customer and one or more prices; governs billing cycles and invoice generation. |
| **Price** | Product-linked configuration of amount and billing frequency, including usage-based charges. |
| **Meter** | Tracks reported usage and specifies an aggregation formula over a billing period. |
| **Meter event** | Reported usage with event name, customer identifier and numeric value; optional timestamp, unique idempotency identifier and segmentation dimensions. |
| **Meter Event Summary** | Aggregated usage for a chosen customer and custom time period; updates asynchronously as events process. |

## Related pages

- [[stripe-usage-based-billing]] — concept page
- [[stripe]] — company page

## Raw Sources

- [[raw/stripe-billing-subscriptions-usage-based-how-it-works-2026-12-29|December 29, 2026 · How usage-based billing works]]

- [[raw/stripe-billing-subscriptions-usage-based-2026-11-07|November 2026 Basic usage-based billing overview (43 lines)]]
- [[stripe-billing-subscriptions-usage-based-how-it-works-2026-11-07]] — Stripe guide captured 2026-11-07 (74 lines)
- [[stripe-usage-based-billing-how-it-works-2025]] — Stripe guide captured 2026-05-05 (42 lines)

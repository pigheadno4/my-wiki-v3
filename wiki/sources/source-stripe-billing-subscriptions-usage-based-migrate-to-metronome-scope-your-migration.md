---
title: "Stripe — Scope a Migration to Metronome"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/usage-based/migrate-to-metronome/scope-your-migration"
raw_files:
  - "stripe-billing-subscriptions-usage-based-migrate-to-metronome-scope-your-migration-2026-12-29.md"
  - "stripe-billing-subscriptions-usage-based-migrate-to-metronome-scope-your-migration-2026-11-07.md"
tags: [stripe, metronome, billing, usage-based, migration]
---

## December 29, 2026 · Scope your migration

Stripe asks existing basic usage-based billing users to inventory their integration before choosing which workstreams to migrate to Metronome. The guide leaves that choice to the integration owner.

- Review event ingestion, metering, pricing, customer flows, reporting, alerts and entitlement controls alongside their dependencies.
- Map Stripe Credit Grants by applicability, priority and expiration. Contract-level Metronome commits and credits apply only to that contract. Customer-level ones can cover all or selected contracts. Commits have an invoice schedule for upfront payment or payment at expiration. Promotional or complimentary credits have none.

> [!warning] Contradiction
> The December 29 scoping guide still describes Meter Usage Analytics as private preview and limits grouping analytics to two segment dimensions per basic meter for preview users (lines 26 and 79). The earlier wiki chapter reports that the November 7 dedicated analytics guide called the API public preview with access by request. The scoping capture does not resolve account access.

November 7, 2026 and December 29, 2026 give the same migration criteria and credit consumption rules (both captures, lines 7–89). December 29 spells out contract and customer scope in separate sentences and expands Sigma to Stripe Sigma (both captures, lines 21, 65 and 80).

Evidence — [[raw/stripe-billing-subscriptions-usage-based-migrate-to-metronome-scope-your-migration-2026-12-29|Scope your migration, December 29]] · Current tech stack and Metering, lines 11–37. Pricing models through Credit grants, lines 39–73. Dashboards and analytics through Alerting and entitlements, lines 75–89.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Inventory the current integration

The November 7, 2026 [[stripe|Stripe]] guide scopes an existing basic usage-based billing integration before choosing a Metronome migration path. The questions cover the system’s dependencies and workstreams. Example rates, IDs, thresholds and event volumes illustrate answers rather than setting requirements (raw lines 7–22).

| Workstream | Inventory |
| --- | --- |
| Ingestion and dependencies | v1 `/v1/billing/meter_events` or v2 high-throughput Meter Event Stream. Identify Stripe product dependencies and CRM, CPQ, ERP, general ledger, warehouse and tax integrations. |
| Metering | Meter count, aggregation formulas, segmentation and tenant attribution, average and peak event volume, needed dimensional pricing, and the event properties already collected. |
| Pricing and customer flows | Per-unit, volume/tiered, graduated and package pricing. Include prepaid, postpaid and hybrid models, currencies, periods, schedules, custom units, self-service signup and changes, and enterprise negotiation or multi-entity requirements. |
| Reporting and access | Customer dashboards, Data Pipeline or Sigma, alerting and invoice webhooks, spend caps, credit-balance entitlement gates and threshold billing. |

See raw lines 11–61 and 75–89.

## Meter dimensions and analytics access

For grouping analytics, the scoping guide describes up to two segment dimensions per basic Stripe Meter for users in private preview. It describes compound Metronome group keys and flexible cardinality, without setting a numeric Metronome maximum. Grouping usage analytics and using dimensions to set prices are separate capabilities (scope raw lines 24–37).

> [!warning] Contradiction
> The scoping capture calls Meter Usage Analytics a private-preview feature (scope raw lines 26 and 79). The same-date [[source-stripe-billing-subscriptions-usage-based-analytics#Public-preview Meter Usage Analytics API|dedicated analytics capture]] calls the API public preview with access by request ([[raw/stripe-billing-subscriptions-usage-based-analytics-2026-11-07|analytics raw]] lines 9–22). Keep the scoping guide’s two-dimension wording in its own context. The two labels leave account access unresolved.

## Credit grant mapping

Inventory each grant’s category, priority, expiration, applicability and how it is issued. The guide maps Stripe Credit Grants conceptually to Metronome commits or credits. Commit or credit scope can be per contract or per customer, including the applicable contracts. Commits have an invoice schedule, while complimentary or promotional credits do not. The mapping does not transfer balances or IDs. See the separate customer cutover guide for operational migration (raw lines 63–73 and 91–93).

## Related Pages

- [[stripe-usage-based-billing#Definition]] — basic and Metronome scope.
- [[source-stripe-billing-subscriptions-usage-based-compare-metronome]] — platform capabilities.
- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-design-your-migration]] — next step for catalog, metrics and integration design.
- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-migrate-existing-customers]] — cutover, parity and remaining balances.
- [[source-metronome-guides-implement-metronome-planning-your-billing-architecture#Architecture planning framework]] — broader Metronome planning guidance.

- [[raw/stripe-billing-subscriptions-usage-based-migrate-to-metronome-2026-11-07]] — Full migration workflow and stage order.

## Raw Sources

- [[raw/stripe-billing-subscriptions-usage-based-migrate-to-metronome-scope-your-migration-2026-12-29|December 29, 2026 · Scope your migration]]

- [[raw/stripe-billing-subscriptions-usage-based-migrate-to-metronome-scope-your-migration-2026-11-07|Stripe guide captured November 7, 2026]]

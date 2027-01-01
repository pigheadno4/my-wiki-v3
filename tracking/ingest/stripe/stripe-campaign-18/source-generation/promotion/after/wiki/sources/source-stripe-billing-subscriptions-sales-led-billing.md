---
title: "Stripe — Sales-led B2B Billing"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/sales-led-billing"
raw_files:
  - "stripe-billing-subscriptions-sales-led-billing-2026-11-07.md"
tags: [stripe, billing, quotes, subscriptions, b2b]
---

## Quote, negotiate and deploy a deal

The November 7, 2026 [[stripe|Stripe]] guide connects sales negotiation with Billing and Invoicing. It covers immediate deals, renewals, mid-cycle upsells and amendments. Draft a Quote in the Dashboard or API. Keep it in draft during negotiation, then finalize it for customer approval. The team converts an approved Quote to the applicable invoice, subscription or multiphase installment plan. Quote approval and conversion leave payment and fulfillment as separate steps (raw lines 7–9 and 25–42).

Use Products and Prices for recurring and one-off charges, with ad hoc Prices for negotiated overrides. A Subscription Schedule can model future start dates, phase-specific billing and multiyear ramps. In the **contract invoice** route, Quote conversion produces an invoice. The team can also create invoices manually and send a hosted invoice link. Automated reminders cover past-due or failed payments (raw lines 44–60).

## Feature availability in the sales-led guide

The guide describes features without a Beta label as publicly available. It offers a registration form requesting private-preview access. The invitation establishes no account access. The guide marks these individual features **Private preview** in its November capture (raw lines 9–22 and 96–120):

- Advanced multiphase Quotes.
- Prebilling and advanced discounts.
- Upfront proration for scheduled changes.
- Price migration, amendments and paid trials.

The guide discusses phase-level and line-item discounts and negotiated time-based or paid trials. Its private-preview amendment workflow can use a direct change or a new approved Quote. Amendments can configure proration, including per-phase treatment, and can add prebilling, trials or discounts. The price-migration preview describes moving all or part of a deal portfolio to new pricing (raw lines 68–82 and 90–94).

## Prebilling example

The **sales-led private-preview** example invoices the current period and additional cycles up front. The subscription keeps cycling while recurring Price invoices are suppressed for the covered service periods. Pending invoice items can still generate a one-off invoice at renewal. This is the sales-led workflow description. See the [[source-stripe-subscriptions-prebilling#Invoice timing and payment outcome|dedicated Prebilling guide]] for its separate API invoice-timing and integration scope (raw lines 62–66).

## Customer management and scope

A configured customer portal lets customers manage payment methods and subscriptions, download invoices and pay them. The guide points to the API and webhooks for applying deal changes in an app or syncing other tools. It presents a workflow rather than a complete request, error, migration or payment contract (raw lines 84–94).

“Contract” here is the negotiated deal deployed through Quotes, Subscriptions, Subscription Schedules and Invoicing. The separate [[stripe-billing-contracts|Billing Contracts resource]] has its own object and collection scope.

## Related Pages

- [[stripe-billing-quotes#Quote lifecycle]] — draft, finalize and accept a Quote.
- [[stripe-subscriptions-schedules#Phase configuration]] — model phased deals.
- [[stripe-subscriptions-prebilling]] — prebilling rules and constraints.
- [[stripe-subscriptions#Customer Portal]] — customer self-service.
- [[stripe-billing-contracts]] — separate Billing Contracts navigation.

- [[source-stripe-billing-contracts]] — Separate Billing Contracts API resource guide and lifecycle.

## Raw Sources

- [[raw/stripe-billing-subscriptions-sales-led-billing-2026-11-07|Stripe guide captured November 7, 2026]]

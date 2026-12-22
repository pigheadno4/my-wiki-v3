---
title: "Stripe — Checkout studio"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/checkout-studio"
raw_files:
  - "stripe-payments-checkout-studio-how-it-works-2026-11-07.md"
  - "stripe-payments-checkout-studio-analytics-2026-11-07.md"
  - "stripe-payments-checkout-studio-2026-11-07.md"
tags: [stripe, checkout]
date_updated: 2026-12-21
---

## November 2026 · payments/checkout-studio/how-it-works

The November 7, 2026 guide explains how Checkout studio combines Dashboard configuration with the Checkout Sessions API, attributes performance across integrations, and manages payment method rules and experiments. It distinguishes the Full page and Embedded form launch checklist from the separate Payment Links workflow.

- **Integration attribution** (L15, L61–67). Set the optional `integration_identifier` string on a Checkout Session to compare integrations created in Checkout studio, such as consumer and wholesale flows. The Performance tab breaks down conversion funnels by integration and country.
- **API coexistence** (L31–45). Studio settings map to Checkout Session parameters, and payment method configurations apply to existing integrations. Teams can divide configuration between Studio and the API or migrate existing settings to Studio while retaining programmatic access and existing deployment processes.
- **Implementation and launch** (L25–29, L47–59). Full page uses a server-created Session and redirects the customer to its URL. Embedded form uses a client secret to render on the merchant’s site. After configuring either option in Checkouts, select **Implement** and complete the launch checklist. Payment Links has a separate Dashboard tab and supports shareable links or an embeddable buy button without API integration.

> [!warning] Contradiction
> The earlier overview describes launching directly from the Dashboard without writing code. The detailed guide describes no-code configuration but still includes Checkout Session creation and webhook setup in the Full page and Embedded form launch checklist. It explicitly identifies Payment Links as requiring no API integration (L29, L49–59).

- **Payment rules** (L69–83). In **Logic**, select a payment method configuration and a payment method. Custom rules determine when customers see that method.
- **Experiments** (L37, L85–97). Select a payment configuration, enable payment methods for the treatment group, name the experiment, and allocate treatment traffic. Only Sessions meeting the experiment criteria participate. Other Sessions receive the standard configuration. The existing configuration serves as the control, and its payment methods cannot be edited during the experiment.
- **Data and privacy** (L99–106). Studio uses transaction data the integration already generates. Teams control Studio access, and transaction details require appropriate Dashboard permissions. The guide says the AI assistant does not train on the merchant’s specific transaction data and aggregated analytics follow the privacy controls used for other Stripe reports.

## November 2026 · payments/checkout-studio/analytics

The November 7, 2026 Performance guide explains how Checkout studio measures revenue and conversion across hosted Checkout, Payment Links, Checkout Session-backed custom Checkout and Payment Intents-backed Elements. It covers integration-specific exclusions, recurring revenue attribution, funnel exceptions and eligibility for peer benchmarks.

- **Integration coverage** (L13–21, L50–60). The guide distinguishes custom Checkout backed by Checkout Sessions from Elements backed by Payment Intents. The latter contributes to payment volume and average order value (AOV) but is excluded from session count and conversion rate.
- **Metric calculations** (L37–48). Payment volume sums successful payment amounts in the selected period in the business’s default currency. AOV divides that volume by the number of successful payments. Both include one-time and recurring revenue. Session count measures initialized browser sessions. Conversion rate divides completed sessions by loaded sessions. Daily charts use UTC boundaries.
- **Revenue attribution** (L56–60, L125). Stripe credits payments to the integration where the customer originally converted. The guide classifies `payment` and `setup` Sessions as one-time and `subscription` Sessions as recurring, including the initial charge and automatic renewals. Renewals generate no new sessions.
- **Subscription acquisition** (L44–48, L125). The metrics table labels session count and conversion rate as one-time only. The guide also recommends both metrics for tracking new customer acquisition in subscription businesses. It leaves unclear how initial subscription sessions enter those measures.
- **Funnel and payment status** (L25–33, L48, L64–72). A browser load starts the funnel. A successful confirm API call records an attempt. Session completion marks conversion, while payment success requires a PaymentIntent in `succeeded`. Manual capture flows count completion at authorization, before capture. Free trials and setup-only sessions can represent payment method saving. Declines or failed authentication can leave attempts without completions, and asynchronous methods can place the two events on different days.
- **Skipped attempts** (L76–78). Free trials and 0 USD flows that skip payment submission move directly from loaded to completed. Completions can therefore exceed attempts.
- **Filters and comparisons** (L80–90). Country uses the customer’s browser IP address at Session time. Country, integration and time filters apply across charts and metrics. Period comparisons overlay the equivalent preceding interval.
- **Conversion benchmarks** (L94–119). Businesses need at least 150 checkout sessions per quarter and a peer group of at least 40 businesses. Stripe recalculates groups quarterly using business characteristics, payment volume and Checkout configuration. Benchmarks stay hidden when either threshold is unmet. The guide establishes no individual account’s eligibility.

## Overview

The November 7, 2026 guide describes Checkout studio as a no-code Dashboard tool for configuring, launching, and monitoring full-page, embedded form, and Payment Links integrations. Existing Checkout users can inspect and replay transactions and test configuration changes against live traffic.

## Key takeaways and detail locators

- **Visual configuration and launch** (Features, L27). Configure payment methods, branding, layout, and session behavior in the visual editor. Launch directly from the Dashboard without writing code. Each launched integration appears under **Active** for review of session-level transaction details.
- **Existing Checkout integrations** (Checkout studio, L11–16). Users can change payment methods, branding, and checkout behavior without updating code or making individual API calls. They can replay and inspect individual transactions to debug issues. The Stripe AI assistant offers personalized recommendations, but Stripe does not guarantee any impact on business performance.
- **Performance monitoring** (Features, L28 and L30). Compare conversion funnels by integration and country, payment volume, average order value, and session count across time periods and integrations. Review payment method adoption, regional popularity, and each method’s contribution to payment volume.
- **Payment rules and experiments** (Features, L29). Conditional rules automatically serve different payment method configurations to different customers. A/B experiments measure configuration changes against live traffic before broader rollout. The existing configuration always serves as the control.

> [!warning] Contradiction
> The comparison in [[stripe-checkout]] describes the API path. The November 7 Checkout studio guide also describes a no-code Dashboard workflow.

## Related

- [[stripe]]
- [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-payments-checkout-studio-how-it-works-2026-11-07|payments/checkout-studio/how-it-works · 2026-11-07]]

- [[raw/stripe-payments-checkout-studio-analytics-2026-11-07|payments/checkout-studio/analytics · 2026-11-07]]

- [[raw/stripe-payments-checkout-studio-2026-11-07|payments/checkout-studio · 2026-11-07]]

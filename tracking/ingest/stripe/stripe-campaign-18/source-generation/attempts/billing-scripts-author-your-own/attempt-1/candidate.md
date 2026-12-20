---
title: "Stripe Author Your Own Billing Scripts"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/scripts/author-your-own"
raw_files:
  - "stripe-billing-scripts-author-your-own-2026-11-07.md"
tags: [stripe, billing, scripts, typescript, extensions]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] authoring guide recommends starting with a Stripe-authored script when possible. A user-authored [[stripe-billing-scripts|Billing Script]] is a TypeScript function targeting a specific typed extension point. Package one or more extensions in a Stripe App. Each function conforms to its extension point’s input and output types. The guide lists Customer Balance, recurring billing item handling, and Prorations as available Billing extension points, and mentions Discount Calculation separately as a classic-mode exception (raw lines 7–39 and 45–55).

## Build, activate and switch versions

Create the app and extension with the Stripe CLI, write the TypeScript logic, and define a configuration schema for values that vary per instance. Upload the app with the CLI, then test in a sandbox. Stripe reviews the script before it can run in production. After approval, activate it through the Dashboard. Each upload creates a version. Switching versions immediately affects future operations at that extension point. Previously processed invoices and events stay with their existing results (raw lines 61–78).

## Scope and fallback

Only one script can run for a billing behavior or extension point at a time. Billing Scripts run for flexible-mode subscriptions, available from `2025-06-30.basil`, and for pricing-plan and license-fee subscriptions. The Discount Calculation extension also supports classic mode. For Checkout, scripts requiring flexible mode run with subscription mode and flexible billing mode. The guide excludes standalone invoices, invoices requiring India recurring-payment e-mandates, and sharing scripts to connected accounts via Connect (raw lines 41–55).

Test your configuration and verify the script’s behavior. If a script returns an invalid result, throws or times out, Stripe falls back to standard functionality for the affected operation (raw lines 19–23 and 57–59).

## Related Pages

- [[stripe-billing-scripts]] — Billing script application and authoring.
- [[source-stripe-billing-scripts-configure]] — Dashboard configuration and activation.
- [[source-stripe-billing-scripts-customer-balance]] — Customer Balance extension.
- [[source-stripe-billing-scripts-item-handling]] — Recurring billing item handling.
- [[source-stripe-billing-scripts-prorations]] — Proration extension.
- [[source-stripe-billing-scripts-discount-calculation]] — Separate Discount Calculation extension.
- [[stripe-cli]] — Stripe CLI tooling.
- [[stripe-subscriptions-prorations]] — Standard subscription prorations.

## Raw Sources

- [[raw/stripe-billing-scripts-author-your-own-2026-11-07|Stripe guide captured November 7, 2026]]

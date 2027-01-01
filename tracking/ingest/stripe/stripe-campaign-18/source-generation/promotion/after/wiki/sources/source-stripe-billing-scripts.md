---
title: "Stripe Billing Scripts Overview"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/scripts"
raw_files:
  - "stripe-billing-scripts-2026-11-07.md"
tags: [stripe, billing, scripts, extensions]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide introduces [[stripe-billing-scripts|Billing Scripts]]. Script extensions run on Stripe infrastructure at specific points in the Billing workflow. They can customize how Stripe calculates prorations, applies customer balances and routes items across invoices. Stripe packages both kinds of script as apps (raw lines 7–18).

## Choose an authoring route

Use a Stripe-authored script when a prebuilt option fits. Activate and configure it in the Dashboard without writing code. Use a user-authored script to implement business-specific logic in TypeScript and package it as an app. The overview points to the separate Dashboard configuration guide (raw lines 13–26).

## Related Pages

- [[stripe-billing-scripts]] — Script use, authoring and configuration.
- [[source-stripe-billing-scripts-stripe-authored]] — Stripe-authored script catalog.
- [[source-stripe-billing-scripts-author-your-own]] — User-authored script development.
- [[source-stripe-billing-scripts-configure]] — Dashboard setup and activation.
- [[stripe-apps]] — Stripe Apps context.
- [[stripe-subscriptions-prorations]] — Subscription proration rules.
- [[stripe-customer-balance]] — Invoice credit balance.

- [[source-stripe-billing-scripts-customer-balance]] — Billing scripts customer balance.

- [[source-stripe-billing-scripts-discount-calculation]] — Billing scripts discount calculation.

- [[source-stripe-billing-scripts-item-handling]] — Billing scripts item handling.

- [[source-stripe-billing-scripts-prorations]] — Billing scripts prorations.

- [[source-stripe-billing-scripts-stripe-authored-customer-balance]] — Billing scripts stripe authored customer balance.

- [[source-stripe-billing-scripts-stripe-authored-discount-calculation]] — Billing scripts stripe authored discount calculation.

- [[source-stripe-billing-scripts-stripe-authored-invoice-item-creation-and-routing]] — Billing scripts stripe authored invoice item creation and routing.

- [[source-stripe-billing-scripts-stripe-authored-proration]] — Billing scripts stripe authored proration.

## Raw Sources

- [[raw/stripe-billing-scripts-2026-11-07|Stripe guide captured November 7, 2026]]

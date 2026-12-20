---
title: "Stripe-Authored Billing Scripts"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/scripts/stripe-authored"
raw_files:
  - "stripe-billing-scripts-stripe-authored-2026-11-07.md"
tags: [stripe, billing, scripts, prorations, discounts]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide covers prebuilt [[stripe-billing-scripts|Billing Scripts]]. Select, configure and activate them in the Dashboard without writing code. The configuration is account-level and affects the next recurring billing operation that uses the configured behavior (raw lines 7–19).

## Script catalog

- **Customer balance**. Set a minimum total before collecting or a maximum credit per invoice.
- **Invoice item creation and routing**. Split metered charges from licensed charges across invoices.
- **Proration**. Round to a configured time interval or credit and debit the full price for selected products.
- **Discount calculation**. Use a capped percent discount, BOGO or quantity promo, and metadata-targeted fixed or percentage discounts on selected prices (raw lines 21–35).

## Scope, updates and failure

One script applies per behavior or extension point. The guide lists flexible-mode subscriptions, available from `2025-06-30.basil`, as well as pricing plan and license fee subscriptions. Discount Calculation also supports classic mode. For Checkout, scripts that require flexible mode need a subscription-mode session with flexible billing mode. The guide excludes standalone invoices and India recurring-payment invoices that require e-mandates, and says scripts cannot be shared to connected accounts through Connect (raw lines 39–53).

Activation initially selects the latest version. Upgrades and reversions apply immediately to future operations for that extension point. Previously processed invoices and events keep their outcomes. The guide recommends sandbox testing before changing a live version and limiting mid-cycle changes. It reserves the right in preview to revert to standard behavior, pause subscription processing, or both if a customization fails or causes harm. The separate fallback section also reserves default behavior or a pause when an authored script fails to run (raw lines 17–19 and 55–63).

## Related Pages

- [[stripe-billing-scripts]] — Script scope and authoring.
- [[source-stripe-billing-scripts-configure]] — Dashboard configuration.
- [[source-stripe-billing-scripts-stripe-authored-customer-balance]] — Customer balance rules.
- [[source-stripe-billing-scripts-stripe-authored-invoice-item-creation-and-routing]] — Metered and licensed invoice routing.
- [[source-stripe-billing-scripts-stripe-authored-proration]] — Proration recipes.
- [[source-stripe-billing-scripts-stripe-authored-discount-calculation]] — Discount recipes.
- [[source-stripe-subscriptions-billing-mode-compare]] — Billing mode comparison.
- [[stripe-subscriptions-coupons]] — Ordinary coupons and promotion codes.
- [[stripe-subscriptions-prorations]] — Ordinary proration behavior.

## Raw Sources

- [[raw/stripe-billing-scripts-stripe-authored-2026-11-07|Stripe guide captured November 7, 2026]]

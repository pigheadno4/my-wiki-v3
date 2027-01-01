---
title: "Stripe-Authored Billing Scripts"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/scripts/stripe-authored"
raw_files:
  - "stripe-billing-scripts-stripe-authored-2026-12-29.md"
  - "stripe-billing-scripts-stripe-authored-2026-11-07.md"
tags: [stripe, billing, scripts, prorations, discounts]
---

## December 29, 2026 · Stripe-authored scripts

Select, configure and activate a prebuilt Stripe script in the Dashboard to customize customer balance, invoice item creation and routing, prorations or discounts without writing code. The account-wide configuration takes effect on the next recurring billing operation that uses the selected behavior.

- Run one script per extension point. Stripe lists flexible billing mode from API version `2025-06-30.basil`, pricing plan and license fee subscriptions. Discount calculation also supports classic mode. When using Checkout Sessions, scripts requiring flexible mode run only with `mode=subscription` and `subscription_data.billing_mode=flexible`. Standalone invoices and INR invoices requiring India off-session e-mandates are excluded. Scripts cannot be shared with connected accounts through Connect.
- You are responsible for configuration. In preview, Stripe may restore standard behavior, pause subscription processing or both if customization fails or causes harm. First activation of a Stripe-authored script on an extension point selects the latest available version. Upgrades and reversions immediately affect future operations only. Stripe recommends sandbox testing and minimizing mid-cycle switches to avoid inconsistent billing across cycles.

On November 7, 2026, the catalog listed only separate metered and licensed invoices under invoice item creation and routing, and described the India e-mandate exclusion as covering recurring payments (lines 27–28, 50). On December 29, 2026, it also listed skipping partial-period prorations for metadata-selected products and skipping creation of metered items with exactly zero quantity, and described the exclusion as covering off-session payments (lines 27–30, 52). Both captures retain the same account scope, one-script limit and version-switching rules (November lines 13, 47, 61–63 and December lines 13, 49, 63–65).

Evidence — [[raw/stripe-billing-scripts-stripe-authored-2026-12-29|Stripe-authored scripts, December 29]] · December 29, 2026, lines 9–19, Use cases lines 25–35, Limitations lines 49–55, Fallback behavior and Versioning lines 59–65.

Related December 29 guidance — [[source-stripe-billing-scripts-item-handling#December 29, 2026 · Control which items appear on subscription invoices|Control which items appear on subscription invoices]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-billing-scripts-stripe-authored-2026-12-29|December 29, 2026 · Stripe-authored scripts]]

- [[raw/stripe-billing-scripts-stripe-authored-2026-11-07|Stripe guide captured November 7, 2026]]

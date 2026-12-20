---
title: "Stripe Billing Scripts"
type: concept
category: technology
tags: [stripe, billing, scripts, invoices]
---

## Script application and scope

Billing Scripts are Stripe-hosted app extensions that customize designated steps of the Billing workflow, such as proration, customer balance application and invoice item routing. Stripe packages both prebuilt Dashboard-configured scripts and merchant-authored TypeScript scripts as apps. See [[source-stripe-billing-scripts]].

- [[source-stripe-billing-scripts-author-your-own]] — Billing scripts author your own.

- [[source-stripe-billing-scripts-configure]] — Billing scripts configure.

- [[source-stripe-billing-scripts-customer-balance]] — Billing scripts customer balance.

- [[source-stripe-billing-scripts-discount-calculation]] — Billing scripts discount calculation.

- [[source-stripe-billing-scripts-item-handling]] — Billing scripts item handling.

- [[source-stripe-billing-scripts-prorations]] — Billing scripts prorations.

- [[source-stripe-billing-scripts-stripe-authored]] — Billing scripts stripe authored.

- [[source-stripe-billing-scripts-stripe-authored-customer-balance]] — Billing scripts stripe authored customer balance.

- [[source-stripe-billing-scripts-stripe-authored-discount-calculation]] — Billing scripts stripe authored discount calculation.

- [[source-stripe-billing-scripts-stripe-authored-invoice-item-creation-and-routing]] — Billing scripts stripe authored invoice item creation and routing.

- [[source-stripe-billing-scripts-stripe-authored-proration]] — Billing scripts stripe authored proration.

- [[source-stripe-extensions-how-extensions-work#November 2026 Stripe extension lifecycle and implementation]] — November 2026 extension points, App packaging, managed versus remote execution and lifecycle.

## Authoring and configuration

A user-authored Billing Script targets a typed extension point. CLI upload makes it available for sandbox testing. Stripe review precedes production execution and Dashboard activation follows approval. Version changes immediately affect future operations. On script failure Stripe uses standard functionality for the affected operation. See [[source-stripe-billing-scripts-author-your-own]].

- [[source-stripe-billing-scripts-configure]] — November 2026 Dashboard activation, reversion, roles and execution monitoring.

- [[source-stripe-extensions-scripts-build-prorations-extension#November 2026 building a Billing proration extension]] — November 2026 private-preview proration script scaffold, schema generation, validation and activation.
- [[source-stripe-billing-scripts-configure#November 2026 Stripe script monitoring and debugging]] — November 2026 Billing script failure conditions, Workbench inspection and notification limits.

## Customer balance and discounts

- [[source-stripe-billing-scripts-customer-balance]] — November 2026 typed customer balance extension for subscription invoices, signed amounts and tiered-item update limits.

The November 2026 early-access Discount Calculation guide supports extension-backed custom coupons at the Quote level and recalculates their discount after acceptance. Legacy script-backed coupons remain unsupported on Quotes. A failing Discount Calculation script falls back to zero. See [[source-stripe-billing-scripts-discount-calculation]].

- [[source-stripe-billing-subscriptions-script-coupons#Calculator inputs and validation]] — Coupon calculator inputs and the required nonnegative result in invoice currency.

## Invoice items and prorations

- [[source-stripe-billing-scripts-item-handling]] — November 2026 methods for item creation, filtering and invoice grouping, with Checkout exclusions and latest-invoice conditions.
- [[source-stripe-billing-scripts-prorations]] — November 2026 early-access guide to custom proration factors, validation and example qualifications.

## Stripe-authored scripts

Under the November [[source-stripe-billing-scripts-stripe-authored|Stripe-authored preview terms]], Stripe reserves the right to use standard behavior, pause subscription processing, or both if a customization fails or causes harm. The preceding authoring section describes the standard fallback for a user-authored script.

- [[source-stripe-billing-scripts-stripe-authored]] — November 2026 prebuilt script catalog, workflow scope, version switching and authored fallback qualifications.
- [[source-stripe-billing-scripts-stripe-authored-customer-balance]] — November 2026 prebuilt minimum-collection and maximum-credit scripts for subscription invoices.
- [[source-stripe-billing-scripts-stripe-authored-discount-calculation]] — November 2026 early-access guide to prebuilt capped, quantity and Price-targeted coupon calculators.
- [[source-stripe-billing-scripts-stripe-authored-invoice-item-creation-and-routing]] — November 2026 prebuilt routing, fractional proration suppression and zero-quantity metered-item suppression.
- [[source-stripe-billing-scripts-stripe-authored-proration]] — November 2026 prebuilt interval rounding and metadata-driven full-price proration overrides.

## Sources

- [[source-stripe-billing-scripts]] — November 2026 overview of the Billing workflow and Stripe-authored versus user-authored script paths.

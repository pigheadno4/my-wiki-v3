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

A user-authored Billing Script targets a typed extension point. After CLI upload, wait for Stripe processing and review before installing through the Dashboard or the App Install API. With sandbox approval, install the private app, follow the activation steps for that extension and test. For Discount Calculation, configure the installed extension when you create a custom coupon in the Dashboard or API. Skip the activation step on the Billing customizations page. See [[source-stripe-billing-scripts-discount-calculation#December 29, 2026 · Customize discount calculations|discount extension setup]]. Wait for production approval before live installation and activation. Version changes immediately affect future operations. The general fallback is standard functionality for the affected operation. A failed Discount Calculation script gives a zero discount without a retry. See [[source-stripe-billing-scripts-author-your-own#December 29, 2026 · Author your own scripts|authoring and approving a script]] and [[source-stripe-billing-scripts-configure#December 29, 2026 · Configure a script in the Dashboard|configuration]].

- [[source-stripe-billing-scripts-configure]] — November 2026 Dashboard activation, reversion, roles and execution monitoring.

- [[source-stripe-extensions-scripts-build-prorations-extension#November 2026 building a Billing proration extension]] — November 2026 private-preview proration script scaffold, schema generation, validation and activation.
- [[source-stripe-billing-scripts-configure#November 2026 Stripe script monitoring and debugging]] — November 2026 Billing script failure conditions, Workbench inspection and notification limits.

## Customer balance and discounts

- [[source-stripe-billing-scripts-customer-balance]] — November 2026 typed customer balance extension for subscription invoices, signed amounts and tiered-item update limits.

The November 2026 early-access Discount Calculation guide supports extension-backed custom coupons at the quote level. Stripe calculates the discount on the quote. When you accept it, Stripe recalculates the discount for the resulting invoice or subscription. Legacy script-backed coupons remain unsupported on Quotes. A failing Discount Calculation script falls back to zero. See [[source-stripe-billing-scripts-discount-calculation]]. The [[source-stripe-billing-scripts-discount-calculation#December 29, 2026 · Customize discount calculations|December 29 guide]] keeps that distinction. Apply the extension-backed coupon to the quote through the Dashboard or the quote’s `discounts` parameter. Direct application to quote line items is unsupported.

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

## December 2026 documentation

- [[source-stripe-billing-scripts-customer-balance#December 29, 2026 · Apply custom balances to subscription invoices|Apply custom balances to subscription invoices]] — December 2026 Stripe Billing public preview guide to using `billing.customer_balance_application` to control how much customer balance applies to subscription invoices.
- [[source-stripe-billing-scripts-discount-calculation#December 29, 2026 · Customize discount calculations|Customize discount calculations]] — December 2026 Stripe guide to configuring discount calculators during custom coupon creation and testing customer portal cancellation offers on subscriptions without active prebilling.
- [[source-stripe-billing-scripts-prorations#December 29, 2026 · Customize subscription prorations|Customize subscription prorations]] — December 2026 Stripe Billing guide to customizing account-wide subscription prorations with `billing.prorations`, including the private-preview `prorateItems` method planned for deprecation.

- [[source-stripe-billing-scripts-item-handling#December 29, 2026 · Control which items appear on subscription invoices|Control which items appear on subscription invoices]] — December 2026 Stripe public preview guide to subscription invoice item creation, deferral and grouping.
- [[source-stripe-extensions-scripts-build-prorations-extension#December 29, 2026 · Create a prorations extension with a script|Create a prorations extension with a script]] — December 2026 Stripe Billing private preview guide to building, reviewing, installing and activating a `billing.prorations` script.
- [[source-stripe-billing-scripts-stripe-authored-discount-calculation#December 29, 2026 · Discount calculation|Discount calculation]] — December 2026 Stripe guide to creating and testing custom coupons with prebuilt capped, quantity and Price-targeted discount calculators.
- [[source-stripe-billing-scripts-stripe-authored#December 29, 2026 · Stripe-authored scripts|Stripe-authored scripts]] — December 2026 Stripe-authored Billing Scripts guide to Dashboard configuration, invoice item creation and routing, subscription eligibility and version changes.
- [[source-stripe-billing-scripts-author-your-own#December 29, 2026 · Author your own scripts|Author your own scripts]] — Stripe Billing Scripts authoring guide for typed TypeScript extensions, sandbox review, installation and production approval.
- [[source-stripe-billing-scripts-configure#December 29, 2026 · Configure a script in the Dashboard|Configure a script in the Dashboard]] — December 2026 Stripe Billing Dashboard guide to installation by script author, configuration roles, activation, reversion and monitoring.

---
title: "Stripe plugins for Adobe Commerce and Magento Open Source"
type: concept
category: technology
tags: [stripe, adobe-commerce, magento]
---

## Overview

Choose the plugin before following the setup instructions. The combined plugin covers Payments, Billing and Tax. The standalone Stripe Tax plugin has its own installation and configuration path.

## Sources

- [[source-stripe-use-stripe-apps-adobe-commerce]] — Plugin selection overview for Adobe Commerce and Magento Open Source covering the combined Payments, Billing, and Tax plugin and standalone Stripe Tax.
- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-add-additional-metadata]] — Adobe Commerce Payments cookbook for extending Magento’s Stripe module with a custom payment metadata interceptor.
- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-add-custom-events]] — Adobe Commerce cookbook for extending the Stripe Payments module’s enabled webhook events and checking endpoint configuration.
- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-disable-express-checkout-payment-methods]] — Adobe Commerce cookbook on filtering shipping rates in Express Checkout wallet modals with a custom Magento module.

> [!warning] Contradiction
> The cookbook omitted etc/di.xml from the directory tree and gave inconsistent plugin namespaces in the XML and PHP examples. See [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-disable-express-checkout-payment-methods]].

- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-enable-manual-capture]] — Adobe Commerce cookbook for extending the Stripe Payments helper’s manual capture list without a Stripe module upgrade.

> [!warning] Contradiction
> The manual capture cookbook’s di.xml plugin reference and PHP namespace disagree. See [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-enable-manual-capture]].

- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-external-payment-methods]] — Adobe Commerce cookbook covering a Magento module for displaying external payment methods, redirecting customers and identifying the need for separate order reconciliation.
- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-hide-terms]] — Adobe Commerce cookbook for hiding PayPal terms in the PaymentElement with a custom Magento module.
- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-style-payment-element]] — Adobe Commerce cookbook for styling the checkout Payment Element with a custom Magento module and the web Appearance API.
- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-tax-additional-fees]] — Adobe Commerce cookbook on Stripe Tax observers for custom fees, invoice tax results and credit memo refunds.

> [!warning] Contradiction
> The November 7, 2026 cookbook’s credit memo examples conflicted with its refund instructions on the tax field name and value. The [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-tax-additional-fees#December 29, 2026 · Integrate a custom fee to the tax calculation|December 29 examples]] corrected both issues, using `amount_tax` with `$taxAmount` and matching the XML observer to `AddAdditionalFeeForCreditmemo`. In November the whole credit memo observer class also differed between the XML registration and PHP declaration. See [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-tax-additional-fees]].

- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-test-specific-method]] — Adobe Commerce cookbook recipe for diagnosing a missing payment method at checkout using Klarna as an example.
- [[source-stripe-use-stripe-apps-adobe-commerce-payments]] — Adobe Commerce combined plugin guide covering checkout flows, payment methods, 3D Secure testing, subscriptions and localization.
- [[source-stripe-use-stripe-apps-adobe-commerce-payments-admin]] — Adobe Commerce admin guide for Stripe payment refunds, delayed capture, phone orders and customer invoicing.
- [[source-stripe-use-stripe-apps-adobe-commerce-payments-configuration]] — Adobe Commerce Payments plugin configuration guide covering checkout, authorization and capture, webhook management and 3D Secure order handling.

> [!warning] Contradiction
> The configuration guide contradicts itself on whether Authorize Only creates an invoice at checkout. The default behavior remains unresolved. See [[source-stripe-use-stripe-apps-adobe-commerce-payments-configuration]].

- [[source-stripe-use-stripe-apps-adobe-commerce-payments-custom-storefront]] — Adobe Commerce custom storefront guide covering GraphQL checkout, the REST order-first option and saved payment methods.
- [[source-stripe-use-stripe-apps-adobe-commerce-payments-fraud-disputes]] — Adobe Commerce connector guide to Radar reviews, invoice-dependent refunds and dispute-driven order updates.
- [[source-stripe-use-stripe-apps-adobe-commerce-payments-install]] — Adobe Commerce (Magento 2) payments module installation and maintenance guide covering Marketplace and raw packages, compatibility and version 4.1 accounting changes.
- [[source-stripe-use-stripe-apps-adobe-commerce-payments-subscriptions]] — Adobe Commerce plugin guide to Stripe Billing subscriptions, renewal orders, bundle charges, customer edits, bulk plan changes and migration from another platform.
- [[source-stripe-use-stripe-apps-adobe-commerce-payments-tax]] — Public-preview guide to Stripe Tax configuration, live registrations, credit memo reversals and transaction exports in the Adobe Commerce payments plugin.
- [[source-stripe-use-stripe-apps-adobe-commerce-payments-troubleshooting]] — Adobe Commerce payments plugin troubleshooting guide covering installation, upgrade caching, checkout wallets, webhook recovery, and server logs.
- [[source-stripe-use-stripe-apps-adobe-commerce-standalone-tax]] — Standalone Stripe Tax plugin guide for Adobe Commerce covering installation, configuration, live tax registrations, and credit memo reversals.

## Related

- [[stripe-app-integrations]]
- [[stripe-tax]]
- [[stripe]]

## December 2026 documentation

- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-tax-additional-fees#December 29, 2026 · Integrate a custom fee to the tax calculation|Integrate a custom fee to the tax calculation]] — Adobe Commerce cookbook on Stripe Tax observers for custom fees, invoice tax results and corrected credit memo refund examples.
- [[source-stripe-use-stripe-apps-adobe-commerce-payments-admin#December 29, 2026 · Using the Adobe Commerce admin panel|Using the Adobe Commerce admin panel]] — Adobe Commerce admin guide for Stripe refunds, delayed card capture, phone orders and invoice payment requests.

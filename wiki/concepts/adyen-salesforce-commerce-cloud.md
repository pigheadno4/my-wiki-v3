---
title: "Adyen Salesforce Commerce Cloud"
type: concept
category: technology
tags: [adyen, salesforce-commerce-cloud, sfra, composable-storefront, plugin]
---

## Definition

Adyen's Salesforce Commerce Cloud B2C documentation overview describes two storefront integrations: an SFRA payments cartridge using Adyen Web Components, and a Composable Storefront/PWA Kit npm package using Adyen Web Drop-in. Its dated feature matrix is not at parity, and its support table distinguishes separate major-version timelines. The page says SiteGenesis receives no new cartridge features.

## Evidence boundary

This overview is a captured documentation page, not a versioned implementation audit or a merchant deployment record. Its 2025-02-05 last-modified metadata predates release rows for November 2025 and January 2026, so version support must be checked against the applicable current release. The Salesforce Order Management package is mentioned only as a feature-compatibility row; this overview does not define OMS operations, configuration, payment outcomes, or settlement.

## December 27, 2026 guide revisions

**Composable Storefront.** December raises the documented PWA Kit minimum from 3.12.0 to 3.18.0 and describes Retail React App 9 instead of 8. Node 22 and npm 11 remain the minimums. [[source-adyen-docs-plugins-salesforce-commerce-cloud-composable-storefront-install-and-set-up-the-package]]

After deployment and testing, use `AdyenCheckoutProvider` for payment-method configuration before package v4.0.0. From v4.0.0, December directs developers to `AdyenCheckout` through `paymentMethodsConfiguration`. The September guide did not distinguish these versions. December adds optional per-method disclaimers from v4.7.0, excluding branded buttons. [[source-adyen-docs-plugins-salesforce-commerce-cloud-composable-storefront-customization-guide]]

September’s Apple Pay express introduction and v4.2.0 tab disagreed about product-detail display. December explicitly limits the basket-first condition to versions before v4.2.0 and adds merchant-owned certificate instructions for cart and product-detail Apple Pay express from v4.7.0, including server-side merchant validation. The earlier guide established support for Adyen’s certificate without establishing exclusivity. [[source-adyen-docs-plugins-salesforce-commerce-cloud-composable-storefront-set-up-payment-methods]]

For Composable Storefront, December lists Scalapay, MobilePay and Vipps from 4.6.0 where September marked them unsupported. Check SFRA versions separately. These support listings alone cannot establish merchant enablement. [[source-adyen-docs-plugins-salesforce-commerce-cloud-supported-payment-methods]]

**SFRA.** The October 16 wiki summary conflated `/src/cartridges` with Adyen’s default cartridge. Both guides tie the support risk to customizing the default cartridge. The separate cartridge procedure and method and hook file paths do not establish that every change under that directory affects support. December adds BNPL disclaimer guidance from SFRA v26.5.0 for supported methods in EU and UK markets. [[source-adyen-docs-plugins-salesforce-commerce-cloud-sfra-customization-guide]]

## Sources

- [[source-adyen-docs-plugins-release-notes]] — 2026-12-27 · Adyen’s December 27, 2026 release notes cover Adobe Commerce and its Express and Hyvä modules, Salesforce SFRA and Composable Storefront migrations, NetSuite Payments and Reconciliation Bundles, and Cegid Retail Y2 CPOS fixes.


- [[source-adyen-docs-plugins-salesforce-commerce-cloud-composable-storefront-upgrade]] — 2023-modified, 2026-09-15-captured Retail React `@adyen/adyen-salesforce-pwa` dependency-upgrade outline with major-release recommendation and MRT deployment link; build step repeats `npm install`, so verify the actual build and selected-release compatibility.


- [[source-adyen-docs-plugins-salesforce-commerce-cloud-sfra]] — 2024-modified, 2026-09-15-captured SFRA cartridge/Web Components landing guide with dated SFRA/Node support, default-checkout customization caveat and linked setup/test/go-live route; no exact release or payment-outcome proof.


- [[source-adyen-docs-plugins-salesforce-commerce-cloud-composable-storefront-troubleshooting]] — 2024-modified, 2026-09-15-captured Composable Storefront diagnostic route through logs, package version, release notes, GitHub issues and Support; cache/custom-cartridge isolation belongs to separate SFRA guidance, and no fix or payment result is verified.


- [[source-adyen-docs-plugins-salesforce-commerce-cloud-composable-storefront]] — 2024-modified, 2026-09-15-captured PWA Kit/Adyen Web Drop-in package landing page with test-account and child setup/go-live/migration routes; navigation is not deployment or payment proof.


- [[source-adyen-docs-plugins-salesforce-commerce-cloud-sfra-install-the-cartridge-and-import-the-metadata]] — 2023-modified, 2026-09-15-captured SFRA cartridge WebDAV/build and site-metadata import guide, with conditional ES5 transpilation, Business Manager service changes and endpoint-version warning; setup procedure is not deployment or payment proof.


- [[source-adyen-docs-plugins-salesforce-commerce-cloud-composable-storefront-customization-guide]] — 2026-12-27 · The 2026-12-27 Adyen Salesforce Commerce Cloud Composable Storefront PWA package guide covers version-specific checkout configuration and server-side extensions.


- [[source-adyen-docs-plugins-salesforce-commerce-cloud-sfra-upgrade]] — 2024-modified, 2026-09-15-captured SFRA cartridge default/custom upgrade paths, v23.3.2-to-v24.1.0 path split and intervening breaking-change review; no merchant deployment or compatibility proof.


- [[source-adyen-docs-plugins-salesforce-commerce-cloud-sfra-troubleshooting]] — 2020-modified, 2026-09-15-captured SFRA cartridge diagnostic guide for cache/customization/log isolation, method/configuration errors and exact OriginKey/PayPal symptoms; remedies are conditional, not verified fixes.


- [[source-adyen-docs-plugins-salesforce-commerce-cloud-sfra-customization-guide]] — 2026-12-27 · Adyen’s 2026-12-27 Salesforce Commerce Cloud SFRA cartridge guide covers checkout customization, including BNPL disclaimers for supported methods in EU and UK markets from v26.5.0.


- [[source-adyen-docs-plugins-salesforce-commerce-cloud-composable-storefront-go-live-checklist]] — 2023-modified, 2026-09-15-captured Composable Storefront live-preparation checklist for separate live account/API/MRT/webhook/region setup, conditional wallets, 3DS/CSP and fee-incurring real-detail tests; a checklist or webhook HTTP 200 is not proof of payment completion.


- [[source-adyen-docs-plugins-salesforce-commerce-cloud-supported-payment-methods]] — 2026-12-27 · Adyen’s Salesforce Commerce Cloud guide compares payment method versions for SFRA and Composable Storefront. In Customer Area, merchants can request payment methods for their whole merchant account or, if the account has stores, for one or more selected stores.


- [[source-adyen-docs-plugins-salesforce-commerce-cloud-composable-storefront-set-up-payment-methods]] — 2026-12-27 · Adyen’s 2026-12-27 Salesforce Composable Storefront guide covers payment-method activation and version-specific express checkout setup in the Retail React App.


- [[source-adyen-docs-plugins-salesforce-commerce-cloud-composable-storefront-install-and-set-up-the-package]] — 2026-12-27 · The 2026-12-27 Adyen guide covers installing, deploying and testing the Salesforce Commerce Cloud Composable Storefront PWA package and its companion cartridge.


- [[source-adyen-docs-plugins-salesforce-commerce-cloud-sfra-go-live-checklist]] — 2026-09-15 SFRA live-preparation checklist for separate live account/credentials/webhooks, real-payment testing, versioned Business Manager settings and older shared-prefix limit; checklist completion is not outcome proof.


- [[source-adyen-docs-plugins-salesforce-commerce-cloud-sfra-set-up-payment-methods]] — 2023-modified, 2026-09-15-captured SFRA cartridge guide to merchant-account method prerequisites, Business Manager processor/display settings and conditional Apple Pay, Amazon Pay, Klarna, installments, gift-card, Google Pay and PayPal setup; configuration is not live outcome proof.


- [[source-adyen-docs-plugins-salesforce-commerce-cloud-sfra-set-up-the-cartridge]] — 2026-09-15 Adyen SFRA cartridge setup guide for test/live keys, storefront and Business Manager configuration, webhook security and scheduled order-status processing, plus optional features and pending CSC payment-link orders.


- [[source-adyen-docs-plugins-salesforce-commerce-cloud]] — 2026-09-15 SFCC B2C storefront overview for SFRA cartridge/Components versus Composable PWA package/Drop-in, dated feature and support comparison, and SiteGenesis limit.

## Related

- [[adyen]]

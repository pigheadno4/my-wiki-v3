---
title: "Adyen Composable Storefront customization guide"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/plugins/salesforce-commerce-cloud/composable-storefront/customization-guide"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/plugins/salesforce-commerce-cloud/composable-storefront/customization-guide/2026-12-27.md"
  - "adyen/docs/plugins/salesforce-commerce-cloud/composable-storefront/customization-guide/2026-09-15.md"
tags: [adyen, salesforce-commerce-cloud, composable-storefront, customization, webhooks]
---

## Overview

Adyen’s Salesforce Commerce Cloud Composable Storefront guide covers checkout and server overrides for a deployed, tested PWA integration. Adyen recommends starting after successful Managed Runtime deployment and testing, keeping overrides modular and documenting them. Developers must leave the Adyen npm package code unchanged (2026-12-27, lines 21–36).

## Key takeaways

On package v4.0.0 or later, pass paymentMethodsConfiguration to AdyenCheckout. Earlier versions use AdyenCheckoutProvider. The guide also covers styling, translations and Drop-in callbacks (2026-12-27, lines 41–57).

Optional disclaimers above the Adyen Web payment button require package v4.7.0 or later. Branded buttons never display them. The merchant selects methods and supplies approved text localized for the shopper’s storefront locale. Put disclaimerMessage under each selected method in paymentMethodsConfiguration. A message containing %{terms} requires linkText and an HTTPS link. A non-HTTPS link suppresses the message (2026-12-27, lines 37, 59–75).

Use controller override arrays. The wiki flags inconsistent path spellings and ordering language in the server example (2026-12-27, lines 96–104, 116). After webhook setup, AUTHORISATION is enabled by default. Extend handling for additional payment events and order flows. Use the B2C Commerce Orders API for status updates. Salesforce OMS compatibility requires custom webhook handling to sync ready-for-export orders to OMS (lines 109–138).

> [!warning] Contradiction
> Conflict in the wiki’s checkout guidance arises if readers apply the 2026-09-15 instruction to every package version. The earlier guide directed front-end customizations to AdyenCheckoutProvider without a version distinction (lines 30–41). The 2026-12-27 guide limits that payment-method configuration route to versions before v4.0.0 and directs v4.0.0 or later to AdyenCheckout through paymentMethodsConfiguration (lines 41–48). It adds an explicit deployed-and-tested requirement and optional per-method disclaimers from v4.7.0, excluding branded buttons (lines 30–37, 59–75). The 2026-09-15 guide recommended deployment and testing and described appearance and callbacks without disclaimer instructions (lines 19–26, 34–46). The earlier wiki also overstated the 2026-09-15 webhook instruction by saying other event or order flows need a custom controller. Both captures describe extending handling when receiving additional payment events and implementing additional order processing flows together (2026-09-15, lines 63–70, 2026-12-27, lines 109–116). Both prohibit package edits and require custom ready-for-export synchronization for OMS compatibility (2026-09-15, lines 26, 92, 2026-12-27, lines 28, 138).

## Related

- [[adyen]] · [[adyen-salesforce-commerce-cloud]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2024-09-11-last-modified, 2026-09-15-captured guide describes extension points for Adyen's Salesforce Commerce Cloud **Composable Storefront/PWA** npm-package integration. It recommends starting after Managed Runtime deployment and integration testing, then overriding package functions for checkout UI, server controllers and webhook handling. It is separate from the SFRA cartridge route. See [[adyen-salesforce-commerce-cloud]] and [[adyen]].

### Key takeaways · 2026-09-15

- **Upgrade-safe extension boundary:** Create documented, modular overrides; the guide says not to modify Adyen npm package code. These are recommended practices for future upgrades and troubleshooting, not evidence that a deployed customization is compatible with any particular package version.
- **Front end:** Pass checkout customizations to `AdyenCheckoutProvider`. The listed options include checkout styling, payment-method appearance through `paymentMethodsConfiguration`, localization, Drop-in `beforeSubmit`/`onSubmit` callbacks and an added CSS import. Linked GitHub implementations and Web Drop-in 5.63.0 references are examples, not a support or payment-success guarantee.
- **Server and webhook controllers:** The guide describes adding/replacing controllers through an override array in `overrides/app/ssr.js`, with custom payment functions such as pre-authorization risk checks as examples. Its introductory path is misspelled `ovverrides/app/ssr.js` while its webhook section uses `overrides/app/ssr.js`; verify the installed package/path rather than copying the typo. The webhook example retains `authenticate`, `validateHmac`, and `parseNotification` before a custom handler; preserving those security steps matters when adapting the example.
- **Order handling boundary:** After webhook setup, `AUTHORISATION` handling is described as enabled by default. Other event/order flows need a custom webhook controller; the guide points to B2C Commerce Orders API for order, payment and export statuses. The package has no pre-built integration with Adyen's Salesforce OMS package, so OMS compatibility requires custom webhook handling for ready-for-export synchronization. A registered controller, webhook receipt or updated Commerce status is not proof of a successful payment, export or settlement.

### Detail locators · 2026-09-15

- Lines 15–26: identity, recommended MRT deployment/testing prerequisite, modular overrides and do-not-modify-package guidance.
- `## Front end customizations`, lines 28–46: provider, styling, translations, callbacks, CSS and linked examples.
- `## Back-end customizations`, lines 48–59: controller override arrays, payment-controller example and misspelled introductory path.
- `## Webhook controller customizations`, lines 61–92: configured webhooks, default AUTHORISATION handler, security-function chain, Orders API status route and absence of pre-built OMS integration.

### Related · 2026-09-15

- [[adyen-salesforce-commerce-cloud]] — SFRA versus Composable Storefront route and dated support boundary.
- [[source-adyen-docs-plugins-salesforce-commerce-cloud-composable-storefront-install-and-set-up-the-package]] — deployment, test and webhook setup prerequisites.
- [[source-adyen-docs-plugins-salesforce-commerce-cloud-composable-storefront-go-live-checklist]] — live-preparation and outcome-check boundary.

## Raw Sources

- [[raw/adyen/docs/plugins/salesforce-commerce-cloud/composable-storefront/customization-guide/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/plugins/salesforce-commerce-cloud/composable-storefront/customization-guide/2026-09-15|Composable Storefront customization guide, captured 2026-09-15]]

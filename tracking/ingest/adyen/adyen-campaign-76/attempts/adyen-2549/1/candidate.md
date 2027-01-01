---
title: "Standard integration Hosted Checkout versus Drop-in"
type: source
date_ingested: 2026-10-21
original_format: webpage
canonical_url: "https://docs.adyen.com/standard/integration"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/standard/integration/2026-12-27.md"
  - "adyen/docs/standard/integration/2026-09-15.md"
tags: [adyen, standard-integration, online-payments, hosted-checkout, drop-in]
---

## Overview

Adyen’s Standard online payments guide helps merchants choose between Hosted Checkout and Web Drop-in according to implementation resources, customization and business needs. With Hosted Checkout, the merchant’s server makes a Checkout API request and the merchant redirects the shopper to Adyen’s domain. With Drop-in, the server makes one Checkout API request and the merchant loads Adyen’s payment form on its own website (2026-12-27, lines 19–26, 34–36 and 60–68).

## Key takeaways

Both options require merchants to build their own payment and webhook servers. For Apple Pay, Hosted Checkout uses Adyen’s certificate and Drop-in uses the merchant’s own certificate (2026-12-27, lines 37–40).

Both columns mark payments with available methods, payment-detail storage, Adyen Uplift and accessibility features. The accessibility row specifies WCAG 2.2 Level AA and identifies the Drop-in UI as audited. The marks indicate feature availability without establishing mandatory use or individual merchant eligibility (lines 42–52).

Only Drop-in is marked for styling individual payment methods, updating the amount after a payment session starts, triggering custom client-side actions when the shopper selects a method and automatically displaying an Adyen Giving donation form after payment. The guide gives no cutoff for amount updates (lines 53–56).

> [!info] Documentation changes
> On 2026-09-15, line 52 described accessibility features following WCAG 2.1 for both options without specifying a level or audit scope. On 2026-12-27, line 52 specifies WCAG 2.2 Level AA for the shared feature row and names only the Drop-in UI as audited. The earlier wiki’s statement that the chooser supplied no timing detail for amount changes was too broad. Both 2026-09-15 and 2026-12-27, line 54, explicitly place the Drop-in amount update after the payment session starts. Neither specifies the cutoff. Both dates retain the same checkout domains, merchant server responsibilities, Apple Pay certificate assignments, feature marks and implementation paths (lines 34–40, 44–56 and 60–68 in each capture). The revised wording does not establish an audit of Hosted Checkout or the date any implementation changed.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured [[adyen]] Standard online-payments child page compares two prebuilt checkout presentations: **Hosted Checkout** redirects shoppers to Adyen's payment page, while **Drop-in** renders Adyen's form on the merchant website. It is an option-selection guide within [[adyen-online-payments]], not a claim that either path is deployed or every listed feature is enabled for a merchant (raw lines 15–26).

### Key takeaways · 2026-09-15

- Both options still require the merchant to build its **own payment server and webhook server**. Hosted Checkout moves the shopper to an Adyen-hosted domain; Drop-in keeps the shopper on the merchant's domain with embedded UI. The table assigns Adyen's Apple Pay certificate to Hosted Checkout and the merchant's own certificate to Drop-in, subject to the payment-method setup guide (raw lines 28–40).
- The table presents common **available features** such as payment with an available method, payment-detail storage, Uplift and accessibility support. Its “Required” icon is used as a table mark for feature availability; it does not show that every feature is mandatory in every integration or enabled for a particular account, shopper, region or method (raw lines 42–52).
- The comparison marks additional options only under **Drop-in**: payment-method styling, session amount update after start, custom client-side selection actions and an automatic Giving donation form. The page supplies no lifecycle detail for when a session amount may change or whether a donation is available; the linked child guides own those conditions (raw lines 53–56).
- The chooser routes to separate Standard Hosted Checkout and Drop-in implementation guides. Hosted Checkout is described as a server Checkout API request followed by a shopper redirect; Drop-in as one server Checkout API request plus prebuilt on-page form. A request or UI render is not an authorization, capture, settlement or webhook outcome (raw lines 60–68).

### Detail locators · 2026-09-15

- Standard two-option identity and selection criterion: raw lines 19–26.
- Domain, server/webhook ownership and Apple Pay certificate comparison: raw lines 28–40.
- Shared and Drop-in-only feature marks: raw lines 42–56.
- Child implementation routes: raw lines 60–68.

### Related · 2026-09-15

- [[source-adyen-docs-standard]]
- [[source-adyen-docs-standard-integration-hosted-checkout]]
- [[source-adyen-docs-standard-integration-drop-in]]
- [[source-adyen-docs-standard-integration-payment-method-setup]]

## Raw Sources

- [[raw/adyen/docs/standard/integration/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/standard/integration/2026-09-15|Pinned Standard integration chooser]]

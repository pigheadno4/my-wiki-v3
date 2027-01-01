---
title: "Adyen Test Card Numbers"
type: source
date_ingested: 2026-10-12
original_format: webpage
canonical_url: "https://docs.adyen.com/development-resources/test-cards-and-credentials/test-card-numbers"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/development-resources/test-cards-and-credentials/test-card-numbers/2026-12-27.md"
  - "adyen/docs/development-resources/test-cards-and-credentials/test-card-numbers/2026-09-15.md"
tags: [adyen, test-cards, online-payments, testing, 3d-secure]
---

## Overview

Adyen lists card numbers, expiry dates and security codes for testing online payments exclusively on its test platform. Physical POS test cards are covered separately. RevenueProtect can block apparently fraudulent test payments. Testers can temporarily add the test card and shopper details to a trust list (lines 19–33).

## Key takeaways

For a successful card payout test, select a Visa marked Payout eligible. The four labeled cards return Y in payoutEligible when checked for payout eligibility. That result alone does not establish payout completion (lines 206–213, 221–222).

Chrome and Android tools support Drop-in and Components testing. Before the client integration is ready, testers can prefix test credentials with `test_` for server API calls. The Mastercard `/payments` example shows the encrypted card fields (lines 35–69).

Brand tables give exact credentials and security-code exceptions (lines 71–253). Payment method setup determines whether the Bancontact/Visa Debit card ending in 9910 routes to Bancontact or Visa (lines 84–86). Online Maestro requires 3D Secure (line 161). Payments with the Russia-issued Visa ending in 0003 are always blocked with error 907 because Adyen does not process transactions within Russia (lines 235–241). The 3D Secure 2 table identifies enrolled cards without guaranteeing an authentication outcome (lines 255–275).

> [!info] Documentation changes
> On 2026-09-15, the Visa table listed four cards without payout labels or payout selection guidance (lines 206–211, 219–220). On 2026-12-27, the guide marks those same cards Payout eligible, directs testers to use a labeled Visa for a successful card payout test and specifies that an eligibility check returns Y in payoutEligible (lines 206–213, 221–222). The test-platform restriction, RevenueProtect caution, server-side `test_` example and online Maestro requirement remain unchanged (both captures, lines 31–33, 52–69, 159–166). The Russia-issued Visa block and 3D Secure 2 enrollment list also remain unchanged (2026-09-15, lines 233–239, 253–273 and 2026-12-27, lines 235–241, 255–275). The new labels do not establish when eligibility began or how unlabeled cards respond.

## Related

- [[adyen]] · [[adyen-payment-testing]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen page is a catalog of card numbers, expiry values, and security codes for testing online-payment integrations on Adyen's test platform. It also points to browser and Android test-card tools, shows a server-side `test_` credential convention, and lists cards enrolled for 3D Secure 2 scenarios. Physical POS test cards are a separate route.

### Key takeaways · 2026-09-15

- The listed numbers work only on Adyen's test platform. They are test fixtures, not proof of live acceptance, issuer behavior, or production payment success. The page warns that RevenueProtect can block a test payment that appears fraudulent; its suggested trust-list step is temporary testing guidance.
- When the client-side integration is not ready, the page shows adding `test_` to test card credentials in a server `/payments` request's encrypted-card-detail fields. This is a test-platform shortcut, not a live encryption method. The shown Mastercard values and `/payments` body are examples.
- Brand and method tables provide exact card data in the raw. Some entries carry behavior qualifications: Bancontact/Visa routing depends on payment-method setup; online Maestro requires 3D Secure; the listed Russia-issued Visa test card is documented to be blocked with error 907 because Adyen does not process transactions within Russia.
- The separate 3D Secure 2 table identifies enrolled test cards and points to a scenario guide. The card list alone does not establish a particular authentication result.

### Detail locators · 2026-09-15

- Opening and `## Requirements` (raw lines 15–33): online versus POS test-card route, test-platform-only limit, and RevenueProtect qualification.
- `## Tools for testing` and `## Encrypted card details` (raw lines 35–69): Web/Android test-card tools and the server-side `test_` example.
- Card-brand tables (raw lines 71–251): American Express, Bancontact, Cartes Bancaires, China UnionPay, Dankort, Diners, Discover, Eftpos, Elo, Hipercard, JCB, Maestro, Mastercard, UATP, US Debit, Visa, Visa Electron, and V Pay fixtures; see raw for exact values, security-code exceptions, country codes, and footnotes.
- `## 3D Secure 2` (raw lines 253–273): enrolled cards and route to 3DS2 scenario testing.

### Related · 2026-09-15

- Company: [[adyen]]
- Concept: [[adyen-payment-testing]]

## Raw Sources

- [[raw/adyen/docs/development-resources/test-cards-and-credentials/test-card-numbers/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/development-resources/test-cards-and-credentials/test-card-numbers/2026-09-15|2026-09-15 Adyen online test-card catalog]]

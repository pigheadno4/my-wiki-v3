---
title: "Adyen Web Drop-in and Components Accessibility"
type: source
date_ingested: 2026-10-10
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/accessibility"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/online-payments/accessibility/2026-12-27.md"
  - "adyen/docs/online-payments/accessibility/2026-09-15.md"
tags: [adyen, online-payments, accessibility, web, drop-in, components, wcag]
---

## Overview

Adyen reports WCAG 2.2 Level AA conformance for its prebuilt Web Drop-in and Web Components checkout UIs. Merchants can use the Accessibility Conformance Report (ACR), a completed Voluntary Product Accessibility Template (VPAT), as evidence for their accessibility work. Its scope covers default, uncustomized rendering from v6.40.2 onward and excludes merchant-built payment UIs using the API and payment terminals (lines 19–31, 47, 83–87).

## Key takeaways

Level Access used automated, manual and functional tests on a representative sample with NVDA and Chrome. Adyen reports support for all WCAG 2.2 Level A and AA criteria without exceptions. Customization can affect conformance, including by reducing color contrast (lines 49–51, 85).

The guide lists six new checkout-relevant WCAG 2.2 criteria, marks Parsing as no longer applicable and explains the four POUR principles (lines 57–77).

The August 2026 report identifies v6.40.2, lists September 2025 as the evaluation completion date and covers WCAG 2.0, 2.1 and 2.2 at Levels A and AA. Adyen recommends v6.40.2 or later for accessibility and directs merchants who find accessibility issues to Support (lines 87–97, 101–114).

> [!info] Documentation changes
> On 2026-09-15, Adyen described testing against all WCAG 2.1 criteria, reported a flawless Level AA rating for Web Drop-in and Components v5.49.0 or later and recommended upgrading to that version or later (lines 35, 54–58, 66). On 2026-12-27, Adyen reports WCAG 2.2 Level AA conformance and recommends v6.40.2 or later. The ACR was issued for v6.40.2, while the scope table includes later versions with default rendering. API-built payment UIs and terminals are excluded (lines 19–31, 85–87, 97, 107–114). The earlier recommendation does not establish WCAG 2.2 coverage for v5.49.0. Both captures describe Level Access involvement and the same four POUR principles (2026-09-15, lines 35, 43–48 and 2026-12-27, lines 49, 72–77). December adds the evaluation methods, customization caveat, WCAG 2.2 criteria changes and Support route (lines 49–51, 57–68, 93).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This unversioned [[adyen]] documentation page describes the accessibility purpose of Web Drop-in and Components, Adyen's Voluntary Product Accessibility Template (VPAT), the WCAG 2.1 standard and its POUR principles, and a version-qualified accessibility statement. It routes accessibility evidence for the [[adyen-online-payments]] web surfaces; it does not establish accessibility or legal compliance for a merchant's complete checkout.

### Key takeaways · 2026-09-15

- The page defines digital accessibility as designing and developing digital products so people with disabilities can use and interact with them effectively. Its product scope is Web Drop-in and Components, not every Adyen product or a merchant's surrounding checkout.
- A VPAT is described as a standardized document through which a vendor reports a product or service's accessibility, particularly for public-sector or accessibility-focused procurement. The page says Adyen partnered with Level Access to obtain a VPAT for Web Drop-in and Components and that those surfaces were tested against all criteria in WCAG 2.1.
- The page describes WCAG 2.1 as a W3C Web Accessibility Initiative framework covering visual, auditory, cognitive, and motor disabilities. It summarizes the four POUR principles: perceivable, operable, understandable, and robust.
- Adyen states that Web Drop-in and Components meet WCAG 2.1 Level AA and reports a "flawless Level AA rating" for version `5.49.0` or later. The page recommends upgrading to `5.49.0` or later to use the documented accessibility improvements.
- The version claim is a statement in this captured Adyen page, last modified in 2023 and fetched on 2026-09-15. The linked Checkout Web VPAT PDF was not included in or read as part of this raw snapshot. Treat the source as a locator to the reported assessment, not as an independent audit, a guarantee about every later release or configuration, or proof that a merchant's end-to-end experience satisfies current accessibility laws or standards.

### Detail locators · 2026-09-15

- `# Accessibility`, lines 17-19 — page purpose and definition of digital accessibility.
- `## Importance of accessibility`, lines 21-29 — inclusivity, legal/ethical, audience, business, and user-experience rationale.
- `## Voluntary Product Accessibility Template`, lines 31-35 — VPAT purpose, Level Access involvement, Web Drop-in/Components scope, and WCAG 2.1 test scope.
- `## Web Content Accessibility Guidelines 2.1` through `## Core principles`, lines 37-48 — standard identity, disability scope, and the four POUR principles.
- `## Adyen's commitment to accessibility`, lines 50-66 — Adyen's Level AA statement, `v5.49.0`-or-later qualification, linked VPAT route, ongoing-efforts statement, and upgrade recommendation.

### Related · 2026-09-15

- [[adyen]] — provider page.
- [[adyen-online-payments]] — provider-level online-payments architecture and source routes.

## Raw Sources

- [[raw/adyen/docs/online-payments/accessibility/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/online-payments/accessibility/2026-09-15|Adyen online-payments accessibility (2026-09-15 snapshot)]]

---
title: "Adyen SFRA customization guide"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/plugins/salesforce-commerce-cloud/sfra/customization-guide"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/plugins/salesforce-commerce-cloud/sfra/customization-guide/2026-12-27.md"
  - "adyen/docs/plugins/salesforce-commerce-cloud/sfra/customization-guide/2026-09-15.md"
tags: [adyen, salesforce-commerce-cloud, sfra, cartridge-customization, checkout]
---

## Overview

Adyen’s Salesforce Commerce Cloud SFRA guide covers checkout overrides, payment-method configuration and pre-authorization checks. From cartridge v23.2.1, developers can place a separate cartridge before Adyen’s by default. Its custom code survives upgrades, and Adyen can continue cartridge support for supported versions (2026-12-27, lines 25–41, 61–69).

## Key takeaways

Adyen discourages direct changes to /src/cartridges. Customizing its default cartridge can jeopardize support and complicate upgrades and troubleshooting. The wiki flags an ambiguity because the guide also directs developers to create a separate cartridge there and identifies method and hook files under that path. To migrate existing changes, compare against the installed version’s public release and extract custom code into a separate cartridge (2026-12-27, lines 27–47, 75–113, 162–173, 248–250).

From SFRA v26.5.0, merchants can supply checkout disclaimers for supported buy now, pay later (BNPL) methods in EU and UK markets. There is no default wording. The cartridge selects the first configured message by exact type, family, then generic bnpl, taking its whole entry without inheriting a generic link. Test each configured variant and translation with an enabled, supported method and an EU or UK shipping address (lines 203–238).

From v25.4.0, custom app.payment.pre.auth checks can block or allow the cartridge’s /payments authorization request. Allowing it does not establish authorization (lines 242–255). Method options and troubleshooting appear at lines 115–201 and 257–266.

> [!warning] Contradiction
> Conflict inferred by the wiki requires qualification. The 2026-10-16 wiki summary conflated /src/cartridges with the default Adyen cartridge and treated the method-file procedure as subject to the support warning, while explicitly leaving the relationship unresolved. The reciprocal row asserted a conflict. On 2026-09-15, Adyen discouraged direct changes to /src/cartridges but instructed developers to create a separate cartridge there and directed them to method and hook files under that path (lines 23–27, 35–45, 160–171, 201–214). The 2026-12-27 guide retains those instructions (lines 25–29, 37–47, 162–173, 242–255). The stated support risk concerns customization of Adyen’s default cartridge. Neither capture establishes that every change under the directory carries that risk, explains an exemption for the method or hook procedures, or establishes that the procedures are incompatible. Rebuilding and deploying method configuration remain conditional where applicable.
>
> On 2026-09-15, the card configuration example led directly into pre-authorization checks (lines 173–214). On 2026-12-27, a new section between them documents merchant-supplied BNPL disclaimers for supported methods in EU and UK markets from SFRA v26.5.0, including message selection, optional links, localization and test checkout verification (lines 175–244). The capture dates do not establish the feature’s launch date.

## Related

- [[adyen]] · [[adyen-salesforce-commerce-cloud]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen guide describes checkout-flow, payment-method configuration, and pre-authorization customization for the Salesforce Commerce Cloud Storefront Reference Architecture (SFRA) cartridge. It recommends placing merchant code in a separate cartridge before the Adyen cartridge so version upgrades can preserve that code and supported-version cartridge support can continue. The page is an SFRA customization guide, not Composable Storefront/PWA Kit authority or evidence that any custom checkout has been deployed or paid successfully. [[adyen]] [[adyen-salesforce-commerce-cloud]]

### Key takeaways · 2026-09-15

- The guide says direct changes to the default Adyen `/src/cartridges` can make support unavailable and upgrades/troubleshooting harder. Its separate-cartridge approach is available by default from v23.2.1, with the custom cartridge added before Adyen cartridges in the site cartridge path. It gives an extraction route for prior edits to the default code. The stated support continuation is conditional on a supported cartridge version, not a guarantee for arbitrary customization.
- The payment-method section lists methods that accept custom configuration and examples of `showPayButton`, `environment` (`test` or `live`), `onSubmit`, `onError`, and `onAuthorised` options. These are storefront configuration/callback descriptions; the method list does not prove a merchant has each method enabled, regional eligibility, security compliance, or a successful payment. An `onAuthorised` callback describes authorization, not capture or settlement.
- A material ambiguity in this page: its preferred separate-cartridge route discourages direct default-cartridge edits (lines 23–39), while `### How to customize` instructs editing files under `/src/cartridges/app_adyen_SFRA/...` (lines 160–171). Treat that direct-edit procedure as subject to the earlier support and upgrade warning; this source does not resolve how the two instructions fit together.
- From v25.4.0, an `app.payment.pre.auth` hook can run custom checks before the cartridge's Adyen `/payments` authorization request. Returning `error: true` stops the cartridge from making that request; `error: false` lets it proceed. The third-party risk-provider call is an example, not a built-in risk decision or proof of a payment outcome.
- The guide directs unit/end-to-end testing and deployment checks around customization. Its listed `npm install` and `npm run build` commands alone do not demonstrate tests passed. Display troubleshooting points to `showPayButton` and live Customer Area enablement; API errors point to Business Manager credentials. Actual version compatibility and method behavior require the installed cartridge and environment.

### Detail locators · 2026-09-15

- Opening, lines 19–39: Salesforce customization route, support boundary, no-default-edit warning, v23.2.1 separate-cartridge condition.
- `## Add custom code in a separate cartridge`, lines 41–67: creation, cartridge path order, build and test steps. `## Extract custom code from the default cartridge`, lines 73–111: comparison and migration navigation.
- `## Customize payment methods`, lines 113–158: method list and featured configuration options; `### How to customize`, lines 160–199: direct-path instructions and illustrative card configuration.
- `## Implement pre-authorization checks`, lines 201–214: v25.4.0 hook and return-value branch.
- `## Troubleshoot common issues`, lines 216–225: displayed-method, credential and deployment checks.

### Related · 2026-09-15

- [[adyen-salesforce-commerce-cloud]] — provider SFCC concept and SFRA-versus-Composable boundary.
- [[source-adyen-docs-plugins-salesforce-commerce-cloud-sfra-set-up-the-cartridge]] — SFRA setup and credential/webhook route.
- [[source-adyen-docs-plugins-salesforce-commerce-cloud-sfra-set-up-payment-methods]] — method-specific setup prerequisites.

## Raw Sources

- [[raw/adyen/docs/plugins/salesforce-commerce-cloud/sfra/customization-guide/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/plugins/salesforce-commerce-cloud/sfra/customization-guide/2026-09-15|Adyen SFRA customization guide, fetched 2026-09-15]]

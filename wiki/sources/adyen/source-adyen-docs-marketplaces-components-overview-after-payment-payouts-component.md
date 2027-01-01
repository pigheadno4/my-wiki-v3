---
title: "Adyen Marketplace payout reporting components"
type: source
date_ingested: 2026-10-21
original_format: webpage
canonical_url: "https://docs.adyen.com/marketplaces/components-overview/after-payment/payouts-component"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/marketplaces/components-overview/after-payment/payouts-component/2026-12-27.md"
  - "adyen/docs/marketplaces/components-overview/after-payment/payouts-component/2026-09-15.md"
tags: [adyen, marketplaces, platforms, ui-components, payout-reporting]
---

## Overview

The December 27, 2026 Adyen Marketplaces guide covers Platform Experience Payouts Overview and Payout Details. Users can review completed automatic payouts by balance account and UTC+0 period, defaulting to Last 30 days. Overview shows captured funds, aggregated adjustments and net payout. Details shows the breakdown and any remaining balance. The display alone does not confirm bank receipt (lines 29–40, 64–70, 95–120).

## Key takeaways

The platform needs Adyen for Platforms, Balance Platform Payout report generation and a Balance Platform API key with the Payouts Overview Component: View role. The report covers automatic payouts with a default settlement delay and excludes manual payouts, pass-through payouts and sales day payout T+0 (lines 52–58).

The server sends POST /sessions with three top-level fields. Set `allowOrigin` to the URL where the component appears (HTTPS on live), set `product` to `platform` and supply `policy` (lines 159–166). Live origins require HTTPS. Each policy.resources entry identifies the linked accountHolderId with type accountHolder. Include the view role in policy.roles. Pass the entire session object to the front end. Both components use onSessionCreate for retrieval and refresh. The environment defaults to test (lines 149–202, 262–264, 316–327).

Details opens in a modal by default. Separate Details requires core, the balance account ID and ISO payout date. From version 1.14.4, optional currencyCode distinguishes same-date payouts in different currencies (lines 277–296, 333, 365–401).

> [!warning] Contradiction
> Conflict persists in the separate Payout Details example. Its placeholder suggests a payout ID, while the parameter table defines id as the balance account ID and onRecordSelection supplies balanceAccountId (2026-09-15 lines 275–285, 378–395 and 2026-12-27 lines 277–288, 382–400). The historical summary also incorrectly describes Subresource Integrity as optional when embedding CDN assets. Both captures recommend npm and instruct integrators who embed the script and stylesheet to use integrity attributes with the corresponding version-specific hashes (2026-09-15 lines 204–244 and 2026-12-27 lines 206–246).
>
> On 2026-09-15, the selection example supplied the balance account ID and payout date, and the standalone example lacked a comma after id (lines 362–366, 371–396). On 2026-12-27, the standalone example fixes the comma and the guide documents currencyCode from library version 1.14.4 in onRecordSelection and as an optional Details parameter for currency-specific retrieval when one account has payouts in multiple currencies on the same date (lines 277–288, 365–370, 375–401). The default modal instructions still explicitly describe automatic passage of the balance account ID and date (2026-09-15 line 330 and 2026-12-27 line 333).
>
> The report exclusions and session request structure remain unchanged (2026-09-15 lines 50–56, 151–191 and 2026-12-27 lines 52–58, 153–193). The 2026-09-15 capture already marks the availableTranslations initialization field deprecated and warns against setting it, as does the 2026-12-27 capture (lines 259 and 261 respectively). Neither establishes an operation deprecation or its effective date.

## Related

- [[adyen]] · [[adyen-platform-components]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Marketplace-path Platform Experience guide covers embedding **Payouts Overview** and **Payout Details** reporting components in a platform user's portal. They display completed automatic-payout records, captured funds, adjustments, net payouts and remaining balance by balance account. The components read reporting data; they do not initiate a payout or independently establish that a beneficiary bank received funds. Feature guidance can vary by library version. [[adyen]] [[adyen-platform-components]]

### Key takeaways · 2026-09-15

- Prerequisites are an **Adyen for Platforms** integration, Balance Platform API key for the Session Authentication API, and Adyen-assigned **Payouts Overview Component: View** role on that credential. Configure generation of the Balance Platform Payout report; check applicable language, country/region and browser support. The report coverage described here is for **automatic payouts with a default settlement delay**; manual payouts, pass-through payouts and sales-day payout T+0 are excluded. See raw lines 36-56.
- **Payouts Overview** lists completed automatic payouts for a selected balance account and period, with captured funds, aggregated adjustments and net payout in that balance account's currency. **Payout Details** provides the breakdown and any remaining balance, embedded as a modal by default or mounted separately. The period filter is UTC+0 and defaults to Last 30 days. See raw lines 60-118.
- The raw calls net payout the final amount credited to the user's bank account (line 66), but a component display or completed label is **reporting UI**, not independent bank-statement or transfer-outcome proof. Keep captured funds, adjustment aggregation, net payout and bank receipt separate.
- The platform **server** creates a Session Authentication `POST /sessions` token with `allowOrigin`, `product: platform`, and `policy.resources` scoped to the relevant `accountHolderId`/`accountHolder` plus the Payouts Overview view role. On live, `allowOrigin` supports HTTPS only. The front end loads the library and uses `onSessionCreate` to retrieve and refresh the whole session object; the component's default environment is test unless set to live. See raw lines 147-197, 251-262 and 319-368.
- The Payout Details initializer takes a balance-account `id` and ISO `date`; `onRecordSelection` can pass balance account ID/date from overview for separate detail display. The standalone JavaScript sample omits a comma between its `id` and `date` properties (raw lines 362-366), so it is illustrative rather than copy-ready. Library selection, optional SRI when embedding CDN assets, customization and localization are version-specific implementation details in raw lines 199-818; `availableTranslations` is deprecated (raw line 259).

### Detail locators · 2026-09-15

- Opening and `## Requirements`, raw lines 15-56: purpose, version caveat, role/API/report setup and automatic-payout coverage limits.
- `## Payouts Overview component` and `## Payout Details component`, raw lines 60-118: account/currency grain, adjustments, remaining balance, modal/separate display, UTC+0 filters.
- `## 1. Create an authentication session from your server`, raw lines 147-197: server-side credential, role, scoped policy, product and origin.
- `## 2. Install component library` and `## 3. Initialize components`, raw lines 199-398: npm/CDN options, versioned SRI, callback, default test environment, per-component fields and sample syntax defect.
- Optional localization, appearance and data customization, raw lines 400-796; supported languages, raw lines 798-814.

### Related · 2026-09-15

- [[adyen-platform-components]] — owning Platform Experience component concept.
- [[adyen-platforms]] — Marketplace route within Adyen for Platforms.
- [[source-adyen-docs-platforms-components-overview-after-payment-payouts-component]] — separately pinned Platforms-path guide; its own raw governs its claims and locators.

## Raw Sources

- [[raw/adyen/docs/marketplaces/components-overview/after-payment/payouts-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/marketplaces/components-overview/after-payment/payouts-component/2026-09-15|Adyen Marketplace payout components guide, captured 2026-09-15]]

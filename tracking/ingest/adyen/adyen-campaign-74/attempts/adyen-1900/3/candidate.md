---
title: "Adyen for Platforms payout components"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/components-overview/after-payment/payouts-component"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/components-overview/after-payment/payouts-component/2026-12-27.md"
  - "adyen/docs/platforms/components-overview/after-payment/payouts-component/2026-09-15.md"
tags: [adyen, platforms, components, payout-reporting, dashboards]
---

## Overview

The 2026-12-27 Adyen for Platforms guide covers two Platform Experience reporting components. Payouts Overview lists completed automatic payouts by balance account and period, showing captured funds, aggregate adjustments and net payout. Payout Details breaks down a selected payout and shows any remaining balance. Neither view initiates payouts or independently confirms bank receipt (lines 29–40, 64–70, 118–120).

## Key takeaways

Configure Balance Platform Payout report generation and check language, region and browser support. The report covers automatic payouts with the default settlement delay and excludes manual, pass-through and sales day T+0 payouts (lines 52–58). Users with multiple balance accounts can switch accounts. The UTC+0 period defaults to the last 30 days (lines 95–114).

The platform server needs a Balance Platform API key with the Payouts Overview Component: View role. POST /sessions requires top-level allowOrigin, product and policy. Use the component’s origin URL (HTTPS required on live) and set product to platform. In policy.resources, specify the linked accountHolderId and type accountHolder. Include the View role in policy.roles. The client uses onSessionCreate to retrieve and refresh the session, receiving the entire session object (lines 53, 149–202, 264, 316–331).

Details opens as a modal by default. For a separate view, use the balance account ID and ISO payout date despite the conflicting payout ID placeholder. From library version 1.14.4, optional currencyCode distinguishes same-date payouts in different currencies (lines 277–294, 333, 365–401).

> [!warning] Contradiction
> Conflict over the separate Payout Details identifier persists. On 2026-09-15 the table and selection callback identified the balance account, while the linked-record example suggested a payout ID (lines 275–285, 371–395). On 2026-12-27 the table and callback still support passing balanceAccountId as id alongside the ISO payout date, despite the same misleading placeholder (lines 277–288, 375–400). December fixes September’s missing comma after id in the standalone example and adds optional currencyCode from library version 1.14.4 to selection and detail retrieval for multiple currencies on the same account and date (2026-09-15 lines 362–366, 378–395 and 2026-12-27 lines 277–288, 365–370, 382–400). The captures establish neither a release date nor how the component resolves ambiguity when currencyCode is omitted. December changes marketplace wording and setup links to Platforms while retaining the integration requirement, report exclusions and session scope. Both require three top-level POST /sessions properties, allowOrigin, product and policy. The component origin requires HTTPS on live, product is platform, and policy contains the account-holder resources and View role (2026-09-15 lines 50–56, 151–188 and 2026-12-27 lines 52–58, 153–190). Both direct CDN users to apply version-specific integrity hashes to the script and stylesheet. September already marked availableTranslations deprecated (2026-09-15 lines 227–244, 259 and 2026-12-27 lines 229–246, 261).

## Related

- [[adyen]] · [[adyen-platform-components]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen for Platforms guide explains how to embed Platform Experience **Payouts Overview** and **Payout Details** components in a platform user's portal. They display payout reporting for a balance account, including captured funds, aggregated adjustments and net payout, using the Balance Platform Payout Report. This is a reporting UI and authentication-session integration, not an API for initiating payouts or independent proof that a beneficiary bank received funds. The page warns that features vary by library version.

### Key takeaways · 2026-09-15

- The guide requires an Adyen for Platforms integration, Balance Platform API key for Session Authentication API, and Adyen-assigned **Payouts Overview Component: View** API credential role. The Balance Platform Payout Report must be generated; language, country/region and browser support must be checked. Its stated report limitation is automatic payouts with default settlement delay; manual payouts, pass-through payouts and sales-day payout T+0 are unsupported here. Component display cannot fill these report-coverage gaps.
- **Payouts Overview** lists automatic payouts for a selected balance account/time period, with captured funds, adjustments and net payout in that account's currency. **Payout Details** shows one payout's breakdown and remaining balance, embedded as a modal by default or initialized separately. The time-period filter uses UTC+0 and defaults to last 30 days. The raw calls net payout the final bank-credit amount, but a component value or completed label alone is not independent bank statement or transfer-outcome proof.
- A platform server requests Session Authentication API `/sessions` with `allowOrigin`, `product: platform`, and policy resources scoped to an `accountHolderId` plus the View role; live `allowOrigin` requires HTTPS. The client receives the complete session object via `onSessionCreate`, initializes the Platform Experience library and mounts the component. The page offers npm or versioned CDN script/CSS with SRI hashes. Session creation and rendering are access/display steps, not payout execution.
- For a separate Details view, the parameter table says `id` is the **balance account ID** and `date` is an ISO payout date; `onRecordSelection` returns `balanceAccountId` and `date`. A later example labels its `id` value `<SELECTED_PAYOUT_ID>`, contradicting that table/callback, and the earlier standalone Details code sample omits a comma after `id`. Do not copy those examples without resolving the identifier and syntax against the selected library version. The page deprecated `availableTranslations`; optional localization, appearance and custom-data controls remain version-sensitive.

### Detail locators · 2026-09-15

- Opening and `Requirements` — reporting-only component purpose, version caveat, Session Authentication role/key, payout-report scope and language/region/browser setup (raw lines 15–56).
- `Payouts Overview component` and `Payout Details component` — account/time filters, UTC+0 window, default last 30 days, amount display, modal or separate detail view (lines 60–118).
- `Create an authentication session from your server` — server `/sessions`, account-holder resource, role, product, origin/HTTPS and response object (lines 145–200).
- `Install component library` and `Initialize components` — npm/CDN-SRI options, deprecated translation setting, test/live environment, `onSessionCreate`, mount and identifier/date example conflict (lines 202–397).
- Optional localization, appearance and data customization, including callback return-shape and custom-field translation rules, plus supported locales (lines 398–818).

### Related · 2026-09-15

- Company: [[adyen]]
- Main concept: [[adyen-platform-components]]
- Platform context: [[adyen-platforms]]
- Related source: [[source-adyen-docs-platforms-reports-and-fees-payout-report]]

## Raw Sources

- [[raw/adyen/docs/platforms/components-overview/after-payment/payouts-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/components-overview/after-payment/payouts-component/2026-09-15|2026-09-15 Platforms payout components guide]]

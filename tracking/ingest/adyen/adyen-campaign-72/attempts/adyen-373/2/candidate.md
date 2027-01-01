---
title: "Adyen Issuing-path transaction components"
type: source
date_ingested: 2026-10-20
original_format: webpage
canonical_url: "https://docs.adyen.com/issuing/components-overview/after-payment/transactions-component"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/issuing/components-overview/after-payment/transactions-component/2026-12-27.md"
  - "adyen/docs/issuing/components-overview/after-payment/transactions-component/2026-09-15.md"
tags: [adyen, issuing, platforms, ui-components, transactions, refunds]
---

## Overview

The 2026-12-27 Issuing-path guide describes Platform Experience Transactions Overview and Transaction Details for a platform’s user portal. It requires Adyen for Platforms. Features may vary by library version. Adyen recommends the latest version and directs readers to check language, regional and browser support (lines 29–40, 52–58).

## Key takeaways

The platform server calls Session Authentication API POST /sessions with a Balance Platform API key. Set top-level product to platform and supply allowOrigin. Live requires HTTPS. Identify the linked account holder in policy.resources. Transactions Overview Component: View is required on the credential and in policy.roles. Pass the entire session object to the client and use onSessionCreate for retrieval and refresh. The example uses test, also the library default. availableTranslations is deprecated (lines 231–285, 344–347, 397–414).

Overview shows balances and period insights. Both tabs use the selected account’s time zone and default to the last 180 days. Type and exact PSP reference filters apply only to Transactions. Other active filters still constrain reference searches. CSV exports contain only the first 100 matches (lines 55–56, 64–78, 105–153).

Details opens in a modal by default or can appear separately. Summary and Timeline depend on available data. Refunds require additional permissions and payment-method support (lines 155–165, 179–192, 454–478).

> [!info] Documentation changes
> On 2026-09-15, the Transactions tab’s Type table explicitly mapped Capital to grant, repayment and capitalFundsCollection (lines 127–140). On 2026-12-27, the table proceeds from ATM to Correction and retains Other without explicitly mapping those three values (lines 129–141). The guide no longer documents a separate Capital filter. This omission establishes neither removal of underlying transaction support nor how the component classifies those values at runtime. The credential and regional support links changed from marketplace paths to Platforms paths, and the refund and origin instructions now refer to a platform instead of a marketplace (2026-09-15 lines 50–56, 182, 240–247 and 2026-12-27 lines 52–58, 183, 241–248). Both captures require Adyen for Platforms and retain the same session structure, refund permissions, payment-method conditions and 100-row CSV limit (2026-09-15 lines 50–54, 70, 180–191, 236–272 and 2026-12-27 lines 52–56, 72, 181–192, 237–273).

## Related

- [[adyen]] · [[adyen-platform-components]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Issuing-path page describes the Platform Experience Transactions Overview and Transaction Details components for a platform's user portal. Its own requirements specify an **Adyen for Platforms integration**, and its authentication session uses `product=platform`. It does not describe an Issuing card-transaction component or establish an Issuing-specific entitlement. The overview shows balance-account transactions, balances and insights; details can show transaction references, amounts, fees and refund information. Supported users can submit payment-refund requests through the components.

### Key takeaways · 2026-09-15

- A Balance Platform API credential needs Adyen-assigned **Transactions Overview Component: View** to create a server-side Session Authentication API `POST /sessions` session. Scope the policy to the account holder linked to the balance account, include the View role, set `product=platform`, and provide the allowed origin; live origins must use HTTPS. Pass the returned session object to the client initializer. The example endpoint is TEST.
- Refunds additionally require **Transactions Overview Component: Manage Refunds** on the API credential **and** in the session request. The component calls Adyen's API when a user requests a refund; full and partial refund support depends on the payment method. Multiple partial refunds are described only while their total does not exceed the original payment amount. The UI shows a status after the request is processed; this guide alone does not prove final refund settlement or shopper receipt.
- Transactions Overview filters a selected balance account by period (using that account's time zone), type, currency and exact PSP reference; other active filters still constrain a PSP-reference search. Insights show period net incoming minus outgoing and grouped totals. CSV export is CSV-only and contains the first 100 matching transactions, so it is not a complete ledger.
- Transaction Details is embedded as a modal by default or may be initialized separately. Its Summary and Timeline tabs appear when data is available. Optional localization, appearance and data customization are version-dependent; the guide directs readers to the component-libraries page for country/region and browser support. `availableTranslations` is deprecated.

### Detail locators · 2026-09-15

- `## Requirements`: Adyen for Platforms prerequisite, credential roles, CSV constraints and support cross-reference.
- `## Transactions Overview component`, `### Available filters`, `## Transaction Details component`: account and transaction views, timezone, default last-180-days period, filter values, conditional detail tabs.
- `## Processing refunds through components`: refund role, payment-method and partial-amount conditions, request and displayed status.
- `## 1. Create an authentication session from your server`, `## 2. Install component library in your front end`, `## 3. Initialize components`: scoped session policy, platform product, TEST example, client mounting and deprecated setting.
- `## 4. Optional: Localize components` through `## Supported languages`: optional UI controls and supported locale list.

### Related · 2026-09-15

- [[adyen]] — provider context.

- [[adyen-platform-components]] — main component-suite concept and parallel Platforms-path guide.
- [[adyen-platforms]] — required product integration.
- [[adyen-issuing]] — Issuing navigation context; this page's stated component requirement is Platforms.
- [[source-adyen-docs-platforms-components-overview-after-payment-transactions-component]] — parallel Platforms-path snapshot.

## Raw Sources

- [[raw/adyen/docs/issuing/components-overview/after-payment/transactions-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/issuing/components-overview/after-payment/transactions-component/2026-09-15|Issuing-path transaction components guide (fetched 2026-09-15)]]

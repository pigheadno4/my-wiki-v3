---
title: "Adyen Platforms Transactions components"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/components-overview/after-payment/transactions-component"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/components-overview/after-payment/transactions-component/2026-12-27.md"
  - "adyen/docs/platforms/components-overview/after-payment/transactions-component/2026-09-15.md"
tags: [adyen, platforms, ui-components, transactions, refunds]
---

## Overview

The December 27, 2026 Adyen for Platforms guide describes Platform Experience components for a user portal. Transactions Overview shows a balance account’s transactions, available and reserved balances, and incoming and outgoing totals. Transaction Details opens in a modal by default or on a separate page using the selected transaction ID. Features can vary by library version (lines 38–40, 64–78, 158–166, 455–479).

## Key takeaways

The platform needs a Balance Platform API key with Transactions Overview Component: View. Its server sends POST /sessions with top-level allowOrigin and product set to platform for the product field. Live origins require HTTPS. Under policy, resources identifies the linked account holder by accountHolderId and type accountHolder, and roles includes View. Pass the entire session response to the front end. The required onSessionCreate callback retrieves and refreshes the session (lines 52–54, 232–277, 345–348).

The time filter defaults to 180 days in the balance account’s time zone. Type and exact PSP reference apply only to Transactions. Other filters still constrain reference searches. CSV export covers the first 100 matches (lines 55–56, 72, 113–121, 129–154).

Refunds require Manage Refunds on both credential and session. Payment-method support governs full and partial refunds. Combined partial refunds cannot exceed the original payment. The components submit the user’s request automatically. A displayed status alone cannot establish shopper receipt (lines 182–193, 213).

> [!info] Documentation changes
> On 2026-09-15, the Platforms guide’s Transactions-only Type table had no separate Capital entry and included an Other category (lines 127–139). On 2026-12-27, it explicitly groups the Transfers API values grant, repayment and capitalFundsCollection under Capital and retains Other (lines 129–142). This documents a filter mapping. Neither capture establishes when runtime support began or how earlier versions displayed those records. Both captures describe column changes as optional display customization (2026-09-15 line 62, 2026-12-27 line 64). Both already mark the availableTranslations initialization field deprecated because locales load on demand from the CDN (2026-09-15 line 342, 2026-12-27 line 345). The session structure, CDN integrity instructions, refund conditions and CSV limit remain unchanged (2026-09-15 lines 53–54, 70, 179–190, 239–274, 310–327 and 2026-12-27 lines 55–56, 72, 182–193, 242–277, 313–330).

## Related

- [[adyen]] · [[adyen-platform-components]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 guide describes Transactions Overview and Transaction Details Platform Experience components for a platform's user portal. The overview lists and filters transactions for a selected balance account and period, shows balances and transaction insights, and exports CSV. Details opens by default as a modal or can be initialized on a separate page. A role-gated refund action can submit a refund request through Adyen's API. The page explains component integration and UI behavior, not a guarantee of final refund outcome or shopper receipt.

### Key takeaways · 2026-09-15

- Prerequisites are an Adyen for Platforms integration, Balance Platform API credential, and Adyen-assigned **Transactions Overview Component: View** role. **Transactions Overview Component: Manage Refunds** must be assigned to the credential and included in the authentication session to enable refunds. The server creates a Session Authentication API `POST /sessions` token for a specific `accountHolder` resource, with `product=platform`, allowed origin, and roles; the live origin must use HTTPS. The client initializes the library using the session response. The example URL is a test endpoint, not a live operation.
- Transactions Overview displays a balance-account transaction list, available and reserved balances, and Insights for a selected period and currency. Period Result is net incoming less outgoing; incoming/outgoing totals are grouped by transaction type. Filters include balance account, time period (in the balance account's timezone; default last 180 days), transaction type, currency, and exact PSP reference. A PSP-reference search is still subject to the other active filters.
- CSV export is limited to the first 100 matching transactions and CSV format. It is a filtered UI export, not a complete ledger or a reconciliation result. Transaction Details shows summary, references and associated refunds, and a timeline when available; user-defined display fields may be added.
- When a user confirms a supported full or partial refund, the components call Adyen's API to process the request and then show a refund status message and label. Payment-method support controls availability. Multiple partial refunds are described as possible while their total does not exceed the original payment amount. A submitted request or displayed status must not be treated as proof of final settlement or shopper receipt; use refund-specific evidence for that lifecycle.
- Available guidance and features depend on library version. Localization, appearance, and data customization are optional, and the guide lists 11 supported languages. The broader component-suite guide supplies country/region and browser boundaries. The `availableTranslations` property is deprecated; current locale files are fetched from CDN.

### Detail locators · 2026-09-15

- `## Requirements`: integration, credential roles, CSV limits, country/browser cross-reference.
- `## Transactions Overview component` and `## Transaction Details component`: displayed data, filters, export, insights, detail tabs.
- `## Processing refunds through components`: role, user action, API request, partial-refund condition, status display.
- `## 1. Create an authentication session from your server`: account-holder scoped session, roles, product, origin, test example.
- `## Supported languages`: language list.

### Related · 2026-09-15

- [[adyen-platform-components]] — main component-suite concept.
- [[adyen-platforms]] — parent Platforms context.
- [[adyen]] — provider profile.

## Raw Sources

- [[raw/adyen/docs/platforms/components-overview/after-payment/transactions-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/components-overview/after-payment/transactions-component/2026-09-15|Adyen Transactions components guide (fetched 2026-09-15)]]

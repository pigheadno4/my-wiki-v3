---
title: "Connect Capital Financing Promotion Component"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/supported-embedded-components/capital-financing-promotion"
raw_files:
  - "stripe-connect-supported-embedded-components-capital-financing-promotion-2026-11-07.md"
tags: [stripe, connect, capital, embedded-components, private-preview]
---

## November 2026 Connect Capital financing promotion component

The November 7, 2026 [[stripe|Stripe]] Capital promotion component shows educational and promotional content and opens an application where eligible connected accounts can select an amount and terms, review the contract and submit. The capture lists display in the US, GB, FR, DE, AU and CA, and requires automatic offers and submitting the integration for review before activation. Its preview/demo note gives a separate production example of Custom accounts without Stripe Dashboard access requiring no user authentication. The smaller promo tile and the standalone application are separate components. [Raw lines 5–26.](../../raw/stripe-connect-supported-embedded-components-capital-financing-promotion-2026-11-07.md#L5-L26)

### Account Session and client options

Use beta server SDKs and preview Connect.js libraries. The connected Account Session fixture enables `capital_financing_promotion` with `Stripe-Version: 2026-10-28.preview; embedded_connect_beta=v2;`. Mount `capital-financing-promotion`. The guide lists full and banner layouts and a callback with `productType` of `standard`, `refill` or `none`. The JavaScript table defaults the How Capital works URL to `/capital/how-capital-for-platforms-works`; the React table uses `/capital/how-stripe-capital-works`. The privacy and eligibility links are also configurable. [Raw lines 24–110.](../../raw/stripe-connect-supported-embedded-components-capital-financing-promotion-2026-11-07.md#L24-L110)

### Offer display and custom dialog

With no active financing, the component can show general program education. An eligible active offer shows details and an entry to start the application. During review or after submission, the component displays an empty screen. Use the separate financing component for the application status tracker. For active financing without a refill, the promotion returns null. With a refill, it renders as an active offer. [Raw lines 116–124.](../../raw/stripe-connect-supported-embedded-components-capital-financing-promotion-2026-11-07.md#L116-L124)

For a platform-owned dialog, enable both `capital_financing_promotion` and `capital_financing_application` in the Account Session. Set `disableNestedCapitalFinancingApplication=true` and use `onAdvanceToCapitalFinancingApplication` to open the dialog with the standalone application. With nesting disabled, attach submission and step callbacks to that separately rendered application component. Steps can repeat or appear in any order and names can change without notice. Use step callbacks for analytics only. A submission callback does not establish financing approval or disbursement. [Raw lines 126–177](../../raw/stripe-connect-supported-embedded-components-capital-financing-promotion-2026-11-07.md#L126-L177) and [206–212.](../../raw/stripe-connect-supported-embedded-components-capital-financing-promotion-2026-11-07.md#L206-L212)

### Live review

Stripe and its financial partners must review and approve customer-facing Capital content before live use. The guide describes creating a sandbox offer in `delivered` status, previewing the application in the platform UI and submitting a capture of that UI. It provides no actual approval or live deployment result. [Raw lines 214–224.](../../raw/stripe-connect-supported-embedded-components-capital-financing-promotion-2026-11-07.md#L214-L224)

## Related Pages

- [[stripe-capital#Integration modes|Capital integration modes]]
- [[source-stripe-capital-embedded-component-integration#Account Session and frontend setup|Capital embedded component setup]]
- [[source-stripe-capital-embedded-component-integration#November 2026 Connect Capital financing application component|Standalone Capital application]]
- [[source-stripe-capital-embedded-component-integration#November 2026 Connect Capital financing component|Capital financing status and activity]]
- [[source-stripe-capital-promotional-tile|Smaller Capital promotional tile]]

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-capital-financing-promotion-2026-11-07|November 7, 2026 Connect embedded Capital promotion component guide]]

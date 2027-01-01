---
title: "Adyen in-person account structure and store creation"
type: source
date_ingested: 2026-10-13
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/design-your-integration/determine-account-structure"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/design-your-integration/determine-account-structure/2026-12-27.md"
  - "adyen/docs/point-of-sale/design-your-integration/determine-account-structure/2026-09-15.md"
tags: [adyen, point-of-sale, account-structure, merchant-accounts, stores, settlement]
---

## Overview

The 2026-12-27 Adyen guide covers point-of-sale account design and Customer Area store administration. A company can have multiple merchant accounts, each with separate payouts even when grouped. Stores represent physical locations. To process payments, assign each terminal to a store or merchant account where it is used. Each country or region needs at least one merchant account (lines 19–44).

## Key takeaways

Involve Finance when choosing between separate store payouts and shared merchant accounts. Merchant account users can access all stores underneath. The settlement table compares per-store accounts with country, region or brand accounts, which show one transfer per settlement currency and may require extra cost allocation (lines 46–85).

Customer Area users need the Merchant POS Terminal Management Admin role to create, edit or close stores. Wait for merchant account readiness confirmation before adding stores underneath it. Create stores individually or upload up to 100 per CSV. Existing store details can be edited under Devices > Stores (lines 31–32, 96–177).

Before permanent closure, stop terminal use and verify every terminal reports zero unsent batches. Unsent store-and-forward payments are lost on closure. Terminals return to inventory and require reassignment and boarding for use elsewhere. Reports and past data remain available (lines 179–207).

> [!warning] Contradiction
> Conflict in the documented Customer Area route for requesting merchant accounts. The 2026-09-15 guide says Account > Merchant accounts (lines 87–89), while the 2026-12-27 guide says Settings > Merchant accounts (lines 91–93). The test versus live choice and sales-channel rule remain the same (September lines 90–92, December lines 94–96).
>
> The 2026-09-15 guide covered any Adyen in-person integration or solution and specified the Customer Area admin role for creation (lines 27–28). The 2026-12-27 guide specifies a point-of-sale integration and extends the documented role requirement to editing and closing stores (lines 31–32). It adds editing and permanent closure procedures, including checks for unsent payments (lines 162–207). September ended its store instructions after creation (lines 154–160). This does not establish when those capabilities became available or that other integrations lost eligibility.
>
> The 2026-10-13 wiki summary of the September capture overstated the settlement table’s scope by applying its per-currency transfer description to the entire recommendation, including accounts per legal entity (wiki line 19). Both guides recommend legal entity, country/region or brand accounts for many stores, but the table specifies one transfer per settlement currency only in the country/region or brand column (2026-09-15 lines 62, 70–76 and 2026-12-27 lines 66, 74–80). Scheme fees, interchange and markup remain transaction-level information with more limited summary reporting. The regional payment-method defaults and optional selection of listed methods during creation are unchanged (September lines 110–119, 137–146 and December lines 114–123, 141–150).

## Related

- [[adyen]] · [[adyen-pos-store-management]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Docs guide applies to any Adyen in-person payment integration or solution. It explains how a company account, merchant accounts, and stores relate, how merchant-account choices affect payout, reporting, access, and cost allocation, and how to request merchant accounts and create stores in Customer Area. These account and store choices are distinct from Terminal API message behavior.

### Key takeaways · 2026-09-15

- The company level represents the core business; one or more merchant accounts below it receive funds and reconciliation reports; one or more stores under a merchant represent physical locations and have store IDs. Account groups do not combine payouts: Adyen says each merchant account still receives a separate payout. A terminal must be assigned to a store or merchant account in the same location where it is used, so the guide calls for at least one merchant account per country/region.
- Account structure affects bank settlement, reconciliation, Customer Area access, and who sees store data. Adyen presents a merchant account per store or business unit as a common setup, and recommends merchant accounts per legal entity, country/region, or brand with store IDs underneath for many locations. These are business trade-offs, not one required architecture. In the comparison table, the latter option shows one bank transfer per settlement currency and fees reported at the merchant-account level; per-store allocation can need additional finance processes. Involve Finance when deciding.
- To create stores in Customer Area, the user needs the Merchant POS Terminal Management Admin role. Where stores are used under a merchant account, wait for confirmation that the merchant account is ready. Customer Area supports one-by-one creation or a CSV upload of up to 100 stores at once; the form presents default payment methods for the country/region and lets the user select listed additional methods. The page links a separate API store-management route without specifying its request behavior.

### Detail locators · 2026-09-15

- Integration scope, Customer Area role, three levels, payout grouping, and same-location terminal assignment: `## Requirements` and `## Account levels`, raw lines 21–40.
- Merchant-versus-store trade-offs, settlement currency, fees, reporting, access, and the guide's recommendations: `## 1. Determine account structure` and `### Account structure and settlement`, raw lines 42–81.
- Merchant-account request and test/live Customer Area choice: `## 2. Get merchant accounts`, raw lines 83–92. Store confirmation prerequisite, one-by-one flow, payment-method selection, and CSV cap: `## 3. Create stores`, raw lines 94–156.

### Related · 2026-09-15

- [[adyen]] — provider context.
- [[adyen-pos-store-management]] — account and store ownership; Management API automation is a separate linked guide.
- [[adyen-terminal-api]] — terminal messaging boundary; this account-structure guide covers any in-person solution.
- [[source-adyen-docs-point-of-sale-design-your-integration-determine-account-structure-automate-store-management]] — separate Management API store administration guide.
- [Configure features](https://docs.adyen.com/point-of-sale/design-your-integration/determine-account-structure/configure-features) — next-step navigation, not evidence read for this entry.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/design-your-integration/determine-account-structure/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/design-your-integration/determine-account-structure/2026-09-15|Adyen Docs: Set up your account for in-person payments (2026-09-15 snapshot)]]

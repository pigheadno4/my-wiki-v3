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

The 2026-12-27 Adyen guide covers point-of-sale account design and Customer Area store administration. Merchant accounts under a company receive separate payouts even when grouped. Stores represent physical locations. Assign each terminal to a store or merchant account where it is used. Each country or region needs at least one merchant account (lines 19–44).

## Key takeaways

Involve Finance in settlement and reporting decisions. Merchant account users can access all stores underneath. The table shows one transfer per settlement currency for country/region or brand accounts with stores underneath. Allocating costs to individual stores can require additional work (lines 46–85).

Customer Area users need the Merchant POS Terminal Management Admin role to create, edit or close stores. Await merchant account readiness confirmation before adding stores underneath. Under Devices > Stores, create stores individually or upload up to 100 at once by CSV. Edit existing store details and save changes (lines 31–32, 96–177).

Before irreversible closure, stop terminal use and verify each terminal’s diagnosis response shows unconfirmedBatchCount of zero. For positive counts, check connectivity to Adyen and repeat until zero. Closure loses unsent store-and-forward payments and prevents initiating payments or refunds on the store’s terminals. Terminals return unassigned to inventory. Reassign and board them again for use in another store. Reports stay available and past data is not deleted (lines 179–207).

> [!warning] Contradiction
> Conflict in the documented Customer Area route for requesting merchant accounts. The 2026-09-15 guide directs users to Account > Merchant accounts (lines 87–89). The 2026-12-27 guide directs them to Settings > Merchant accounts (lines 91–93). Both retain the test-environment choice, the sales-channel rule and email confirmation of merchant account readiness (2026-09-15 lines 90–92, 2026-12-27 lines 94–96).
>
> The 2026-09-15 guide covered any Adyen in-person payment integration or solution and specified the Merchant POS Terminal Management Admin role for Customer Area store creation (lines 27–28). The 2026-12-27 guide specifies a point-of-sale integration and explicitly requires that role for creation, editing and closure (lines 31–32). September’s store instructions ended after creation (lines 154–158). December adds Customer Area editing and permanent closure, including checks on every terminal to prevent loss of unsent store-and-forward payments (lines 162–207). These changes do not establish a launch date or loss of eligibility for other integrations.
>
> The 2026-10-13 wiki summary overstated the settlement table’s scope by extending the per-currency transfer rule to the full recommendation, including legal-entity accounts (wiki line 19). Both captures recommend accounts per legal entity, country/region or brand for many locations. Both tables specify one bank transfer per settlement currency only in the country/region or brand column. Neither establishes that rule for legal-entity accounts generally. Scheme fees, interchange and markup remain transaction-level information with more limited summary reporting (2026-09-15 lines 50–55, 62, 70–76, 2026-12-27 lines 54–59, 66, 74–80).
>
> Both Customer Area creation paths retain regional payment-method defaults and optional selection of listed additional methods. Unlisted methods have separate guidance. The CSV limit remains 100 stores at once (2026-09-15 lines 110–119, 137–156, 2026-12-27 lines 114–123, 141–160).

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

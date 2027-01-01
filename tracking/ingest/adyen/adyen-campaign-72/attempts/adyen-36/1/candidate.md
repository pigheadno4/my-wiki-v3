---
title: "Adyen view your balances"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/account/view-your-balances"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/account/view-your-balances/2026-12-27.md"
  - "adyen/docs/account/view-your-balances/2026-09-15.md"
tags: [adyen, account-balances, balance-control-api, customer-area, reconciliation]
---

## Overview

Adyen’s December 27 guide covers merchant and company balance views in Customer Area and the Balance Control API for online or point-of-sale integrations. Merchant accounts hold the funds. The company overview sums available balances across merchants in the selected currency (lines 21–35, 66–73).

## Key takeaways

Customer Area users need Merchant financial or Manage key financial tasks. Select the company account, open Balances > Company balances overview and choose a currency. For a merchant account, open Balances > Balances overview. Only Customer Area provides the merchant activity log (lines 31–35, 66–73, 216–227).

Available funds combine unsettled pending funds, the next payout, reserve and any negative refund allowance Adyen permits. Reserve covers operating expenses when pending and next payout balances fall short. Adyen separately withholds the deposit against processing losses and liabilities. The overview does not confirm bank receipt (lines 45–60).

API credentials need Balance control API - Balances management. Both GET requests require the corresponding account code and a three-character ISO currency query. The company route uses /balanceOverview/companies/{companyAccountCode}/balances and returns merchantBalancesOverview entries. The merchant route uses /balanceOverview/merchants/{merchantAccountCode}/balances. The company USD example also shows EUR, GBP and AUD, leaving currency filtering unclear from the example alone (lines 32, 88–93, 103–123, 133–198, 233–238, 248–268).

> [!warning] Contradiction
> Conflict between the documented merchant routes. On 2026-09-15, the merchant GET instruction and v2 test example used /companies/ with a merchant code, and the merchantAccount response example showed YOUR_COMPANY_ACCOUNT (lines 231–236, 246–252, 274–278). On 2026-12-27, both use /merchants/ and the response shows YOUR_MERCHANT_ACCOUNT (lines 233–238, 248–256, 278–284). This resolves the earlier merchant identity mismatch in the guide. The company Customer Area path changed from Balances > Balances overview to Balances > Company balances overview, while the merchant path stayed Balances > Balances overview (2026-09-15 lines 64–71, 214–225 and 2026-12-27 lines 66–73, 216–227). Roles, the activity-log restriction, balance definitions, company GET route and required currency query remain unchanged. Both company USD examples include other currencies (2026-09-15 lines 29–33, 43–58, 86–91, 101–112, 131–196 and 2026-12-27 lines 31–35, 45–60, 88–93, 103–114, 133–198). The revisions do not establish a live API migration date or production filtering behavior.

## Related

- [[adyen]] · [[adyen-account-structure]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen account guide (last-modified metadata 2026-09-15; captured 2026-09-15) shows how to view merchant-account balances and a company-level sum by currency in Customer Area or with the Balance Control API. It defines displayed components and access requirements; a balance overview is not a bank receipt, a guarantee that every component can be paid out, or a transaction-level reconciliation record. See [[adyen-account-structure]] for the account hierarchy and [[adyen]] for provider context.

### Key takeaways · 2026-09-15

- Merchant-account balances hold business funds. The company view aggregates balances from its merchant accounts **in the selected currency**; merchant and company views are available in Customer Area or via Balance Control API. The page supports online or POS integrations. Customer Area requires `Merchant financial` or `Manage key financial tasks`; API access requires `Balance control API - Balances management`. Only Customer Area supports the merchant-account activity log. [Raw lines 17–33, 35–37, 60–82]
- `Available funds`/`availableFund` is defined here as pending balance + next payout amount + reserve + applicable negative refund allowance. **Pending** is not yet settled; **next payout/payable** is the amount slated for the next bank payout; **reserve** covers refunds, payouts, chargebacks and other operating expenses; the negative refund allowance, if Adyen permits it, adds refund-covering capacity. These labels therefore do not all mean immediately withdrawable cash or completed bank credit. [Raw lines 41–57, 75–82]
- `Deposit` is separately shown as the amount Adyen withholds to cover potential payment-processing losses and liabilities. It is not identified as the next payout amount or part of the stated available-funds sum. [Raw lines 53–58, 204–208, 255–264]
- Company API view uses `GET /balanceOverview/companies/{companyAccountCode}/balances` and a required three-character `currency` query, returning a `merchantBalancesOverview` array per merchant. Merchant API view separately describes required `merchantAccountCode` and currency, but its printed path uses `/companies/{merchantAccountCode}/balances`, and its example response labels `merchantAccount` as `YOUR_COMPANY_ACCOUNT`. The company USD example also includes EUR/GBP/AUD entries. Treat these as unresolved example/path inconsistencies; verify the live endpoint/schema before implementing. [Raw lines 84–121, 129–196, 227–300]

### Detail locators · 2026-09-15

- Scope, roles and Customer Area activity-log limit: raw lines 19–33. Company view components and currency selection: raw lines 35–82. Company Balance Control API parameters and illustrative response: raw lines 84–196.
- Merchant Customer Area tabs and activity/deposit views: raw lines 198–225. Merchant Balance Control API path/table and example: raw lines 227–300.
- The guide has no as-of timestamp rule for a displayed amount, bank posting confirmation, payout execution state, or reconciliation proof for a specific payment. Use account payout/reconciliation sources and actual bank evidence for those questions.

### Related · 2026-09-15

- [[adyen-account-structure]]
- [[adyen]]
- [[source-adyen-docs-account-payments-lifecycle]]

## Raw Sources

- [[raw/adyen/docs/account/view-your-balances/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/account/view-your-balances/2026-09-15|Adyen view your balances, 2026-09-15 snapshot]]

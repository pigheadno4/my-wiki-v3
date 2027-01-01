---
title: "Adyen Marketplace account structure and example funds flow"
type: source
date_ingested: 2026-10-20
original_format: webpage
canonical_url: "https://docs.adyen.com/marketplaces/account-structure-resources/marketplace-structure"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/marketplaces/account-structure-resources/marketplace-structure/2026-12-27.md"
  - "adyen/docs/marketplaces/account-structure-resources/marketplace-structure/2026-09-15.md"
tags: [adyen, marketplaces, platforms, account-structure, funds-flow]
---

## Overview

The 2026-12-27 Adyen guide describes a marketplace that processes online payments on behalf of its users. Customers recognize the marketplace as the business they deal with. The marketplace must have a balance platform and a merchant account in each region where it is registered and wishes to acquire payments (lines 19–23).

## Key takeaways

In the example, users operate in NL, DE and US. The marketplace has one company account, one merchant account and one balance platform per acquiring region (EU and US), a liable account holder and a liable balance account for marketplace funds. It has a legal entity in each acquiring region for KYC checks (lines 25–45).

Each user has at least one account holder defining payment processing capabilities and a legal entity for KYC in each operating country. Each account holder has at least one balance account with a defined base currency. Each balance account has a verified bank account as its payout instrument (lines 47–55).

A Netherlands customer's payment is processed in the OnlineMarketplace_EU merchant account. Funds settle in balance accounts on the identically named EU balance platform and remain in the user's balance accounts until the marketplace pays out to the account holder's verified bank account (lines 65–70).

> [!info] Documentation changes
> On 2026-09-15, the guide required a global marketplace with multiregional sellers who could transfer funds to each other to use a single balance platform across all acquiring regions and prohibited it from offering users additional financial products (lines 25–28). On 2026-12-27, the guide goes directly from the unchanged regional account requirement to the example (lines 23–25, compared with 2026-09-15 lines 23–30). The omission does not establish that either restriction was lifted. Neither example says its sellers can transfer funds to each other. The example changed from three NL, DE and US merchant accounts with Netherlands payments processed in OnlineMarketplace_NL (2026-09-15 lines 30–47 and 71–73) to two EU and US merchant accounts with Netherlands payments processed in OnlineMarketplace_EU (2026-12-27 lines 25–41 and 65–67). Both examples retain two regional balance platforms, the same liable and user resources, EU settlement, retention in user balance accounts and marketplace payout to the account holder's verified bank account (2026-09-15 lines 44–61 and 74–76, 2026-12-27 lines 38–55 and 68–70).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Marketplaces guide describes the account/resources structure for a branded **online-payment marketplace**. Customers recognize the marketplace brand while the marketplace processes payments on behalf of users. It separates marketplace-owned company/merchant/balance-platform/liable/legal-entity resources from user account-holder/balance-account/transfer-instrument/legal-entity resources, then gives an NL-to-EU payment and payout example. The example does not establish the legal seller, merchant of record or fund ownership for a particular transaction. [[adyen]] [[adyen-platforms]]

### Key takeaways · 2026-09-15

- The page states that a marketplace needs a balance platform and merchant account in each region where it is registered and wishes to acquire payments. A separate **conditional** rule says a global marketplace with multiregional sellers who can transfer funds to each other must use a single balance platform across acquiring regions and cannot offer additional financial products to users (raw lines 19–28).
- Its illustrated Online Marketplace operates in EU and US acquiring regions and NL, DE and US countries/areas. It lists one company account, three merchant accounts by country/region, two balance platforms by acquiring region, a liable account holder and liable balance account for marketplace funds, and a marketplace legal entity in each acquiring region for KYC information (raw lines 30–51). The two-platform example is not stated to have the cross-region seller-transfer condition, so it should not override the separate single-platform rule (raw lines 25–30, 44–47).
- For each user, the example lists at least one account holder per operating country to define payment-processing capabilities; at least one balance account with base currency per account holder for user funds; a transfer instrument described as a verified bank account for payout from each balance account; and a legal entity in each operating country for KYC information. These are different resources and roles, not interchangeable names for one account (raw lines 53–61).
- In the Netherlands payment example, the customer's payment is processed in `OnlineMarketplace_NL` merchant account, settled in balance accounts of `OnlineMarketplace_EU` balance platform, retained in user balance accounts until payout, then paid to the account holder's transfer instrument. This is the documented example flow, not evidence of an actual authorization, settlement, payout or bank receipt (raw lines 69–76).

### Detail locators · 2026-09-15

- Marketplace online-payment model and conditional regional structure: raw lines 17–28. Example geography and marketplace resource hierarchy: lines 30–51.
- User account-holder, balance-account, transfer-instrument and legal-entity mapping: lines 53–61. Diagram link: lines 63–67. NL merchant-account to EU balance-platform to user balance-account to bank payout example: lines 69–76.

### Related · 2026-09-15

- [[adyen]] — provider.
- [[adyen-platforms]] — modern Platforms model and Marketplace route.
- [[source-adyen-docs-marketplaces]] — marketplace overview.
- [[source-adyen-docs-marketplaces-manage-balance-accounts]] — separate balance-account operations guide.
- [[adyen-classic-platforms]] — distinct legacy integration.

## Raw Sources

- [[raw/adyen/docs/marketplaces/account-structure-resources/marketplace-structure/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/marketplaces/account-structure-resources/marketplace-structure/2026-09-15|Marketplace account structure — 2026-09-15 snapshot]]

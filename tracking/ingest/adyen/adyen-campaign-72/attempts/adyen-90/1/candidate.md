---
title: "Adyen Business Accounts transfer routes"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/business-accounts/send-funds/transfer-routes"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/business-accounts/send-funds/transfer-routes/2026-12-27.md"
  - "adyen/docs/business-accounts/send-funds/transfer-routes/2026-09-15.md"
tags: [adyen, business-accounts, transfer-routes, bank-transfers]
---

## Overview

Adyen recommends calculating transfer routes before sending funds to a new third-party bank recipient because banks or regulators can restrict priorities and amounts. The platform needs an Adyen for Platforms integration supporting Business Accounts and a Configuration API credential with the Balance Platform BCL role. Route calculation does not initiate a transfer or establish bank receipt (2026-12-27, lines 21–36).

## Key takeaways

Call POST /transferRoutes/calculate with balancePlatform, a three-character ISO currency code and category set to bank. For a country or region, supply the counterparty’s two-character ISO country code. For a specific counterparty, supply bank account or transfer instrument details. The source balanceAccountId is required when counterparty contains transferInstrumentId. Both request tables leave priorities optional (2026-12-27, lines 38–50 and 423–436).

Check each returned transferRoutes entry for currency, priority and requirements. Counterparty results also identify the counterparty’s country. Requirements can cover amounts, address fields, account identification and payment instruments. The USD country example requests regular, crossBorder and wire for NL but also shows internal in the response. The EUR counterparty example shows instant and wire. These TEST examples establish neither live coverage nor a rule for filtering priorities (2026-12-27, lines 59–74, 327–421, 445–466 and 810–884).

> [!info] Documentation changes
> The 2026-09-15 country example requested and returned regular, crossBorder and wire for NL in USD. Regular and wire had empty requirements. The crossBorder address description mentioned country, street and city, but requiredAddressFields listed only STREET and CITY (lines 57–71 and 301–357). On 2026-12-27 the same request accompanies a response that also shows internal. Regular, wire and internal show BankAccount requirements with issuingCountryCodes containing US and onlyForCrossBalancePlatform set to the string "true". The crossBorder address description and array now agree on line1, city and country (lines 59–73 and 327–421). For country crossBorder and counterparty instant and wire, the examples replace issuingCountryCode set to NL with issuingCountryCodes listing NL, DE and FR and add onlyForCrossBalancePlatform as the string "false". The illustrated amount bounds and account identification types remain unchanged (2026-09-15, lines 319–347 and 716–780, compared with 2026-12-27, lines 354–388 and 810–884). SDK examples also move from individual version labels to ranges and revise client setup and calls, including asynchronous .NET response handling in both variants (2026-09-15, lines 131–163 and 485–532, compared with 2026-12-27, lines 140–189 and 556–620). The prerequisites, request parameters and response guidance remain unchanged. The examples alone establish no production schema migration, new priority entitlement or filtering rule.

## Related

- [[adyen]] · [[adyen-business-accounts]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Business Accounts route-calculation guide (last modified 2023-03-13; captured 2026-09-15) describes a pre-transfer check for sending funds to a third-party bank account. Banks or regulators can constrain priorities or amounts, so Adyen recommends calculating routes for a new recipient before requesting a transfer. The result lists routes and conditions for the supplied query; it is not a transfer request, live eligibility guarantee or proof of beneficiary-bank receipt. See [[adyen]] and [[adyen-business-accounts]].

### Key takeaways · 2026-09-15

- The stated integration prerequisite is Adyen for Platforms with Business Accounts support. The Configuration API credential needs **Balance Platform BCL role**. These are documented requirements, not evidence that a particular credential is enabled.
- Call `POST /transferRoutes/calculate` with `balancePlatform`, `currency` and `category: bank`. In **country/region mode**, supply the counterparty's two-character country code. In **counterparty mode**, supply recipient bank-account details or a transfer instrument; `balanceAccountId` is conditionally required when `counterparty` contains `transferInstrumentId`. The request tables mark `priorities` optional.
- The `transferRoutes` response identifies supported currency and priority plus requirements for each returned route; the counterparty variant also identifies country. Example requirements cover amount minimum/maximum, address fields, bank-account identification type and payment-instrument type/issuing country. These must be evaluated for the actual returned route.
- The TEST examples use USD for an NL country query with `regular`, `crossBorder` and `wire` routes, and EUR for a named NL counterparty query with `instant` and `wire` routes. Those example combinations and numeric limits are not a current country/currency coverage table. The parent send-funds guide separately uses both cross-border and wire wording for cross-border requests; this route example alone does not resolve which priority to submit for a live transfer.

### Detail locators · 2026-09-15

- Purpose, bank/regulator constraints, recommendation and credential/integration requirements: pinned raw lines 15–30.
- Country/region request field table, including optional priorities: raw lines 36–50; TEST requests and SDK versions: lines 52–299; response and sample conditions: lines 301–357.
- Counterparty request table and conditional `balanceAccountId`: raw lines 359–374; TEST requests and SDK versions: lines 376–714; response and sample conditions: lines 716–780.
- The parent [[source-adyen-docs-business-accounts-send-funds]] contains historical destination and priority tables, with separate cross-border/wire wording and timing conflicts. Use a route response and current provider guidance for a concrete transfer; neither historical example proves availability now.

### Related · 2026-09-15

- [[adyen-business-accounts]] — Business Accounts product and account context.
- [[source-adyen-docs-business-accounts-send-funds-make-transfer-request]] — separate third-party bank transfer request flow.
- [[source-adyen-docs-platforms-custom-payouts-transfer-routes]] — similar Configuration API route calculation under the distinct Platforms custom-payout scope.

## Raw Sources

- [[raw/adyen/docs/business-accounts/send-funds/transfer-routes/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/business-accounts/send-funds/transfer-routes/2026-09-15|Adyen Docs: Business Accounts transfer routes (2026-09-15 snapshot)]]

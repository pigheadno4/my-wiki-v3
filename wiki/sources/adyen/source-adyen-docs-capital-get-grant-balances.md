---
title: "Adyen Capital grant and grant-account details"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/capital/get-grant-balances"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/capital/get-grant-balances/2026-12-27.md"
  - "adyen/docs/capital/get-grant-balances/2026-09-15.md"
tags: [adyen, capital, platforms, grants, balances, reporting]
---

## Overview

The 2026-12-27 Adyen Capital guide describes how platforms can display grant details and track repayment progress. A configured grant can be read before payout, including in Reviewing while the user still needs to accept the Terms of Service (lines 21–26, 34–39).

## Key takeaways

The platform needs a Capital-enabled Adyen for Platforms integration, a Balance Platform API key with both Capital Configuration and Capital Grant Initiation roles, compliance preparation and at least one configured grant. The user must have selected a capital offer (lines 34–39).

GET /grants filters by the receiving counterpartyAccountHolderId query parameter. GET /grants/{grantId} reads one grant. Both describe balances, status and renewal. renewal.minimumAmount appears only when renewal.eligible is true. renewsGrantId appears only for a configured renewal of a prior grant (lines 45–71, 126–151).

Only platforms in the merchant cash advance pilot can use the SignTermsOfService action. Its termsOfService.type identifies adyenCapital for business loans or adyenCapitalCashAdvance for merchant cash advances. After user acceptance, resolved is true and termsOfService.acceptanceReference holds Adyen’s reference (lines 71, 151, 178–190).

GET /grantAccounts/{id} reads aggregate balances and maximum total grant limits. The route and test example put the grant-account ID in the path despite the prose calling it a query parameter (lines 196–218).

> [!warning] Contradiction
> Conflict between the 2026-09-15 prerequisites (lines 32–38) and the 2026-12-27 prerequisites (lines 34–39). September required signed Terms of Service and at least one disbursed grant. December requires at least one configured grant and explicitly permits reading a Reviewing grant before acceptance or payout. Both retain integration, credential roles, compliance preparation and user offer selection. December omits September’s supported-country row, which does not establish expanded availability. Both retain the three GET routes and conditional renewal fields (2026-09-15 lines 44–69, 124–148, 181–203, 2026-12-27 lines 45–71, 126–151, 196–218). December adds status.actions to both grant tables and limits SignTermsOfService to merchant cash advance pilot platforms. September’s single-grant status string differed from the list’s status object (2026-09-15 lines 84–86, 174–175). December’s single-grant example now uses status.code and shows a resolved action, while the list examples show codes without actions (2026-12-27 lines 86–88, 107–109, 178–190). Both captures retain opposing renewal references across examples and conflicting grant-account parameter instructions (2026-09-15 lines 98–114, 154–175, 185–190, 2026-12-27 lines 100–116, 157–178, 200–205). The examples cannot establish a coherent grant history or a live balance.

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Capital guide (last modified 2022-10-26, captured 2026-09-15) describes API reads for grant details after a grant has been created: list grants for an account holder, retrieve one grant, and retrieve the grant account that tracks platform grant balances and limits. The returned balance, renewal and status fields support display and repayment monitoring, but a dated documentation example is not a live debt amount, funding event, repayment completion or bank receipt.

### Key takeaways · 2026-09-15

- The stated prerequisites are a Capital-supporting Adyen for Platforms integration, Balance Platform API credentials with Capital Configuration and Grant Initiation roles, a user in a supported Capital country/region, Capital compliance preparation, a selected offer and signed ToS, and at least one disbursed grant. These are the guide's conditions for this read workflow, not evidence that any specific account has access or that a grant was actually disbursed.
- GET `/grants?counterpartyAccountHolderId=...` returns a `grants` array for the receiving **account holder**. Each grant object can identify the grant reference `id`, receiving `counterparty`, `grantAccountId`, selected `grantOfferId`, `balances` (principal, fee, total, currency), `status`, and renewal fields. `renewal.minimumAmount` appears only if `renewal.eligible=true`; `renewsGrantId` appears only if the grant was configured to renew a prior grant. Keep grant ID, grant-account ID, offer ID, account-holder ID and receiving balance-account ID distinct.
- GET `/grants/{grantId}` reads a particular grant with the same field families. The sample shows an `Active` grant with numeric principal/fee/total and a renewal minimum, but no as-of timestamp for its balance. Do not convert that sample into a current amount owed, derive an actual repayment transaction, or infer that renewal eligibility automatically gives a fresh offer. Its `status` is a string in the single-grant JSON whereas the list example uses a `status.code` object; retain that example discrepancy rather than normalizing an API schema from it.
- GET `/grantAccounts/{id}` returns the **grant account** ID, aggregate `balances` by currency and `limits` for maximum allowed total grants on that grant account. The guide's prose calls the path `id` a “query parameter” although its URL/curl place it in the path; use the route as written and avoid treating the example's negative limit values as a user-available cash balance or universal credit limit.
- Examples are separate, illustrative responses rather than a coherent ledger. In the list, grant 2 `renewsGrantId` points to grant 1; in the single-grant example, grant 1 points back to grant 2. This cycle and the status-shape mismatch require actual response identifiers and source records before joining grants or asserting final debt/outcome.

### Detail locators · 2026-09-15

- Opening and `## Requirements`: post-creation purpose, integration/API roles, country, offer/ToS and prior-disbursement prerequisites.
- `## Get all grants of an account holder`: account-holder query filter, grant/offer/account identities, balances/status and conditional renewal fields; list example.
- `## Get details of a specific grant`: grant-ID path, per-grant fields and example status/renewal discrepancy.
- `## Get details of your grant account`: grant-account route, aggregate balances and limits; “query parameter” prose versus path URL.
- `## See also`: navigation to lifecycle, disbursement and reconciliation guides.

### Related · 2026-09-15

- [[adyen-capital]] — main Capital concept.
- [[source-adyen-docs-capital-grant-lifecycle-and-status]] — separate lifecycle/status reference.
- [[source-adyen-docs-capital-reporting-and-reconciliation]] — separate repayment evidence and reconciliation route.
- [[adyen-platforms]] — platform/account-holder context.
- [[adyen]] — provider profile.

## Raw Sources

- [[raw/adyen/docs/capital/get-grant-balances/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/capital/get-grant-balances/2026-09-15|Adyen Capital get-grant-details guide (fetched 2026-09-15)]]

---
title: "SCA for transaction history | Adyen"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/business-accounts/sca-for-transaction-history"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/business-accounts/sca-for-transaction-history/2026-12-27.md"
  - "adyen/docs/business-accounts/sca-for-transaction-history/2026-09-15.md"
tags: [adyen, business-accounts, transaction-history, sca, transfers-api]
---

## Overview

The 2026-12-27 Adyen Business Accounts guide requires the integration to authenticate EEA or UK users with SCA when they check their balance-account transaction history. It covers Adyen for Platforms and Classic integrations using the Authentication SDK and Transfers API (lines 19–43).

## Key takeaways

Use an API key (recommended) or basic authentication. Ask your Adyen contact to assign the TransferService Webservice Retrieve role to the API credential. Install the Authentication SDK and register the user's device (lines 31–34).

The client checks SCA eligibility and sends sdkOutput to the server. If the browser does not support SCA, the web SDK method `scaWebauthn.checkAvailability()` throws `SCA_UNAVAILABLE` (lines 45–139). The server initiates GET /transactions with balanceAccountId and inclusive ISO 8601 creation bounds createdSince and createdUntil. The WWW-Authenticate header uses SCA realm Transaction and the Base64-encoded eligibility output as auth-param1 (lines 141–167).

The guide shows a 401 response. Pass the response header's auth-param1 to the SDK as sdkInput. Complete authentication and finalize the request within 10 minutes of initiation. On success, send the new sdkOutput to the server for the second GET /transactions. Present the returned data array (lines 41–43, 365–462, 670–732). The final header table points back to initiation, conflicting with step 4. The two curl examples show different header values (lines 167, 472).

> [!warning] Contradiction
> Conflict within both captures concerns which sdkOutput to send on the final GET. The flow specifies the authentication result, while the final header table points back to initiation. The curl examples use distinct values (2026-09-15 lines 39–41, 171, 422–442 and 2026-12-27 lines 41–43, 167, 452–472). The 2026-09-15 opening said each time an EEA user checks history. The 2026-12-27 opening says when an EEA or UK user checks history. It explicitly adds the UK without establishing a new authentication interval or an effective date (lines 19 and 21 respectively). Integration types, prerequisites, required query fields, challenge and 10-minute deadline remain unchanged (2026-09-15 lines 23–45, 145–161, 335–360 and 2026-12-27 lines 25–47, 141–157, 365–390). Both sets of API library examples now show updated version ranges and revised calls, including sortOrder in several languages. December's Java examples replace September's malformed date arguments with OffsetDateTime.parse calls. The test curl URLs still contain unquoted ampersands. The examples do not establish a new required parameter or guarantee compatibility (2026-09-15 lines 165–333, 436–604 and 2026-12-27 lines 161–363, 466–668).

## Related

- [[adyen]] · [[adyen-business-accounts]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen guide, last modified 2022-11-30 and captured 2026-09-15, describes Authentication SDK SCA when a user retrieves balance-account transaction history with the Transfers API. It says EEA users must authenticate each time they check history, while listing both Adyen for Platforms and Classic integration support. Treat the legal wording as dated documentation, not a current legal determination for a specific user. [[adyen-business-accounts]]

### Key takeaways · 2026-09-15

- Prerequisites are an API key (recommended) or basic authentication, the **TransferService Webservice Retrieve** credential role assigned through an Adyen contact, an installed Authentication SDK and a registered user device. The page gives Android, iOS and web eligibility/authentication examples; a web `checkAvailability()` call can throw `SCA_UNAVAILABLE`. See raw lines 23-32 and 43-143.
- The server initiates `GET /transactions` for a `balanceAccountId` and time range using the device-eligibility `sdkOutput` in a `WWW-Authenticate` header with SCA realm `Transaction`. The guide's table marks `balanceAccountId`, `createdSince`, and `createdUntil` required. The first response is documented as HTTP 401 with an `auth-param1` challenge, which the client passes to the SDK as `sdkInput`. See raw lines 145-161 and 335-352.
- After user authentication, the SDK returns a new `sdkOutput` to the server. The guide gives 10 minutes from initiating the request to complete authentication and send the second `GET /transactions`; its returned `data` array is used to present history. SDK success alone does not establish that the history request succeeded or that any listed transfer reached its recipient. See raw lines 354-422 and 424-667.
- The examples are dated and illustrative: curl uses an unquoted URL with `&` query separators, Java snippets contain malformed syntax, and SDK samples name particular library versions. Verify runnable calls and current API/SDK behavior against the relevant versioned references. See raw lines 165-333 and 436-604.

### Detail locators · 2026-09-15

- Android Kotlin, iOS Swift and web JavaScript eligibility examples: raw lines 43-143. Authentication examples and cancellation/error paths: raw lines 354-422.
- `GET /transactions` SCA header, balance-account/time-window query and initial 401 challenge: raw lines 145-352. Final request and example `data` response: raw lines 424-667.
- The sample response shows booked transaction rows, transfer references and a pagination `next` link; these are response illustrations, not evidence of a live account or bank receipt. See raw lines 606-667.

### Related · 2026-09-15

- [[adyen]] — provider context.
- [[adyen-business-accounts]] — Business Accounts product scope and source map.
- [[source-adyen-docs-business-accounts-sca-for-funds-transfers]] — separate SCA flow for making funds transfers.

## Raw Sources

- [[raw/adyen/docs/business-accounts/sca-for-transaction-history/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/business-accounts/sca-for-transaction-history/2026-09-15|2026-09-15 captured transaction-history SCA guide]]

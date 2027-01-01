---
title: "Adyen Business Accounts: How API SCA works"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/business-accounts/how-sca-works"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/business-accounts/how-sca-works/2026-12-27.md"
  - "adyen/docs/business-accounts/how-sca-works/2026-09-15.md"
tags: [adyen, business-accounts, sca, authentication, api]
---

## Overview

The December 27 guide explains how platforms use Adyen’s Authentication SDK for Business Accounts API procedures requiring strong customer authentication (SCA) in the EEA and UK. Examples include transfers to third-party bank accounts, viewing transaction history and creating transfer limits. This overview does not specify each use case’s implementation (lines 21–31).

## Key takeaways

The platform needs an Adyen for Platforms integration supporting business accounts, a webservice credential with request-specific roles and the installed Authentication SDK (lines 33–41).

Before starting a covered procedure, the app must check device eligibility. This requires additional Adyen configuration. If the browser does not support SCA, the web SDK method `scaWebauthn.checkAvailability()` throws `SCA_UNAVAILABLE` (lines 79–85, 151–175).

The server sends the procedure’s SCA realm and base64-encoded eligibility sdkOutput as auth-param1 in WWW-Authenticate. Successful initiation returns HTTP 401 with the same realm and a new auth-param1, which the server passes to the SDK as sdkInput (lines 177–201).

After the user completes the challenge and the SDK validates it, the server submits the new sdkOutput with the original realm. Endpoint-specific HTTP 2xx confirms API success, without establishing transfer settlement (lines 65–75, 260–272).

The authentication section directs two-factor authentication followed by device registration. Its Android, iOS and web register calls alone cannot establish authentication of a later action (lines 203–258).

> [!warning] Contradiction
> Conflict within both captures persists. The transfer header introduction says Transfers, while the parameter table and example header use Transfer (2026-09-15 lines 183–191, 2026-12-27 lines 185–193). Neither capture establishes that both values work. Both describe a procedure challenge but illustrate device registration under user authentication (2026-09-15 lines 63–68, 201–256, 2026-12-27 lines 65–70, 203–258). The 2026-09-15 introduction gave no region. The 2026-12-27 introduction explicitly scopes the same examples to the EEA and UK, without establishing an exemption elsewhere or an effective date (2026-09-15 lines 19–29, 2026-12-27 lines 21–31). The integration wording changes from including to supporting business accounts. Credential, SDK, eligibility and challenge requirements remain substantively unchanged (2026-09-15 lines 37–39, 51–83, 258–270, 2026-12-27 lines 39–41, 53–85, 260–272). September linked registration and device management. December marks mobile SDK installation, registration, transfer SCA and transaction-history SCA as required next steps. The missing management link does not establish withdrawal of device management (2026-09-15 lines 272–282, 2026-12-27 lines 274–300).

## Related

- [[adyen]] · [[adyen-business-accounts]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2022-modified overview, captured 2026-09-15, describes an Authentication SDK challenge around Business Accounts API procedures that require strong customer authentication (SCA). It names third-party funds transfers, transaction-history consultation and transfer-limit creation as examples, while expressly saying it is not a use-case-specific procedure guide. For a qualifying request, the client SDK supplies `sdkOutput`, the server exchanges it with Adyen, the user completes a challenge, and the server submits a new `sdkOutput`. A successful endpoint response is an API result, not proof that a transfer settled or a beneficiary received funds.

### Key takeaways · 2026-09-15

- The stated setup is an Adyen for Platforms integration including Business Accounts, a web-service API credential with roles depending on the requested endpoint, an installed Authentication SDK, and extra Adyen configuration for the eligibility-check functionality. The app must check device eligibility before a procedure requiring SCA. The captured SDK tabs cover Android/Kotlin, iOS/Swift and web/JavaScript; web availability may throw `SCA_UNAVAILABLE`.
- On initiation, the server places the eligibility `sdkOutput` in a `WWW-Authenticate` header, with an `SCA realm` identifying the procedure and base64 `auth-param1`. The guide treats a successful initiation as HTTP 401 containing a new blob, passed to the SDK as `sdkInput`. After challenge completion, the server sends a second `WWW-Authenticate` header with the same realm and new `sdkOutput`; successful finalization returns endpoint-dependent HTTP 2xx.
- The `Authenticate your user` section says to authenticate the user with two factors, then illustrates SDK `register(...)` calls for device registration. That wording blends a procedure challenge with device registration. Treat device eligibility/registration and authentication of a specific later API action as distinct evidence; this overview alone does not specify a complete repeat-authentication implementation or prove that a user completed a challenge.
- These are historical product-integration instructions, not current legal advice on when SCA is mandatory or evidence of live permissions, account opening, authorization, transfer booking or bank receipt. The next-step registration and device-management guides are navigation from this page.

### Detail locators · 2026-09-15

- Opening, examples and `Requirements` — overview-only scope, SCA-dependent procedures, SDK output, Platforms/Business Accounts integration, role and installation conditions (raw lines 15–39).
- `How it works` — eligibility, first server request, HTTP 401 challenge, second request and endpoint-dependent HTTP 2xx (raw lines 41–75).
- `Check SCA eligibility` — extra Adyen configuration and Android/iOS/web SDK examples, including web unsupported error (raw lines 77–173).
- `Initiate the procedure` — `WWW-Authenticate` realm and `auth-param1`, HTTP 401 and `sdkInput` handoff (raw lines 175–199).
- `Authenticate your user` — 2FA statement and registration examples whose terminology needs care (raw lines 201–256).
- `Finalize the procedure` — second header and endpoint-specific HTTP 2xx (raw lines 258–270).
- `Next steps` — device-registration and management navigation (raw lines 272–282).

### Related · 2026-09-15

- Company: [[adyen]]
- Main concept: [[adyen-business-accounts]]
- Platform context: [[adyen-platforms]]

## Raw Sources

- [[raw/adyen/docs/business-accounts/how-sca-works/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/business-accounts/how-sca-works/2026-09-15|2026-09-15 Business Accounts API SCA overview]]

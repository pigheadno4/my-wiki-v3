---
title: "Adyen Business Accounts: SCA for funds transfers"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/business-accounts/sca-for-funds-transfers"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/business-accounts/sca-for-funds-transfers/2026-12-27.md"
  - "adyen/docs/business-accounts/sca-for-funds-transfers/2026-09-15.md"
tags: [adyen, business-accounts, sca, funds-transfers, authentication]
---

## Overview

Adyen’s December 27 Business Accounts guide requires SCA for users in the EEA or UK transferring funds. The platform can authenticate the initiator or authenticate a reviewer approving multiple eligible transfers in one SCA process (lines 21–33, 134–143).

## Key takeaways

The platform needs an Adyen for Platforms integration supporting business accounts, the TransferService Webservice Initiate role on its API credential, the Authentication SDK and a registered user device. Check eligibility first. On the web, checkAvailability() throws SCA_UNAVAILABLE if the browser lacks SCA support. On success, send the availability sdkOutput to the server (lines 25–132).

For initiation, challenge POST /transfers with realm Transfer. For approval, create the transfer with review.numberOfApprovalsRequired and review.scaOnApproval=true, then challenge POST /transfers/approve with realm ApproveTransfers and returned IDs for transfers with status received and reason pendingApproval (lines 145–157, 678–694, 1207–1218).

Use availability sdkOutput as WWW-Authenticate auth-param1. Pass the 401 challenge’s auth-param1 to the SDK as sdkInput. Show the amount and payee during authentication. Within 10 minutes of initiation, authenticate and repeat the challenged request with matching body values and authenticated sdkOutput (lines 625–676, 1418–1521, 1536–1549, 2054–2061).

For initiation, HTTP 2XX confirms authentication and request receipt. Verify authorisation through the authorised balancePlatform.transfer.updated webhook. Approval requires HTTP 200 with an authorised status header and the authorised webhook. Neither establishes settlement (lines 2014–2048, 2261–2263).

> [!warning] Contradiction
> Conflict in the initiation finalisation instructions. On 2026-09-15, lines 1872–1904 directed the platform to check an authorised response header despite an example body showing status received and reason pending. On 2026-12-27, lines 2014–2048 distinguish HTTP 2XX confirmation of authentication and request receipt from transfer authorisation confirmed by the authorised balancePlatform.transfer.updated webhook. The example still shows received and pending. Reviewer approval retains the HTTP 200 authorised-header and authorised-webhook checks (2026-09-15 lines 2117–2119, 2026-12-27 lines 2261–2263).
> 
> The September guide named the EEA and listed SDK installation, device registration and the API role. December adds the UK and explicitly requires an Adyen for Platforms integration supporting business accounts (2026-09-15 lines 19–31, 2026-12-27 lines 21–33). Both retain reviewer batching, the 10-minute window and mandatory amount and payee display (2026-09-15 lines 129–136, 1353–1358, 2026-12-27 lines 134–141, 1450–1455).
> 
> The initiation examples still conflict with the matching-body instruction. Both initial tables specify bank and counterparty.bankAccount, while finalisation tables specify bank and counterparty.balanceAccountId and finalisation curl examples use internal with bankAccount (2026-09-15 lines 149–152, 1441–1452, 1469–1475, 2026-12-27 lines 154–157, 1538–1549, 1566–1572). These examples do not justify changing the challenged body.
> 
> December refreshes some TEST client-library examples unevenly. Java POST /transfers examples change from v33.0.0 to v38.0.0 to latest, while POST /transfers/approve examples retain v33.0.0 (2026-09-15 lines 194, 686, 1144, 1491, 1940, 2026-12-27 lines 199, 736, 1241, 1588, 2084). These examples establish no universal SDK upgrade requirement or effective date.

## Related

- [[adyen]] · [[adyen-business-accounts]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's 2022-modified, 2026-09-15-captured Business Accounts guide describes using its Authentication SDK to authenticate EEA users for funds transfers. It has two routes: authenticate the initiating user on `POST /transfers`, or authenticate a reviewer on `POST /transfers/approve` for one or more pending transfers. This is an SCA procedure for a balance-platform transfer, not evidence of account opening, completed settlement, or recipient bank receipt. [[adyen-business-accounts]] [[adyen]]

### Key takeaways · 2026-09-15

- Prerequisites in this captured guide are an installed Authentication SDK, a user device registered for SCA, and an API credential with the **TransferService Webservice Initiate role** (raw lines 26–31). Check device or browser availability first and pass its `sdkOutput` from the client to the server; the web example throws `SCA_UNAVAILABLE` if unsupported (raw lines 33–127).
- For authentication during initiation, the first `POST /transfers` uses a `WWW-Authenticate` header with realm `Transfer` and availability `sdkOutput` as `auth-param1`; the illustrated bank transfer identifies a source `balanceAccountId`, `amount`, and target `counterparty.bankAccount` (raw lines 140–155). The documented 401 challenge carries `auth-param1`; pass that to the SDK as `sdkInput`, then repeat `POST /transfers` with the authenticated `sdkOutput` and matching body parameters (raw lines 575–626, 1435–1452).
- For authentication during approval, create the transfer with `review.numberOfApprovalsRequired` and `review.scaOnApproval=true`, retain its returned `id`, and challenge `POST /transfers/approve` with realm `ApproveTransfers` and eligible `transferIds` (raw lines 628–644, 1110–1122). The documented 401 challenge provides SDK input; after authentication, repeat the approval request with the authenticated `sdkOutput` and matching body parameters. The page calls for HTTP 200 with authorised header and an authorised `balancePlatform.transfer.updated` webhook (raw lines 1321–1349, 1906–1917, 2117–2119).
- The page says the authentication and finalization window is **10 minutes**. It says the user must see amount and payee when authenticating; a push notification is recommended as one way to present them (raw lines 1351–1358). The SDK returns authenticated `sdkOutput` to send to the server (raw lines 1362–1424).
- Treat the examples cautiously: the initiation finalization table names `counterparty.balanceAccountId` while the initial request and final response use `counterparty.bankAccount` (raw lines 152, 1452, 1885–1895); several finalization code samples use category `internal` while the table and response say `bank` (raw lines 1447, 1740–1741, 1885). The prose says an authorised response header means request/authentication success, but its example response body remains `status: received` and `reason: pending` (raw lines 1872–1903). Do not infer settlement or bank receipt from that example.

### Detail locators · 2026-09-15

- Device and browser SDK availability examples: raw lines 39–127; authentication examples and cancellation/error branches: raw lines 1362–1424.
- Initiation route request and challenge: raw lines 140–155 and 575–626; approval route review fields, transfer ID, challenge: raw lines 628–644, 1110–1122, 1321–1349.
- Finalization request and response examples: raw lines 1435–1904 and 1906–2119. The captured snippets use TEST hosts and dated client-library versions; they do not establish current API or account eligibility.

### Related · 2026-09-15

- [[adyen-business-accounts]] — Business Accounts product and resource scope.
- [[source-adyen-docs-business-accounts-manage-access]] — API credential roles.
- [[source-adyen-docs-business-accounts-create-business-accounts]] — separate business-account creation flow.
- [[source-adyen-docs-platforms-transfer-transactions-track-webhooks]] — transfer lifecycle tracking beyond authentication.

## Raw Sources

- [[raw/adyen/docs/business-accounts/sca-for-funds-transfers/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/business-accounts/sca-for-funds-transfers/2026-09-15|Captured SCA for funds transfers guide]]

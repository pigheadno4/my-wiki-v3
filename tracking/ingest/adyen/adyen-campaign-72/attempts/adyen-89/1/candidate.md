---
title: "Adyen Business Accounts: Make a third-party bank transfer request"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/business-accounts/send-funds/make-transfer-request"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/business-accounts/send-funds/make-transfer-request/2026-12-27.md"
  - "adyen/docs/business-accounts/send-funds/make-transfer-request/2026-09-15.md"
tags: [adyen, business-accounts, transfers, send-funds]
---

## Overview

The 2026-12-27 Adyen Business Accounts guide covers sending funds from a source balance account to a third-party bank account. It excludes wallets and cards. The platform needs Transfers API credential roles, transfer and transaction webhook subscriptions, and source account transfer enablement through Adyen. The user needs sendToThirdParty allowed and enabled (lines 23–37).

## Key takeaways

Adyen recommends checking routes for new counterparties and validating bank details with POST /validateBankAccountIdentification. HTTP 200 confirms valid details. The failure examples show 422 and invalidFields (lines 39–161).

Before a transfer within the EEA or UK, perform Strong Customer Authentication. Include WWW-Authenticate on POST /transfers with SCA realm Transfer and auth-param1 containing Base64-encoded sdkOutput from the Authentication SDK (lines 32, 167–171).

Supply amount and currency, source balanceAccountId, category bank, priority and counterparty.bankAccount. Include accountHolder.fullName and type-specific accountIdentification, plus accountHolder.address for cross-border transfers. Priority affects speed and fees (lines 172–180). Several cross-border SDK examples conflict with these requirements (lines 2010–2519).

HTTP 2XX with an id confirms request success. Follow outgoing bank transfer webhooks for status. Optional review requires review.numberOfApprovalsRequired set to 1 and team approval before processing continues. The review prose has missing words (lines 3027–3039, 3630–3636).

> [!warning] Contradiction
> Conflict within the 2026-12-27 cross-border examples affects implementation. The 2026-09-15 EUR wire to a US bank used numberAndBic inside accountIdentification and wire priority (lines 1047–1094, 1120–1144). The 2026-12-27 caption, both curl examples and earlier Java example retain that pattern (lines 2010–2059, 2521–2562, 2588–2612). Yet the newer Java v38.0.0 example uses an empty Australian local identification object, and Python v14.0.0 and Ruby v11.0.0 put the identification fields outside the empty object. All three omit priority (lines 2061–2115, 2378–2464). These examples cannot override the required fields in lines 175–177.
> 
> The 2026-09-15 requirements and request table did not specify SCA (lines 21–38, 160–174). The 2026-12-27 guide explicitly requires prior SCA and the WWW-Authenticate request header for transfers within the EEA or UK (lines 32, 167–171). The general transfer success wording broadens from HTTP 200 OK on 2026-09-15 (line 1559) to HTTP 2XX on 2026-12-27 (line 3027). Both retain the request id and webhook status distinction. Bank-only scope, recommended route checks and validation, cross-border address requirements and optional one-approval review remain in both captures (2026-09-15 lines 25–48, 95–97, 169–171, 1563–1571, 2114–2120, 2026-12-27 lines 27–51, 98–100, 175–177, 3031–3039, 3630–3636).

## Related

- [[adyen]] · [[adyen-business-accounts]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 capture of Adyen's Business Accounts guide explains how a platform submits a Transfers API request to send funds from a source balance account to a third-party bank account. The transfer request and its returned ID are distinct from the later transfer status conveyed by outgoing bank-transfer webhooks. This is a dated guide, not evidence of current eligibility, a completed transfer, or receipt by the bank.

### Key takeaways · 2026-09-15

- Scope is Adyen Business Accounts sending to third-party **bank accounts**. The captured limitation does not include third-party wallets or cards. The API credential needs Transfers API roles; the user needs `sendToThirdParty` allowed and enabled; transfer and transaction webhooks are listed; and Adyen says to arrange source-balance-account transfer enablement with its contact. The guide recommends route lookup and account validation before a new counterparty transfer.
- A POST `/transfers` starts the bank transfer request. Its table specifies amount/currency, source `balanceAccountId`, `category: bank`, counterparty `bankAccount` and transfer priority. The recipient account holder's full name and account identification are required; cross-border transfers additionally require the holder's address. Bank identification fields vary by type. The source balance account, counterparty bank account and returned transfer-request ID are different resources.
- An HTTP 200 response with an `id` signals a successful **request**; follow outgoing bank-transfer webhooks for status. The guide also documents an optional `review.numberOfApprovalsRequired: 1` path that requires team approval before Adyen continues processing. The review prose contains dropped words, so consult the raw and the linked approval guide before implementing that path.

### Detail locators · 2026-09-15

- `## Requirements` (raw lines 21–38): roles, `sendToThirdParty`, webhook subscriptions, third-party-bank limitation, account enablement and recommended route/validation checks. `## Get transfer routes` (40–42) and `## Validate a third-party bank account` (44–158): `POST /validateBankAccountIdentification`, IBAN/US/AU examples, 200 success and illustrative 422 `33_01` invalid-field errors. Validation is a preflight check, not a delivery guarantee.
- `## Make a transfer` (160–174): request field table, cross-border address condition, internal `reference` versus recipient `referenceForBeneficiary`, and priority's speed/fee relevance. Example tabs at 178–1557 show local IBAN, US-local and cross-border number-and-BIC requests in TEST with dated SDK versions; do not generalize example values into eligibility or route guarantees.
- Raw line 1559 gives request response and webhook status route. `### Trigger additional reviews` (1563–2120) includes the one-approval option, example SDK idempotency keys and 2XX review response. The idempotency keys are examples here, not a stated retry/duplicate-processing contract. Several review sentences have missing nouns; the review workflow cannot be fully derived from this snapshot alone.

### Related · 2026-09-15

- [[adyen-business-accounts]] — product and resource context.
- [[adyen]] — provider context.

## Raw Sources

- [[raw/adyen/docs/business-accounts/send-funds/make-transfer-request/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/business-accounts/send-funds/make-transfer-request/2026-09-15|Make a transfer request (captured 2026-09-15)]]

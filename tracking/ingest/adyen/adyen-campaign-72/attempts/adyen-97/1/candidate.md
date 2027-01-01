---
title: "Adyen Business Accounts: Transfer funds internally"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/business-accounts/transfer-funds-internally"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/business-accounts/transfer-funds-internally/2026-12-27.md"
  - "adyen/docs/business-accounts/transfer-funds-internally/2026-09-15.md"
tags: [adyen, business-accounts, internal-transfers, direct-debit]
---

## Overview

The December 27 Adyen Business Accounts guide covers internal direct debits within one balance platform. A platform can pull fees from a user's balance account into its liable account or initiate a debit between two users. Collecting monthly or subscription fees without SCA or payment fees is an example (line 21).

## Key takeaways

Configure the server to receive and accept webhooks, subscribe to Transfer webhooks in the Customer Area and ask Support to enable transfers for the account that debits funds. The initiating account holder needs sendToBalanceAccount and the request recipient's account holder needs receiveFromBalanceAccount (lines 23–32).

POST /transfers requires amount, source balanceAccountId, target counterparty.balanceAccountId and category internal. Set type to internalDirectDebit for the pull, although its Required cell is blank. The referenceForBeneficiary table lists only letters and digits, yet examples include hyphens. Their acceptance is unverified (lines 34–49, 73, 112).

Record id, current status and reason. The response example shows received and pending (lines 414–455). Adyen sends separate webhook series for the outgoing source request and incoming target request. The created event reports receipt. Updated events report reservation at authorised and movement at booked, when the source gains funds and the target loses them. Webhooks also report failure (lines 457–487, 495, 633, 800–807, 898–903).

> [!warning] Contradiction
> Conflict within both captures persists over referenceForBeneficiary. The tables list a–z, A–Z and 0–9, while request examples use hyphens (2026-09-15 lines 47, 71, 103 and 2026-12-27 lines 49, 73, 112). The examples do not establish acceptance. On 2026-09-15 the response notes called status the result, advised checking reason when status was not authorised and illustrated refused with notEnoughBalance. The initiation example showed authorised and approved (lines 373–378, 408–413). On 2026-12-27 the notes describe current status and an explanatory reason, and the example shows received and pending (lines 414–418, 448–453). The former advice and refusal example are absent, which establishes no change to possible outcomes. December's received webhook examples still show approved (lines 552–559, 618–625), so received does not imply a fixed reason. The TEST SDK examples also changed, including Java client configuration, .NET service setup and asynchronous submission, and awaited Node calls in both languages (2026-09-15 lines 77–111, 159–202, 205–232, 339–370 and 2026-12-27 lines 79–120, 168–229, 232–268, 375–411). The prerequisites, request roles, reservation and booking criteria remain the same (2026-09-15 lines 21–47, 419–447, 593, 760 and 2026-12-27 lines 23–49, 459–487, 633, 800).

## Related

- [[adyen]] · [[adyen-business-accounts]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] Business Accounts guide describes an internal direct debit between balance accounts on the same balance platform. The initiating *source* balance account requests a debit from the *target* counterparty balance account: for example, a platform's liable account pulling a user's fee, or a debit between two users' balance accounts. This is an internal balance-account movement, not an external bank debit or payout. The 2026-09-15 capture is marked modified the same day; examples use the TEST environment.

### Key takeaways · 2026-09-15

- Before initiating, the server must receive and accept Transfer webhooks, the Customer Area subscription must be in place, and Adyen Support must enable transfers for the account that debits funds. The initiating account holder needs `sendToBalanceAccount`; the account holder receiving the debit request needs `receiveFromBalanceAccount`. Keep these named roles distinct from the later credit/debit effect.
- Initiate with `POST /transfers`. The page's request table marks `amount`, source `balanceAccountId`, target `counterparty.balanceAccountId`, and `category: internal` as required; it says to set `type: internalDirectDebit` for a counterparty debit, although its Required cell for `type` is blank. Optional references/description aid webhook matching. The page says `referenceForBeneficiary` supports only a-z, A-Z and 0-9 (raw line 47), yet its request examples use hyphens (for example, lines 71, 103 and 225). Do not infer that the sample value is accepted by the API; verify the current API reference before implementing it. See the raw table and examples for the other request fields.
- The response gives transfer `id`, `status`, and `reason`; inspect `reason` when status is not `authorised` (the page offers `refused`/`notEnoughBalance` as an example). Do not treat an authorised response as booked funds. Transfer webhooks separately cover the initiating source as an outgoing request and target as an incoming request. `balancePlatform.transfer.created` reports `received`; `balancePlatform.transfer.updated` tracks `authorised` reservation and `booked` movement, or failure. The Customer Area displays two transfer entries, one per balance account.
- The page uses collecting monthly/subscription fees without SCA or payment fees as an example of this internal debit, not as a blanket claim about other payment or bank-transfer flows. Its JSON examples illustrate TEST records; the target booked example omits a comma before `sequenceNumber`, and examples are not proof of a live booked transfer.

### Detail locators · 2026-09-15

- `Before you begin` (raw lines 21–30): webhook subscription, Support enablement and account-holder capabilities.
- `Initiate an internal direct debit` (raw lines 32–49): Transfers API fields, account roles and `type` table marking; code examples at lines 51–371.
- Response notes (raw lines 373–415): `id`, `status`, `reason` and an authorised example.
- `Get status updates` (raw lines 417–447): two account-side webhook series and the received/authorised/booked distinction; detailed TEST examples at lines 453–953.

### Related · 2026-09-15

- [[adyen-business-accounts]] — Business Accounts product and verification context.
- [[adyen-platform-internal-transfers]] — broader platform internal-funds context.

## Raw Sources

- [[raw/adyen/docs/business-accounts/transfer-funds-internally/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/business-accounts/transfer-funds-internally/2026-09-15|Adyen Business Accounts internal direct debits, captured 2026-09-15]]

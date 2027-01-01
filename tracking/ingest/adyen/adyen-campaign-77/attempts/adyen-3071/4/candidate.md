---
title: "Adyen Transfers API v4: initiate a funds transfer"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/transfers/latest/post/transfers"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/transfers/latest/post/transfers/2026-12-27.md"
  - "adyen/api-explorer/transfers/latest/post/transfers/2026-09-15.md"
tags: [adyen, transfers, balance-platform, payouts, api-reference]
---

## Overview

The 2026-12-27 Transfers API v4 test reference documents POST /transfers for requesting transfers to balance accounts, transfer instruments, third-party bank accounts or third-party cards. Adyen reports outcomes through webhooks. The API credential needs the TransferService Webservice Initiate role and the account holder needs the required capabilities. Versions 1 and 2 are deprecated (lines 5–30).

## Key takeaways

The request table requires amount with currency and minor-unit value, category and counterparty. It gives no separate body-required marker. Bank identification depends on the bank account’s country and the transfer currency. A virtual bankAccount source requires its paymentInstrumentId. With only a source balanceAccountId, Adyen uses the assigned default physical bankAccount instrument (lines 41–58, 63).

An execution date must fall within 30 days of the current date. The timezone defaults to Europe/Amsterdam. Until the specified date, status remains received and reason pending. Both priority fields are marked optional but described as required for bank transfers. Bank examples use only priority. Adyen tries priorities in supplied order (lines 60–65, 94–204, 295–312).

HTTP 200 and 202 acknowledge processing without confirming completion. Both response category lists include grants and interest, absent from the request list. A 202 example shows refusal for insufficient balance (lines 48, 315–316, 332, 374, 399–400, 416, 458, 667–716).

> [!warning] Contradiction
> Conflict between the December refusal example and the status descriptions. On 2026-09-15 and 2026-12-27, lines 374 and 458 attribute refusal by Adyen to exceeding a transfer limit or violating transaction rules. The 2026-12-27 capture adds a 202 cross-border bank example with status refused and reason notEnoughBalance (lines 570–572, 667–716). The 2026-09-15 response examples all showed received and pending (lines 570–930). The wiki therefore finds that the two stated refusal reasons cannot safely be treated as exhaustive. The example does not change the optional reason field (both dates, lines 368, 452).
>
> On 2026-09-15 the required category in both success responses listed the same six values as the request (lines 48, 332, 416). On 2026-12-27 both response lists add grants for capital grant movements and interest for settling accrued business-account interest (lines 332, 416). The request list remains unchanged (line 48). These additions establish no new initiation rights or actual grant or interest settlement.
>
> The 2026-10-30 wiki overstated singular priority as a single route. Both 2026-09-15 and 2026-12-27 describe a speed and fee preference, with ordered fallback for priorities and no guarantee of a particular route (lines 64–65 in each). Both retain the ambiguity about whether bank requests need both fields despite examples using only priority (lines 94–204, 295–312 in each).
>
> The 2026-10-30 wiki also generalized booked as a source-balance deduction. On 2026-09-15 and 2026-12-27, the POST /transfers status descriptions give deduction from your user’s balance account as an example (lines 374, 458 in each). The wiki’s comparison with the separate balancePlatform.transfer.updated reference on both dates shows that this describes the outgoing bank payout, while the incoming ordinary internal transfer illustrates a credit to the target balance account (webhook lines 96, 201–297, 369–457 in each). Booking alone does not establish beneficiary-bank receipt.
>
> Both captures retain the v4 test server, permissions, deprecation of versions 1 and 2, request schema and examples, processing acknowledgements and error schemas (lines 5–312, 315–316, 399–400, 483–568 in each). Neither establishes a deployment date, live eligibility or successful execution.

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Captured Transfers API reference for `POST /transfers` on the listed test `btl/v4` server. It starts a request to move funds to a balance account, transfer instrument, third-party bank account, or third-party card; Adyen reports the outcome by webhooks. The page says Transfers API versions 1 and 2 are deprecated and directs new implementations to the latest version. The `latest` URL here shows a v4 test endpoint, not proof of current live availability. See [[adyen]], [[adyen-platforms]], [[adyen-platform-internal-transfers]], [[adyen-business-accounts]], and [[adyen-payouts]].

### Key takeaways · 2026-09-15

- Use requires the **TransferService Webservice Initiate** API-credential role and required account-holder capabilities; the page says to contact Adyen to set up the permissions (raw lines 21–30). An optional `WWW-Authenticate` header is for SCA and an optional `Idempotency-Key` is limited to 64 characters (lines 34–38); the page gives no retry or deduplication outcome guarantee.
- The request-property table marks `amount` (currency and minor-unit value), `category`, and `counterparty` required. The counterparty must identify a balance account, bank account, card, or transfer instrument; nested bank/card details and country/currency-dependent bank fields have their own conditions (lines 41–58). The page does not separately state request-body requiredness. `balanceAccountId` is an optional source balance-account ID; a virtual `bankAccount` source requires its `paymentInstrumentId`, whereas supplying only a balance-account ID selects the assigned default physical `bankAccount` instrument (lines 47, 63). These source IDs are distinct from the counterparty transfer-instrument ID.
- For bank-category transfers, both `priorities` and `priority` rows say they are required, although each row is marked `No` and the bank request examples supply only singular `priority`. Treat their exact combined requirement as unresolved; `priorities` documents ordered fallback attempts and `priority` a single route (lines 64–65, 94–204, 295–312). `executionDate`, if supplied, must be within 30 days; until then status stays `received` and reason `pending`; the timezone defaults to `Europe/Amsterdam` (lines 60–62). Optional review settings specify approval count and Business Account-only SCA on approval (lines 68–70).
- Both documented `200` and `202` success responses say the request was **accepted for processing, not completed** (lines 313–316, 399–400). The response status descriptions distinguish `received`, `refused`, `authorised` (reserved), `booked` (source-balance deduction), `failed`, and `returned` (lines 374, 458). A `booked` source deduction is not beneficiary-bank receipt; use subsequent transfer webhooks to assess outcome.
- Errors listed are `401` authentication required, `403` insufficient permissions, `422` request validation, and `500` server failure (lines 483–568). The request schema also has optional `type` values for bank push, internal push, and internal pull transfers, and optional `ultimateParty` details with card/bank conditions; see the raw for exact combinations (lines 71–92). Example request and response records are illustrations, not live route, fee, timing, or payment guarantees.

### Detail locators · 2026-09-15

- Full request schema and conditional fields: raw lines 41–92. Request examples (bank, internal, card): lines 94–312. `200` and `202` response schemas: lines 313–480; error schemas: lines 483–568; response examples: lines 570–930.

### Related · 2026-09-15

- [[adyen-platforms]] — platform and user model.
- [[adyen-platform-internal-transfers]] — internal balance-account transfer flow.
- [[adyen-business-accounts]] — conditional Business Account review/SCA route.
- [[adyen-payouts]] — separate payout product routes and lifecycle.

## Raw Sources

- [[raw/adyen/api-explorer/transfers/latest/post/transfers/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/transfers/latest/post/transfers/2026-09-15|POST /transfers API reference, captured 2026-09-15]]

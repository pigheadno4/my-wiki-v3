---
title: "Adyen Payout Service third-party bank payout request"
type: source
date_ingested: 2026-10-21
original_format: webpage
canonical_url: "https://docs.adyen.com/payouts/payout-service/pay-out-to-bank-accounts/bank-payout-request"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payouts/payout-service/pay-out-to-bank-accounts/bank-payout-request/2026-12-27.md"
  - "adyen/docs/payouts/payout-service/pay-out-to-bank-accounts/bank-payout-request/2026-09-15.md"
tags: [adyen, payout-service, bank-payouts, transfers-api, third-party]
---

## Overview

The 2026-12-27 Adyen Payout Service guide covers on-demand payouts from a source balance account to a third-party bank account through the Transfers API or Customer Area. Contact Support to enable transfers on the source account and prepare a server to accept webhooks (lines 17–40).

## Key takeaways

API credentials need Transfers API roles. POST /transfers requires amount and currency, source balanceAccountId, category bank, destination counterparty.bankAccount and priority or priorities. The token example includes storedPaymentMethodId but omits accountIdentification and both priority fields despite the tables (lines 31, 46–74, 825–854).

When the sender supplies multiple API priorities, Adyen tries the first listed priority and automatically retries with the next available listed priority if the first route is unavailable. Optional review requires review.numberOfApprovalsRequired set to 1 and team approval before processing continues (lines 1493–1497, 2203–2209, 3008).

Future API processing requires a date within 30 days. Adyen checks funds and any requested approval, attempts processing once and reports errors through failed status and a webhook. Cancel via POST /transfers/cancel before the execution date (lines 3014–3033, 3830–3832).

Customer Area users need Initiate third-party transfers and Review Pending Transfers. Use One-time transfer, verify the counterparty name, review and initiate. Initiation there in the EEA or UK requires SCA approval (lines 32–33, 3834–3876).

HTTP 2XX with an ID confirms API request acceptance. Webhooks track authorization through booking and source-account deduction. Estimated arrival does not establish beneficiary receipt. Use the bank account fixtures only for testing (lines 72, 3900–4052).

> [!warning] Contradiction
> Conflict persists between the API request tables and examples. On 2026-09-15 the table marked priority required and required priorities when priority was absent, although the fallback example supplied priorities alone (lines 46–47, 1063–1092). On 2026-12-27 each field is explicitly required when the other is absent (lines 54–55). Both token examples omit both priority fields and the table-required accountIdentification while showing counterparty.bankAccount.storedPaymentMethodId and counterparty.bankAccount.accountHolder.reference (2026-09-15 lines 42–64, 585–614 and 2026-12-27 lines 50–74, 825–854). Neither establishes an exemption or instructions for subsequent shopper payments. Both one-off examples omit the table-required accountHolder.reference (2026-09-15 lines 61, 82–99 and 2026-12-27 lines 69, 96–113).
>
> The 2026-09-15 guide described API initiation and Customer Area viewing (lines 15–38, 2708–2712). The 2026-12-27 guide adds Customer Area initiation, two user roles, counterparty name verification and mandatory SCA approval for transfers initiated there in the EEA or UK (lines 21–40, 3834–3876). This establishes no launch date. Both captures specify that when the sender supplies multiple API priorities, Adyen tries the first listed priority and automatically retries with the next available listed priority if the first route is unavailable (2026-09-15 lines 1050–1054 and 2026-12-27 lines 1493–1497). Optional single team review and webhook tracking through booking and source-account deduction also remain documented (2026-09-15 lines 1561–1567, 2125, 2710 and 2026-12-27 lines 2203–2209, 3008, 3902).
>
> Both captures make API scheduling optional. When requesting future processing, the sender must supply executionDate.date in YYYY-MM-DD format within 30 days. Both describe one processing attempt, cancellation before the execution date and an unresolved relationship between the Balance Platform processing timezone and the Europe/Amsterdam field default (2026-09-15 lines 2131–2148, 2704–2706 and 2026-12-27 lines 3014–3033, 3830–3832). The JavaScript example changed from including a date in Node v30.0.1 to supplying only a timezone in the example labeled v30.0.0 to latest (2026-09-15 lines 2413–2417, 2452–2455 and 2026-12-27 lines 3325–3329, 3367–3380). The omission does not change the scheduling requirement. The December Customer Area form separately requires a transfer date and illustrates Today without specifying the API's 30-day limit (2026-12-27 lines 3849–3854, 3888–3893).

## Related

- [[adyen]] · [[adyen-payouts]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Payout Service guide (last modified 2023-11-30; captured 2026-09-15) explains a Transfers API request to move funds **from a source balance account to a third-party bank account**. It offers one-off bank details or a stored bank-account token, optional priority fallback, one additional review, and a future execution date. The request response and TEST examples do not establish booking or receipt by the beneficiary bank. See [[adyen]] and [[adyen-payouts]].

### Key takeaways · 2026-09-15

- **Prerequisites and request shape:** The API credential needs the Transfers API roles; a server must accept webhooks; and Support must enable transfers on the **source balance account**. POST `/transfers` specifies `amount`, source `balanceAccountId`, `category=bank`, destination `counterparty.bankAccount` and transfer priority. The table marks `priorities` required if `priority` is absent. Bank-account owner details and account identification vary by individual status, country and currency. A one-off request supplies identification; the token example uses `storedPaymentMethodId`. Descriptions and references have separate roles, including a `referenceForBeneficiary` sent to the recipient and related webhooks.
- **Accepted request versus movement:** A successful API call yields HTTP 2XX and a transfer-request `id`. This is request acceptance, not proof of a booked debit, external bank receipt or completed payout. The guide directs readers to payout webhooks for received, authorised and booked/debited stages, plus estimated arrival information; actual transfer-specific events/details are needed to substantiate an outcome.
- **Priority fallback and review:** A list of priorities lets Adyen try the first route and then another available priority if the first is unavailable; route availability depends on location, currency and counterparty. The example has unavailable `fast` and selected `regular` with `routingDetails`; it is illustrative, not a general routing guarantee. Including `review.numberOfApprovalsRequired=1` triggers the only additional review count described here; a team member must approve before Adyen continues processing.
- **Future execution and failure:** A request may include `executionDate.date` within 30 days in YYYY-MM-DD form and an optional timezone. The guide says a successful future request remains `received/pending` until execution; on that date, between 00:00 and 03:00 in the balance-platform-configured default time zone, Adyen checks funds and any required team approval. The timing prose uses the Balance Platform's configured default time zone for the 00:00–03:00 processing window (raw line 2133), while the optional `executionDate.timezone` table labels **Europe/Amsterdam** as its default (line 2148). The page does not reconcile these defaults or establish which controls the processing window when a request supplies a timezone. The table also marks `executionDate.date` **required** (lines 2144-2148), but the Java, PHP, C#, Go and TypeScript future-date SDK examples create `executionDate` with **timezone only** (lines 2235-2246, 2307-2321, 2385-2401, 2511-2524, 2679-2692). Do not treat those samples as complete future-date requests or infer API validation behavior from this mismatch. It attempts processing **once**; errors such as insufficient funds end in `failed` with a webhook. Cancellation via `POST /transfers/cancel` is described **before** execution date, not as a general reversal after processing. Consult the detailed status and cancel guides for event semantics.
- **TEST fixtures:** Country/currency/priority tables give successful and unsuccessful bank-account fixtures for TEST only. Unsuccessful rows distinguish `return` from `failure` scenarios and show reason codes including account-not-found, account-closed, refused-by-bank and timeout. Those test fixtures do not prove a live route or recipient receipt.

### Detail locators · 2026-09-15

- Roles, accepting webhooks, Support enablement and request fields: pinned raw lines 15-64.
- One-off versus token request and SDK/TEST examples: pinned raw lines 66-1044.
- Priority fallback, selected-route response and received/pending example: pinned raw lines 1048-1555.
- Optional one-person review and team approval: pinned raw lines 1559-2125.
- Future-date requirement, incomplete SDK examples, conflicting timezone defaults, one-attempt failure and pre-execution cancellation: pinned raw lines 2129-2148, 2235-2246, 2307-2321, 2385-2401, 2511-2524, 2679-2706.
- Transfer-status webhooks and TEST success/return/failure fixtures: pinned raw lines 2708-2867.

### Related · 2026-09-15

- [[adyen-payouts]] — main Payout Service and payout-lifecycle concept route.

### Related raw API references · 2026-09-15

- [[raw/adyen/docs/payouts/payout-service/pay-out-to-bank-accounts/payout-webhooks/2026-09-15|Payout webhook guide]] — linked status and tracking reference; not separately assessed here.
- [[raw/adyen/docs/payouts/payout-service/pay-out-to-bank-accounts/approve-cancel-payouts/2026-09-15|Approve/cancel payout guide]] — linked review and cancellation reference; not separately assessed here.
- [[raw/adyen/docs/payouts/payout-service/pay-out-to-bank-accounts/transfer-routes/2026-09-15|Bank transfer routes guide]] — linked priority-route reference; not separately assessed here.

## Raw Sources

- [[raw/adyen/docs/payouts/payout-service/pay-out-to-bank-accounts/bank-payout-request/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payouts/payout-service/pay-out-to-bank-accounts/bank-payout-request/2026-09-15|Payout Service third-party bank payout request guide, captured 2026-09-15]]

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

For the API, use credentials with Transfers API roles. POST /transfers requires amount and currency, balanceAccountId, category bank, counterparty.bankAccount and either priority or priorities. The destination owner's date of birth is required only for individuals. The token example uses counterparty.bankAccount.storedPaymentMethodId and accountHolder.reference but omits accountIdentification and both priority fields despite the tables (lines 31, 46–74, 96–116, 825–854).

An ordered priority list permits fallback when a route is unavailable. Requesting one additional review requires team approval. Future execution requires a date within 30 days, sufficient funds and any requested approval. Adyen attempts processing once. Errors produce failed status and a webhook. Cancellation via POST /transfers/cancel is documented before the execution date (lines 1493–1497, 2203–2209, 3008–3033, 3830–3832).

Customer Area users need Initiate third-party transfers and Review Pending Transfers. Use the One-time transfer form, verify the counterparty name, review and initiate. EEA or UK initiation requires SCA approval (lines 32–33, 3834–3876).

HTTP 2XX with an ID confirms request acceptance. Webhooks track authorization and booking or debit. Estimated arrival does not establish bank receipt. Use the country, currency and priority fixtures only for testing (lines 72, 3900–4052).

> [!warning] Contradiction
> Conflict persists between the required API fields and the examples. On 2026-09-15 the table marked priority required and required priorities when priority was absent, although the fallback request supplied only priorities (lines 46–47, 1063–1092). On 2026-12-27 each field is explicitly required when the other is absent (lines 54–55). Both token examples omit both fields and the table-required accountIdentification while showing counterparty.bankAccount.storedPaymentMethodId and accountHolder.reference (2026-09-15 lines 54–62, 585–614 and 2026-12-27 lines 62–70, 825–854). Neither establishes an exemption or instructions for subsequent shopper payments. Both one-off examples omit the table-required accountHolder.reference (2026-09-15 lines 61, 82–99 and 2026-12-27 lines 69, 96–113).
>
> The 2026-09-15 guide described API initiation and Customer Area viewing (lines 15–38, 2708–2712). The 2026-12-27 guide adds Customer Area initiation, two user roles, name verification and mandatory SCA approval for transfers initiated in the EEA or UK (lines 21–40, 3834–3876). This documents another channel without establishing its launch date. API fallback, optional single team review, future processing with one attempt, cancellation before the execution date and webhook tracking remain documented (2026-09-15 lines 1050–1054, 1561–1567, 2125–2148, 2704–2712 and 2026-12-27 lines 1493–1497, 2203–2209, 3008–3033, 3830–3832, 3900–3904).
>
> Both captures require executionDate.date and leave the relationship between the Balance Platform processing timezone and the Europe/Amsterdam field default unclear (2026-09-15 lines 2133–2148 and 2026-12-27 lines 3016–3033). The JavaScript example changed from including a date in Node v30.0.1 to supplying only a timezone in the example labeled v30.0.0 to latest (2026-09-15 lines 2413–2417, 2452–2455 and 2026-12-27 lines 3325–3329, 3367–3380). The incomplete example does not change the date requirement.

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

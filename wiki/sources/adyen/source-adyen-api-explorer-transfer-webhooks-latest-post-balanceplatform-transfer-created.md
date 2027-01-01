---
title: "Adyen Transfer webhooks v4: transfer created event"
type: source
date_ingested: 2026-10-31
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/transfer-webhooks/latest/post/balancePlatform.transfer.created"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/transfer-webhooks/latest/post/balancePlatform.transfer.created/2026-12-27.md"
  - "adyen/api-explorer/transfer-webhooks/latest/post/balancePlatform.transfer.created/2026-09-15.md"
tags: [adyen, webhooks, transfers, balance-platform]
---

## Overview

Adyen sends the POST balancePlatform.transfer.created webhook for fund movements on your platform. It covers incoming and outgoing transfers. The receiver accepts delivery with any HTTP 2xx response. The 200 Success table marks notificationResponse optional. Acceptance does not establish transfer completion or bank receipt (2026-12-27, lines 5–7, 32, 48, 94, 363–371). The inherited title’s v4 designation reflects historical catalog context. Neither the 2026-09-15 nor the 2026-12-27 event page specifies a numeric version (lines 1–7 in each).

## Key takeaways

The body table requires data and environment (test or live). Within data it requires amount, category and status. The amount object requires a three-character ISO currency code and an integer value in minor units. Top-level type and timestamp are optional (lines 11–21, 32, 94, 115–117).

Optional events distinguish accounting, tracing and tracking. Adyen sends transactionId only for accounting events that change the balance. Optional sequenceNumber starts at 1 per transfer and can help restore order (lines 49–69, 93).

A specified execution date must fall within 30 days of the current date. The timezone defaults to Europe/Amsterdam. Until the execution date, status remains received and reason pending (lines 70–72). The booked status example describes deduction from your user's balance account for an outgoing movement (line 94). The wiki’s comparison with the 2026-12-27 balancePlatform.transfer.updated examples shows an outgoing bank payout deduction and an incoming ordinary internal transfer credit (lines 201–297, 369–457). Booking alone does not establish beneficiary-bank receipt.

Under optional data.ultimateParty, the descriptions require fullName for bank transfers and firstName, lastName and type individual for card transfers. The nested reference is required when you include cardIdentification.storedPaymentMethodId (lines 103–112).

> [!warning] Contradiction
> Conflict identified by the wiki in both captures. The 2026-09-15 and 2026-12-27 tables restrict data.referenceForBeneficiary to alphanumeric characters and limit internal references to 80 characters and bank references to 35 characters for IBAN transfers or 15 otherwise. Both show an internal example with hyphens and a bank example with spaces exceeding even 35 characters (both dates, lines 89, 147, 167, 325, 350). The examples establish no exceptions. Both bank examples also omit the optional data.ultimateParty object despite the conditional fullName description (both dates, lines 103–108, 300–362).
>
> The 2026-10-31 wiki generalized the booked deduction example to all transfers and overstated the status examples as distinct stages. Both creation references give deduction from your user's balance account as an example and prescribe no fixed progression (2026-09-15 and 2026-12-27, line 94 in each). The wiki compared the related balancePlatform.transfer.updated references for both dates. Their booked examples show a deduction for an outgoing bank payout and a credit for an incoming ordinary internal transfer (2026-09-15 and 2026-12-27, lines 201–297 and 369–457 in each). Booking alone does not establish beneficiary-bank receipt.
>
> The 2026-10-31 Webhooks caption shortened the event name to transfer.created. Both creation references identify POST balancePlatform.transfer.created. Both describe received for outgoing request creation but also show it on incoming transfers (2026-09-15 and 2026-12-27, lines 5–7, 94, 150–173). The earlier v4 label came from separate catalog context. Neither event page specifies a numeric version (both dates, lines 1–7).
>
> From 2026-09-15 to 2026-12-27, data.category adds grants for capital-grant movements and interest for settlement of accrued business-account interest (line 32 in each). Optional data.events[].type adds tracing alongside accounting and tracking. Both captures already described tracingData (lines 64–67 in each). Optional data.networkReason.namespace adds usAchCorrectionReasonCode for ACH Notifications of Change. December clarifies how namespace identifies the network and reason type, how to interpret code and what description contains (lines 78–81 in each). Required markers, execution-date conditions, status examples, all four test payloads and acknowledgement instructions remain unchanged (both dates, lines 11–117, 119–371). The expanded descriptions establish no rollout date, runtime validation behavior or live eligibility.

## Related

- [[adyen]] · [[adyen-platforms]] · [[adyen-webhooks]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Captured `balancePlatform.transfer.created` incoming webhook reference in the Transfer webhooks catalog, whose separately captured overview is headed v4. Adyen says it sends this event when there are fund movements on a platform. The `POST` heading describes an event delivered to a receiver, not a merchant API operation. This schema spans incoming and outgoing transfer categories, so the event name alone does not prove that funds were booked or reached a bank. See [[adyen]], [[adyen-webhooks]], and [[adyen-platforms]].

### Key takeaways · 2026-09-15

- The request-body table requires top-level `data` and `environment` (`test` or `live`); top-level `type` and `timestamp` are marked optional. Within `data`, `amount` with minor-unit `value` and `currency`, `category`, and `status` are required. The listed categories are `bank`, `card`, `internal`, `issuedCard`, `platformPayment`, and `topUp`; direction, transfer/resource IDs, counterparties, event history and sequence number are optional. Some nested descriptions impose category-specific conditions despite `No` in their table rows: for example, `ultimateParty` full name for bank and individual-name/type details for card. Read the exact nested field context before treating an optional row as universally absent or required.
- `status` describes a transfer result, with examples ranging from `received` (outgoing request created) and `authorised` (funds reserved) to `booked` (deducted from the user's balance account), `refused`, `failed` (counterparty-bank rejection), and `returned` (counterparty-bank return). These are distinct stages. In particular, `booked` is balance-account deduction, not beneficiary-bank receipt. A future execution date leaves status `received` and reason `pending` until that date according to its field description.
- Optional `events` separate `accounting` from `tracking`; an event `transactionId` is sent only for accounting events where the balance changes. The optional transfer `sequenceNumber` starts at 1 and can help restore per-transfer order if webhooks arrive out of order; it is not a delivery-order guarantee. `eventId` is documented only for `issuedCard`. These identifiers and the transfer's `id`, `reference`, and beneficiary reference have different roles.
- The four TEST examples cover incoming internal, initiated on-demand top-up, initiated scheduled top-up, and outgoing external bank transfer. They show `received` status, including a negative `received` register mutation for the outgoing bank example, but are illustrative snapshots rather than proof of later authorization, booking, settlement, or bank receipt. The two top-up examples use different `category` values (`topUp` and `platformPayment`), so they do not establish one universal top-up category mapping.
- The response section says any `2xx` accepts the webhook; optional `notificationResponse` appears in its `200 Success` table. This is receiver acknowledgement, not transfer outcome. The endpoint does not supply delivery, retry, deduplication or signature guarantees. The `latest` route and captured v4 family heading do not prove which version is currently served.

### Detail locators · 2026-09-15

- Event trigger and required envelope/core transfer fields: pinned raw lines 5–21, 32, 93–94, 115–117.
- Transfer categories, optional identities, event/tracking and accounting fields, future execution, status meanings, conditional `ultimateParty` details: `## Parameters` → `### Request body`, lines 22–114.
- Four `## Request examples`: incoming internal lines 121–175; on-demand top-up 177–239; scheduled top-up 241–298; outgoing external bank 300–362.
- `## Responses` → `### 200 Success`, lines 363–371.

### Related · 2026-09-15

- [[source-adyen-api-explorer-transfer-webhooks-latest-overview]] — captured v4 family overview for incoming and outgoing platform transfer webhooks.
- [[adyen-platform-internal-transfers]] — one category-specific flow; this contract also spans other transfer categories.

## Raw Sources

- [[raw/adyen/api-explorer/transfer-webhooks/latest/post/balancePlatform.transfer.created/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/transfer-webhooks/latest/post/balancePlatform.transfer.created/2026-09-15|Captured transfer created webhook reference (2026-09-15)]]

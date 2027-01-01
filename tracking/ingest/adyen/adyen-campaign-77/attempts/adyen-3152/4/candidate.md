---
title: "Adyen Transfer webhook: transfer updated"
type: source
date_ingested: 2026-10-31
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/transfer-webhooks/latest/post/balancePlatform.transfer.updated"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/transfer-webhooks/latest/post/balancePlatform.transfer.updated/2026-12-27.md"
  - "adyen/api-explorer/transfer-webhooks/latest/post/balancePlatform.transfer.updated/2026-09-15.md"
tags: [adyen, webhooks, transfers, balance-platform]
---

## Overview

Adyen sends POST balancePlatform.transfer.updated when a transfer changes status. Use data.id when present to track the original transfer in the balancePlatform.transfer.created webhook. The December 27, 2026 Transfer webhooks reference uses latest without specifying a numeric version for the updated event (lines 1–9, 79).

## Key takeaways

The request table requires data, environment (test or live), data.amount with three-character ISO currency and integer minor-unit value, data.category and data.status. The outer type, timestamp, data.id and event history are optional (lines 13–34, 52, 79, 96, 117–119).

Read data.status as the transfer result and data.events[].status as an individual event’s status. Optional data.sequenceNumber starts at 1 per transfer and can help reconstruct order. Only balance-changing accounting events can carry transactionId (lines 52–69, 95–96).

An execution date must fall within 30 days of the current date. The timezone defaults to Europe/Amsterdam. Until execution day, status remains received and reason remains pending (lines 72–74).

Test examples show outgoing bank payout booking as a deduction and incoming ordinary internal booking as a credit. The wiki flags conflicting bank direct-debit statuses, unlisted FRST values and beneficiary references outside the documented character or length limits (lines 49, 91, 96, 187, 201–762, 1330).

The receiver accepts delivery with any HTTP 2xx. The 200 response lists notificationResponse as optional (lines 1371–1379).

> [!warning] Contradiction
> Conflict identified by the wiki in both captures. On 2026-09-15 and 2026-12-27, directDebit-cancelled shows nested cancelled and outer refused, while directDebit-failed shows nested refused and outer cancelled (both captures, lines 573–667 and 669–762). The booked bank direct-debit example has matching booked statuses (both, lines 546, 561). All three bank direct-debit examples use FRST, absent from the listed sequence types OneOff, First, Recurring and Final (both, lines 49, 506, 618, 714). The separate internalDirectDebit examples omit FRST (both, lines 764–942).
>
> The wiki also finds a discrepancy in data.referenceForBeneficiary. Both 2026-09-15 and 2026-12-27 specify alphanumeric characters and maximum lengths of 80 for internal transfers, 35 for bank transfers to an IBAN and 15 for other bank transfers (line 91 in each). Both show bank payout references containing spaces and exceeding 35 characters, and internal references containing hyphens (lines 187, 285, 359, 449 in each). December’s additional refused payout also contains spaces (line 1330). These illustrative values establish no exception to the documented restrictions.
>
> The 2026-10-31 transfer-updated wiki chapter correctly presented status examples and scoped its deduction conclusion to a bank payout. The unqualified statement that booking means deduction appeared in the separate 2026-10-31 transfer-created chapter. Both updated references illustrate a source-account deduction for an outgoing bank payout and a target-account credit for an incoming ordinary internal transfer (2026-09-15 and 2026-12-27, lines 96, 201–297, 369–457). Generalizing the deduction example across directions would be misleading.
>
> The Webhooks captions added on 2026-10-31 described the 2026-09-15 captures. The updated-event caption overstated the instruction to use the sequence number. The October transfer-updated chapter correctly described it as optional. Both captures describe an ordering aid without prescribing a mandatory check (line 95 in each). The neighboring created-event caption shortened the name to transfer.created. Both updated references identify the original webhook as balancePlatform.transfer.created (lines 5–7 in each).
>
> On 2026-09-15, line 34 listed six transfer categories. On 2026-12-27, line 34 adds grants for capital grant movements and interest for settlement of accrued business-account interest. December line 69 adds tracing to September line 69’s accounting and tracking event types. Both already described data.events[].tracingData and data.tracing (lines 66, 97). December lines 80–83 explain how the namespace identifies the network and reason type and add usAchCorrectionReasonCode for an ACH Notification of Change to September’s four namespaces (lines 80–83).
>
> December adds a test outgoing bank payout refused with reason notEnoughBalance (lines 1283–1370). September went directly from the scheduled top-up example to responses (lines 1278–1290). The unchanged refusal description names transfer-limit and transaction-rule violations (both, line 96), leaving the additional example reason unexplained. The trigger, required fields, earlier examples and any-2xx acceptance instruction remain unchanged (both, lines 5–23, 34, 96, 117–1281, September lines 1282–1290 and December lines 1371–1379). The documented additions establish neither rollout dates nor live eligibility or outcomes.

## Related

- [[adyen]] · [[adyen-platform-internal-transfers]] · [[adyen-platforms]] · [[adyen-webhooks]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Captured incoming `balancePlatform.transfer.updated` Transfer webhook reference. Adyen sends it when a transfer's status changes. Use `data.id` to correlate with the original transfer in `balancePlatform.transfer.created`; `data.status` is the transfer result, while each `data.events[].status` describes an individual event. The captured `latest` URL is not a fixed version.

### Key takeaways · 2026-09-15

- The schema requires the top-level `data` and `environment` fields. Within `data`, `amount` (with required `currency` and minor-unit `value`), `category`, and `status` are marked required; `data.id`, outer `type`, `timestamp`, event history and other details are marked optional in the table. The prose nevertheless directs correlation by `data.id`. Category values include bank, card, internal, issuedCard, platformPayment and topUp.
- `data.status` examples distinguish `received` request creation, `refused` Adyen rejection, `authorised` reservation, `booked` balance-account deduction, `failed` counterparty-bank rejection and `returned` counterparty-bank return. The event list can contain accounting/tracking events, mutations and transaction IDs; a transaction ID is described as sent only for accounting events where the balance changes. `eventId` is only included for issuedCard category.
- Optional `sequenceNumber` increases per transfer and can help restore event sequence if webhooks arrive out of order. This does not make arrival ordered. `referenceForBeneficiary` is described as carried in related transfer webhooks for source/recipient tracking; it is distinct from internal `reference`.
- The TEST examples illustrate outgoing bank payout authorisation and booking; an ordinary internal incoming target-account leg at authorised and booked stages (raw lines 299–457); a separate incoming/outgoing internal-direct-debit booked pair (raw lines 764–942); other direct-debit cases; and authorised/captured top-ups. A bank payout's `booked` status means source balance-account deduction, not beneficiary-bank receipt. The top-up examples show balance-account credit at `captured`, but do not establish external bank debit finality.
- **Example conflicts:** `directDebit-cancelled` has nested event `cancelled` but outer `data.status: refused` (raw lines 573–667). `directDebit-failed` has nested event `refused` but outer `data.status: cancelled` (669–762). Both use `sequenceType: FRST` although the table lists `OneOff`, `First`, `Recurring`, `Final` (line 49). Do not normalize these examples into a single state or enum.
- The response says any HTTP `2xx` accepts the webhook. The source does not establish event-specific retry, deduplication, signature verification or bank-credit finality.

### Detail locators · 2026-09-15

- Trigger, correlation and status semantics: raw lines 5–9, 79, 95–96.
- Full schema and conditional fields: raw lines 13–119.
- Bank payout and internal transfer examples: raw lines 121–457.
- Direct-debit examples and conflicts: raw lines 459–762; internal direct debit examples: 764–942.
- On-demand and scheduled top-up examples: raw lines 944–1281.
- Acknowledgment: raw lines 1282–1290.

### Related · 2026-09-15

- [[adyen]]; [[adyen-webhooks]]; [[adyen-platforms]]; [[adyen-platform-internal-transfers]].

## Raw Sources

- [[raw/adyen/api-explorer/transfer-webhooks/latest/post/balancePlatform.transfer.updated/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/transfer-webhooks/latest/post/balancePlatform.transfer.updated/2026-09-15|2026-09-15 captured API Explorer reference]]

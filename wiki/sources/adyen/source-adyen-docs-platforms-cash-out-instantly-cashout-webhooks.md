---
title: "Adyen Platforms cashout webhooks"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/cash-out-instantly/cashout-webhooks"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/platforms/cash-out-instantly/cashout-webhooks/2026-12-27.md"
  - "adyen/docs/platforms/cash-out-instantly/cashout-webhooks/2026-09-15.md"
tags: [adyen, platforms, cashout, transfers, webhooks]
---

## Overview

The December 27, 2026 Adyen for Platforms guide explains how a platform tracks separate transfers when it requests early access to sales funds for a user. The platform must configure its server to receive and accept webhooks and subscribe to Transfer and Transaction webhooks in Customer Area (lines 21–39, 82–88).

## Key takeaways

Identify transfers by data.category, data.direction and data.type. Successful cashout funding credits the user's balance account through an incoming internal cashoutFunding transfer. A specified fee adds an outgoing internal cashoutFee debit. A specified transfer instrument adds an outgoing bank transfer of type bankTransfer. Repayment is an outgoing internal cashoutRepayment debit (lines 43–76, 452, 744, 1036, 1463).

The test payout shows instant priority. Booking records the balance-account debit. A separate update reports data.tracking.status as credited while data.status remains booked (lines 1036–1043, 1197–1202, 1306–1345, 1447–1455).

The fee narrative names the platform's liable balance account, but the booked example gives CashOutFunding as the counterparty ID (lines 892–897, 974–976). The repayment overview places the trigger at scheduled settlement. The detailed example distinguishes creation on cashout day from deduction at settlement. Its authorised and booked samples retain balancePlatform.transfer.created and data.status received despite advancing accounting events (lines 26, 1463, 1535–1609, 1613–1712).

> [!warning] Contradiction
> Conflict within both captures persists over repayment timing and webhook fields. The overview places the trigger at scheduled settlement, while the detailed section describes creation on cashout day and deduction at settlement. The authorised and booked narratives name balancePlatform.transfer.updated, but both samples retain balancePlatform.transfer.created and data.status received (2026-09-15 lines 24, 1130, 1202–1276, 1280–1379 and 2026-12-27 lines 26, 1463, 1535–1609, 1613–1712).
>
> The test POST /btl/v4/cashouts example changed. On 2026-09-15 it used counterparty.transferInstrumentId and included description and referenceForBeneficiary (lines 91–113). On 2026-12-27 it uses top-level transferInstrumentId and omits those two descriptive fields (lines 95–113). The added SDK examples also set the instrument directly on the request (lines 147–155, 190–199, 248–257, 293–302, 335–345, 359–375, 389–405, 436–445). The booked and credited payout webhook examples still use data.counterparty.transferInstrumentId (2026-09-15 lines 908–910, 1051–1053 and 2026-12-27 lines 1241–1243, 1384–1386). The example revision establishes neither a change to accepted API fields nor a webhook schema migration.
>
> The 2026-10-18 summary described the transaction notification as arriving after booking. Both guides associate it with the debit or credit without prescribing delivery order or a mandatory or optional sequenceNumber check (2026-09-15 lines 26–37, 180, 267–272, 370 and 2026-12-27 lines 28–39, 513, 600–605, 703).

## Related

- [[adyen]] · [[adyen-platforms]] · [[adyen-webhooks]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 capture of Adyen's Platforms cashout webhook guide explains the transfer and transaction events produced by a cashout request for a platform user. The source uses a test example of advancing a user's EUR 1,000 sales funds before scheduled settlement, with an optional EUR 10 fee and optional payout to that user's transfer instrument. It describes balance-platform events, not the legacy Online Payouts Payout API or POS cashout. See [[adyen]], [[adyen-platforms]], and [[adyen-webhooks]].

### Key takeaways · 2026-09-15

- **Four separate transfer legs:** Cashout funding is an incoming internal transfer crediting the user's balance account (`cashoutFunding`). A specified fee creates an outgoing internal debit (`cashoutFee`). A specified transfer instrument creates an outgoing bank-category payout from the user's balance account (`bankTransfer`, with `categoryData.priority: instant` in the example). Cashout repayment is an outgoing internal debit (`cashoutRepayment`). The detailed section says its transfer request is created on cashout day and the amount is deducted when the original sales funds settle; the opening instead says the repayment transfer is triggered on that scheduled settlement date. This snapshot does not establish a universally reliable creation or trigger time. These are distinct transfer objects, not four states of one payout.
- **Webhook setup and identification:** The server must receive and accept webhooks, and the platform must subscribe to Transfer and Transaction webhooks in Customer Area. The guide uses `balancePlatform.transfer.created`, `balancePlatform.transfer.updated`, and `balancePlatform.transaction.created`. Identify the four legs using `category`, `direction`, and `type`; the transfer's `data.id`, `sequenceNumber`, `reference`, balance-account/account-holder fields, and a booked event's `transactionId` are shown in sample payloads. The user's balance account is the source or destination of each described leg; the optional payout counterparty is the user's transfer instrument.
- **Status and money movement:** The examples show received, authorised, and booked transfer stages. A transaction.created event describes the corresponding balance-account debit or credit after booking. For the optional bank payout, a later transfer.updated sample has `tracking.status: credited` for the transfer instrument; the earlier booked balance-account debit alone does not show this later tracking event. Even the provider's credited tracking in this test example is not independent evidence that a particular beneficiary bank received funds. This page gives no failed/returned payout or retry sequence; use the separate payout-webhook documentation and actual operation evidence for those outcomes.
- **Sample qualification and conflicts:** The EUR 1,000/10 fee, January 1–3 timeline, IDs, priority, and dates are illustrative test data, not universal timing, availability, or destination guarantees. The cashout-repayment narrative calls its authorised/booked notifications `transfer.updated`, but the adjacent sample payloads retain outer `type: balancePlatform.transfer.created` and `status: received` even as nested accounting events progress. Read actual envelope and event fields for a real webhook rather than treating those examples as a consistent top-level state machine. The fee narrative says its value date represents transfer to the platform's liable balance account, while the booked sample's counterparty is `CashOutFunding`; this sample does not establish a universal liable-account ID or ownership conclusion. This Platforms TEST `/btl/v4/cashouts` example nests `transferInstrumentId` under `counterparty` (pinned raw lines 91–113), while the otherwise closely parallel [[source-adyen-docs-marketplaces-cash-out-instantly-cashout-webhooks|Marketplace cashout-webhook]] TEST example puts `transferInstrumentId` at the top level (its pinned raw lines 91–109). These snapshots do not establish which request shape is accepted for a particular integration, API version, or environment; confirm against the relevant request contract.

### Detail locators · 2026-09-15

- Four legs, event types, subscription prerequisites, and `category`/`direction`/`type` identifiers: pinned raw lines 19–74.
- Test request and January sales/settlement scenario: pinned raw lines 78–115.
- Funding transfer and transaction examples: pinned raw lines 117–408.
- Fee debit narrative, value date, and transaction examples: pinned raw lines 409–700.
- Optional bank payout's received/authorised/booked, transaction, and later credited tracking examples: pinned raw lines 701–1127.
- Repayment timing and contradictory outer envelope/status in the authorised and booked samples: pinned raw lines 1128–1420.

### Related · 2026-09-15

- [[adyen-platforms]] — current Platforms integration and balance-account context.
- [[adyen-webhooks]] — general webhook handling and event scope.

## Raw Sources

- [[raw/adyen/docs/platforms/cash-out-instantly/cashout-webhooks/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/cash-out-instantly/cashout-webhooks/2026-09-15|Adyen Webhooks for cashouts, captured 2026-09-15]]

---
title: "Adyen Marketplace on-demand payouts"
type: source
date_ingested: 2026-10-21
original_format: webpage
canonical_url: "https://docs.adyen.com/marketplaces/custom-payouts/on-demand-payouts"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/marketplaces/custom-payouts/on-demand-payouts/2026-12-27.md"
  - "adyen/docs/marketplaces/custom-payouts/on-demand-payouts/2026-09-15.md"
tags: [adyen, marketplaces, platforms, custom-payouts, bank-transfers]
---

## Overview

The 2026-12-27 Adyen Marketplaces guide covers off-schedule payouts from a balance account to the user's verified bank account through Customer Area or Transfers API POST /transfers. Regional bank transfer cutoffs affect expected arrival. Third-party transfers require a separate business account route and additional verification (lines 17–29, 48–62).

## Key takeaways

The marketplace needs an Adyen for Platforms integration, the applicable initiation role, transfer webhook setup and Support configuration. The user needs sendToTransferInstrument, verified per instrument from LEM API v3 (lines 31–46).

In Customer Area, select Move funds > One-time transfer, enter the required details including transfer date and counterparty account holder, review them and select Initiate transfer (lines 1726–1756).

The API tries the first listed priority and then the next available priority if that route is unavailable. Optional review requires one team approval (lines 432–438, 870–878, 1283–1289). Future execution requires a date within 30 days despite omissions in several SDK examples. For a future API payout, Adyen checks funds and any required approval between 00:00 and 03:00 on the execution date, by default in the balance platform time zone. This window covers those checks and gives no settlement guarantee. Adyen attempts processing once and reports failure by webhook (lines 1293–1314, 1374–1375, 1697–1699).

Request acceptance and source debit do not establish bank receipt. A bank return can block subsequent payouts. For a bank return, never retry a final code. Retry only recommended codes. When a prior return blocks the destination, warn the user and update their bank details through Hosted Onboarding or PATCH `/transferInstruments/{id}` to remove the block before a permitted new on-demand payout (lines 428, 1789–1800, 1810–1838).

> [!warning] Contradiction
> Conflict within the 2026-12-27 future-date examples affects how to construct the request. On 2026-09-15, the table required executionDate.date within 30 days and the curl example included it (lines 940–944, 965–968). On 2026-12-27, the table retains that requirement and curl, Python and Ruby include the date (lines 1310–1314, 1337–1340, 1629–1632, 1664–1667), but the new Java, PHP, C#, JavaScript, Go and TypeScript examples set only the timezone in executionDate (lines 1374–1375, 1420–1422, 1483–1486, 1536–1538, 1582–1584, 1697–1699). The examples do not establish that the date is optional. The fixed 2025 example date predates both captures.
>
> On 2026-09-15, Customer Area used Transfer funds followed by Transfer funds > Yes, Transfer and directed the operator to check booking (lines 50–78). On 2026-12-27, it uses Move funds > One-time transfer, explicitly requires transfer date and counterparty account holder, and directs the operator to Review, Initiate transfer and check status (lines 1726–1756). Both captures distinguish a planned debit from a completed debit. More precisely than the earlier summary, sequenceNumber counts webhooks sent for the transfer including the current one. Neither capture prescribes an ordering check (2026-09-15 lines 986–1001, 2026-12-27 lines 1785–1800).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2020-modified Marketplace-path guide, captured 2026-09-15, describes triggering an off-schedule bank payout from a user's balance account to that user's verified transfer instrument through Customer Area or Transfers API `POST /transfers`. It is a modern [[adyen-platforms]] flow from [[adyen]], not a third-party bank transfer: that separate route uses Adyen business accounts and additional verification (raw lines 15–27, 46–48). Regional/method cutoff times affect expected bank arrival; this guide does not promise an arrival time.

### Key takeaways · 2026-09-15

- Prerequisites are an Adyen for Platforms integration; the Transfers API `TransferService Webservice Initiate role` for API calls or Customer Area `Initiate payouts to transfer instruments` role for that route; accepted transfer webhooks; an allowed `sendToTransferInstrument` capability; and Support enablement of transfers for the source balance account plus a default transfer description (raw lines 29–44). From LEM API v3, capability verification is per transfer instrument, independent of the legal entity's other instruments. Calculate available transfer routes before a request as recommended, because country, currency and counterparty constrain priority availability.
- The bank-category request identifies the debited source `balanceAccountId`, amount/currency, destination `counterparty.transferInstrumentId` linked to the account holder's legal entity, and transfer `priority`, which affects speed and fees (raw lines 99–112). Internal `reference`, recipient-facing `description` and `referenceForBeneficiary` serve distinct purposes; Customer Area gives beneficiary-reference maxima of 35 characters for IBAN and 15 otherwise, while description limits depend on country and priority (lines 70–74, 110–112). The Customer Area EUR 150 Instant and API EUR 600 Fast examples are illustrative and test scoped (lines 82–97, 114–141).
- HTTP 2XX with a transfer ID confirms the transfer request, not debit or bank credit (raw line 436). A list of `priorities` lets Adyen try the next available route if the earlier priority has no route; this is route selection within that request, not a retry policy for a returned or failed payout (lines 440–446, 474–538). Its sample response remains `status: received`, `reason: pending`.
- Optional `review.numberOfApprovalsRequired` currently permits `1`, and a team member must approve before Adyen continues processing (raw lines 542–550, 916–921). A future `executionDate.date` must be within 30 days in ISO YYYY-MM-DD; optional timezone uses a tz identifier with `Europe/Amsterdam` stated as default. The guide separately describes a 00:00–03:00 processing window based by default on the Balance Platform timezone (lines 925–944). A future-dated request remains `received/pending` until funds and any approval are checked; Adyen attempts processing once, and an error such as insufficient funds ends `failed` with a webhook. Before that date, a separate `/transfers/cancel` request can cancel it (lines 929–978).
- Use transfer-created/updated and transaction-created webhooks, with Customer Area, to track status and balance-account debit; `sequenceNumber` counts transfer updates and the event array retains earlier events (raw lines 980–1003). A prior bank return can block later payouts with `1063_101`; inspect return reason, do not retry final return codes, and retry only where recommended. The page's corrective route updates the user's bank details through Hosted Onboarding or LEM transfer instrument API before a new on-demand payout attempt (lines 1011–1039).

### Detail locators · 2026-09-15

- Roles, capability, Support setup, cutoff and route preparation: raw lines 19–44. Customer Area/request field definitions and versioned test SDK examples: lines 46–436.
- Priority fallback and pending response: raw lines 440–538; one-person review and versioned test examples: lines 542–921.
- Future execution, one-attempt failure, cancellation, status webhooks and returned-bank-account block: raw lines 925–1039.

### Evidence boundary · 2026-09-15

The source balance account belongs to the user's platform balance structure and the counterparty is that user's transfer instrument; it does not authorize sending to arbitrary third parties. A request ID, `received/pending` response, booked debit or illustrative instant priority does not prove the beneficiary bank received funds. The page lists a scheduled-payout `balanceAccountSweepExecution` webhook among payout updates (raw line 992); treat that route as scheduled-payout context rather than proof of this on-demand transfer. The described date/timezone defaults and role availability are dated snapshot guidance, not live configuration evidence. Keep this Transfers API flow separate from [[adyen-payouts|legacy Online Payout API]] and Classic Platforms payouts.

### Related · 2026-09-15

- [[adyen-platforms]] — current marketplace/platform integration.
- [[adyen-platform-internal-transfers]] — different balance-to-balance movement.
- [[adyen-payouts]] — separate legacy Online Payout API concept.

## Raw Sources

- [[raw/adyen/docs/marketplaces/custom-payouts/on-demand-payouts/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/marketplaces/custom-payouts/on-demand-payouts/2026-09-15|Pinned Marketplace on-demand payout guide, captured 2026-09-15]]

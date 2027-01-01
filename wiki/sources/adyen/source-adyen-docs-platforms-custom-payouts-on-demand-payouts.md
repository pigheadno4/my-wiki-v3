---
title: "Adyen for Platforms on-demand payouts"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/custom-payouts/on-demand-payouts"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/custom-payouts/on-demand-payouts/2026-12-27.md"
  - "adyen/docs/platforms/custom-payouts/on-demand-payouts/2026-09-15.md"
tags: [adyen, platforms, custom-payouts, transfers-api, bank-transfers]
---

## Overview

The December 27, 2026 Adyen for Platforms guide covers off-schedule payouts from a user's balance account to their verified bank account. For users sending funds to third-party bank accounts, it separately describes offering business accounts with additional verification. Regional cutoffs affect expected arrival (lines 17–29, 56–71).

## Key takeaways

Support enables source-account transfers and configures the platform's default description. The user needs sendToTransferInstrument, verified per instrument from LEM API v3. The guide specifies separate API and Customer Area roles, Transfer webhook subscription and server acceptance (lines 37–46).

Use POST /transfers with amount, source balanceAccountId, bank category, linked counterparty.transferInstrumentId and priority. With multiple priorities in the API request, Adyen tries the first listed priority. Only if that route is unavailable does Adyen automatically retry using the next available priority in the list. Optional team review requires one approval (lines 81–92, 459–465, 897–905, 1316).

For future API execution, supply executionDate.date within 30 days despite incomplete SDK examples. Adyen checks funds and any required team approval on the execution date and attempts processing once (lines 1320–1341, 1401–1412). In Customer Area, use Move funds > One-time transfer, enter the required date and account details, review and initiate (lines 1753–1783).

Booking means debit and dispatch. Track status through Customer Area or webhooks. Bank receipt remains unconfirmed (lines 68–73, 1806–1827). Retry only recommended return codes and never retry final returns. For block 1063_101, update the user's bank details before using the on-demand process again (lines 1837–1865).

> [!warning] Contradiction
> Conflict within the 2026-12-27 future-date examples. On 2026-09-15, the API table required executionDate.date within 30 days in YYYY-MM-DD format and curl supplied a date (lines 965–971, 992–995). On 2026-12-27, the requirement remains and the guide explicitly directs the platform to verify an HTTP 2XX response containing payout details and executionDate (lines 1333–1341, 1749). Curl, Python and Ruby include an illustrative 2025 date (lines 1364–1367, 1656–1659, 1691–1694). Java, PHP, .NET, JavaScript, Go and TypeScript set only the timezone (lines 1401–1402, 1447–1449, 1510–1513, 1563–1565, 1609–1611, 1724–1726). Supply a valid future date. Neither the omissions nor the expired example date override the table.
>
> Correction to the summary of the 2026-09-15 capture. It described 00:00–03:00 as a processing window. Both 2026-09-15 lines 956–963 and 2026-12-27 lines 1324–1331 place Adyen's funds and applicable team-approval checks in that window, using the Balance Platform time zone by default. Processing follows successful checks. Neither capture promises processing or booking by 03:00. Both retain one processing attempt and allow cancellation through POST /transfers/cancel before the execution date (2026-09-15 lines 963, 1005 and 2026-12-27 lines 1331, 1751).
>
> The 2026-09-15 Customer Area procedure used Transfer funds and Yes, Transfer with source and instrument IDs (lines 79–105). The 2026-12-27 procedure uses Move funds > One-time transfer, explicitly requires a transfer date and counterparty account holder, then calls for Review and Initiate transfer (lines 1757–1783). The form states no 30-day limit.
>
> The 2026-09-15 European character tables included Bulgarian BGN regular and wire entries (lines 1076–1087). The 2026-12-27 European tables start with the Czech Republic and omit Bulgaria (lines 1875–1967). This leaves those BGN limits undocumented here without establishing withdrawal of payout support.
>
> Both captures distinguish balancePlatform.transfer.created for an expected debit from balancePlatform.transaction.created for an actual debit. The balancePlatform.transfer.updated payload's sequenceNumber counts webhooks sent for that transfer, including the current one. Neither capture prescribes a mandatory or optional ordering check (2026-09-15 lines 1017–1028 and 2026-12-27 lines 1816–1827).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen for Platforms guide explains an off-schedule payout from a user's source balance account to that user's verified bank-account transfer instrument, initiated in Customer Area or with Transfers API `POST /transfers`. It concerns a bank-category payout to the user's own instrument. The opening separately routes third-party bank transfers through Adyen business accounts and additional verification. A created, accepted, authorized or booked transfer in this guide is not proof that the beneficiary bank credited the account. [[adyen]] [[adyen-platforms]]

### Key takeaways · 2026-09-15

- **Prerequisites and identities:** the guide requires Adyen for Platforms, a Transfers API credential with `TransferService Webservice Initiate role` for API use, the Customer Area `Initiate payouts to transfer instruments` role for that route, accepted Transfer webhooks, and the user's allowed `sendToTransferInstrument` capability. From LEM API v3 the capability is verified per transfer instrument. Support must enable transfers for the source balance account and configure the platform's default transfer description. The target instrument must be linked to the account holder's legal entity.
- **Request shape and route:** choose a source `balanceAccountId`, amount with currency, `category: bank`, target `counterparty.transferInstrumentId`, and transfer priority. The priority affects speed and fees; supported routes and regional cutoff times affect expected arrival. The page recommends calculating available routes first. Internal `reference`, bank-facing `description`, and `referenceForBeneficiary` serve distinct purposes. Character limits and statement visibility vary by counterparty location, currency and priority; inspect the raw tables before constructing a description.
- **Stages and evidence:** Adyen checks capability and its reviews, with optional platform-team review, then authorizes and books the transfer. Booking deducts the user's balance account and sends funds to the transfer instrument. HTTP 2XX with a transfer ID confirms request creation, while the sample fallback response still has `status: received` and `reason: pending`. Transfer-created/updated and transaction-created webhooks, plus Customer Area, carry later status and debit evidence. Neither those stages nor the illustrative samples prove beneficiary-bank receipt.
- **Priority fallback and approval:** a `priorities` list lets Adyen try the first route and automatically try the next available priority if unavailable; this is fallback within the request, not a general instruction to resubmit. An optional `review.numberOfApprovalsRequired` currently permits only `1`; a team member must approve before processing. Failed required reviews fail the payout.
- **Future date and failure:** `executionDate.date` must be within 30 days and ISO `YYYY-MM-DD`; the optional timezone uses a tz identifier, with `Europe/Amsterdam` stated as its default. The page says a future-dated payout stays `received/pending` until execution, when funds and any team approval are checked. Adyen attempts processing once; insufficient funds or another error leaves it `failed` and produces a webhook. Cancellation is routed to a separate guide before execution. The described 00:00–03:00 processing window depends on the Balance Platform timezone by default.
- **Returned-bank-account warning:** a previous bank return can block later transfers with error `1063_101`. Some return reasons are temporary while others are final; read the webhook return reason and do not retry a final one. The guide proposes updating bank details and then using the on-demand process again for this block. That guidance is conditional, not a blanket retry for a pending or failed payout.
- **Snapshot/sample limits:** the curl/SDK samples target the test environment and cite different library versions; the Customer Area EUR 150 Instant example differs from the EUR 600 Fast API samples. The Customer Area text gives beneficiary-reference maxima of 35 characters for IBAN or 15 otherwise, whereas later currency/priority tables list an 80-character accepted maximum for many routes and separate statement visibility; consult the applicable current route/schema before use. No sample establishes live eligibility or bank receipt.

### Detail locators · 2026-09-15

- Raw lines 15–44: on-demand scope, third-party business-account distinction, cutoff, roles, capability, Support setup and route recommendation.
- Raw lines 46–71: request, capability, review, authorization, booking and webhook stages.
- Raw lines 73–139: Customer Area and API fields, source/target identities, references and visible limit conflict; lines 141–463 hold versioned test examples and HTTP response boundary.
- Raw lines 467–565: priority-list fallback and illustrative `received/pending` response.
- Raw lines 569–948: optional one-person additional review and versioned test examples.
- Raw lines 952–1005: future execution date, timezone, one processing attempt, failure and cancellation route.
- Raw lines 1007–1066: transfer/transaction status events and returned-bank-account block/retry qualifications.
- Raw lines 1068–1245: country, currency and priority-specific description/reference character acceptance and statement visibility, including zero-visibility cases.

### Related · 2026-09-15

- [[source-adyen-docs-platforms-manage-transfer-instruments]] — user's bank-account instrument and verification context.
- [[source-adyen-docs-platforms-verification-overview-capabilities]] — capability status context.
- [[adyen-payouts]] — legacy Online Payout API concept; this page uses Transfers API.

## Raw Sources

- [[raw/adyen/docs/platforms/custom-payouts/on-demand-payouts/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/custom-payouts/on-demand-payouts/2026-09-15|On-demand payouts snapshot, fetched 2026-09-15]]

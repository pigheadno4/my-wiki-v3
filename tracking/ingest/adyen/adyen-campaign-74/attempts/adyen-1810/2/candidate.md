---
title: "Adyen Payout Service on-demand bank payouts"
type: source
date_ingested: 2026-10-21
original_format: webpage
canonical_url: "https://docs.adyen.com/payouts/payout-service/getting-paid/on-demand-payouts"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payouts/payout-service/getting-paid/on-demand-payouts/2026-12-27.md"
  - "adyen/docs/payouts/payout-service/getting-paid/on-demand-payouts/2026-09-15.md"
tags: [adyen, payout-service, balance-platform, on-demand-payouts, transfers]
---

## Overview

The 2026-12-27 Adyen Payout Service guide covers on-demand payouts outside a regular schedule from a balance platform’s source balance account to a verified bank account. Regional bank cutoffs affect arrival, and payout priority affects speed and fees (lines 19–38, 46–50, 856–862).

## Key takeaways

Configure webhook reception and contact Support for a default transfer description. Adyen recommends calculating available routes before submission. The listed Customer Area roles concern sweep configurations (lines 29–34).

Under Balances > Transfers, select the platform and Move funds > One-time transfer. Enter the amount and currency, transfer date, counterparty type Transfer instrument, receiving account holder, their instrument, source balance account and priority. Select Review, verify the details and select Initiate transfer (lines 845–871).

POST /transfers requires amount, source balanceAccountId, category set to bank, counterparty.transferInstrumentId linked to the account holder’s legal entity, and priority. If the platform requests an additional review, one team member must approve before processing continues (lines 42–53, 420–428, 833–839).

Track status in Customer Area or listen to and acknowledge webhooks. Neither request acceptance nor a source debit establishes bank receipt (lines 416, 871, 894–914). After a bank return, retry only when the reason code recommends it. Never retry a final status (lines 924–952).

> [!info] Documentation changes
> On 2026-09-15, Customer Area directed operators to select Transfer funds, enter source and destination IDs, confirm with Transfer funds > Yes, Transfer and check whether the transfer was booked (lines 42–66). On 2026-12-27, the guide directs operators to Move funds > One-time transfer, explicitly requires a transfer date and counterparty account holder alongside the other payout details, and directs them to select Review, verify the details, select Initiate transfer and check status (lines 845–871). Today and Instant are example selections (lines 875–892). Both captures describe request creation. The revised wording does not establish that booking checks disappeared.
>
> December presents the API first and revises the TEST SDK examples. The ordinary and additional-review .NET examples changed from v27.0.0 and v22.0.0 respectively to examples labeled v34.0.0 to latest using TransferFundsAsync (2026-09-15 lines 38–46, 87–89, 210–254, 560–610 and 2026-12-27 lines 38–42, 170–232, 560–628, 841–849). Both captures retain the same required API fields, optional single additional approval, Customer Area or webhook tracking, and restrictions on retry after a return (2026-09-15 lines 89–100, 428–436, 801–829, 854–867 and 2026-12-27 lines 42–53, 420–428, 833–839, 894–914, 939–952).

## Related

- [[adyen]] · [[adyen-financial-products]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2020-modified guide, captured 2026-09-15, describes **Payout Service** on-demand payouts outside a regular schedule: funds move from a balance-platform source balance account toward an account holder's linked transfer instrument, such as a verified bank payout account. A platform can create a request in Customer Area or use Transfers API `POST /transfers`. This is a modern balance-platform bank-transfer path, distinct from the legacy Online Payout API and from an internal balance-account transfer. Request creation or HTTP acceptance does not prove source booking or beneficiary-bank receipt. [[adyen]] [[adyen-financial-products]]

### Key takeaways · 2026-09-15

- The stated integration prerequisite is an Adyen balance platform. For the Customer Area route, the requirements table lists **Configure scheduled payouts** and **Initiate payouts to transfer instruments** roles, although its label says “manage sweep configurations”; do not infer the same human UI roles are an API credential contract. Configure a webhook-receiving server, contact Support to configure a default transfer description, and consider regional bank cutoffs. Calculating available transfer routes before submission is a **recommendation** to reduce delay/failure risk, not listed as a required request field. See raw lines 17-36.
- Customer Area selection names the source balance account, counterparty type `transferInstrument`, destination transfer-instrument ID, currency, amount and priority. The API field table marks `amount`, `balanceAccountId`, `category: bank`, `counterparty.transferInstrumentId` and `priority` required. The destination instrument must be linked to the account holder's legal entity. Priority affects speed **and fees**; optional `reference` stays internal, while `referenceForBeneficiary` is sent to the recipient and transfer webhooks. Description/beneficiary reference limits depend on bank geography, instrument and priority. See raw lines 40-66 and 87-100.
- Customer Area confirmation creates a **payout request**; its Transfers tab is then used to check whether the transfer was booked. The API describes an HTTP 2XX response with a transfer request `id`, not bank credit. The EUR 150 “Instant” Customer Area example and `amount.value: 60000`, EUR, `fast` TEST API v4 example are separate illustrations, not evidence of an instant arrival or a single reconciled transfer. See raw lines 64-85, 106-126 and 424.
- An optional API `review` can request **one** additional approval with `review.numberOfApprovalsRequired: 1`; a team member must approve before Adyen continues processing. HTTP 2XX after requesting review does not show that the review occurred or funds moved. See raw lines 428-436 and 801-807.
- Track the request through Customer Area or `balancePlatform.transfer.created`/`updated` status events and `balancePlatform.transaction.created` for a balance-account deduction; acknowledge webhooks. These are distinct event grains, and a source debit is not beneficiary-bank receipt. See raw lines 809-831.
- The sample 422/`1063_101` block follows one or more prior bank returns. The page distinguishes retryable **temporary** return reasons from **permanent/final** reasons; it expressly says **do not retry** a final status and only retry where the return code recommends retry. Its later “fix” bullets say contact Adyen to update bank details then make a new transfer request; read that step under the prior return-reason restriction, not as blanket retry permission. See raw lines 833-867.

### Detail locators · 2026-09-15

- Opening and `## Requirements`, raw lines 15-32: product path, UI roles, webhooks, default description, regional cutoff and recommended route check.
- `## 1. Make a transfer request`, raw lines 34-424: Customer Area and Transfers API routes, source/destination identities, required and optional fields, TEST/versioned examples and acceptance.
- `### Trigger additional reviews`, raw lines 428-807: single optional approval, request examples and approval gate.
- `## 2. Track the status of the transfer`, raw lines 809-831: Customer Area and Transfer/Transaction webhook tracking.
- `## Troubleshooting`, raw lines 833-867: prior-return block, temporary versus final reason and conditional retry.

### Related · 2026-09-15

- [[adyen-financial-products]] — modern product-family context for payouts.
- [[adyen-platforms]] — balance-platform model; this guide is under the Payout Service path.
- [[adyen-payouts]] — legacy Online Payout API concept, distinct from this Transfers API flow.

## Raw Sources

- [[raw/adyen/docs/payouts/payout-service/getting-paid/on-demand-payouts/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payouts/payout-service/getting-paid/on-demand-payouts/2026-09-15|Adyen Payout Service on-demand payouts guide, captured 2026-09-15]]

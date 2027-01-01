---
title: "Adyen Payout Service on-demand internal funds transfers"
type: source
date_ingested: 2026-10-21
original_format: webpage
canonical_url: "https://docs.adyen.com/payouts/payout-service/internal-fund-transfers/on-demand-fund-transfers"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payouts/payout-service/internal-fund-transfers/on-demand-fund-transfers/2026-12-27.md"
  - "adyen/docs/payouts/payout-service/internal-fund-transfers/on-demand-fund-transfers/2026-09-15.md"
tags: [adyen, payout-service, platforms, internal-transfers, balance-accounts]
---

## Overview

The 2026-12-27 Adyen Payout Service guide covers on-demand transfers between balance accounts through the Transfers API or Customer Area. It mentions internal direct debit but demonstrates a push from the source to the recipient. It gives no separate pull procedure (lines 19–21, 54–64, 476–480).

## Key takeaways

An Adyen for Platforms integration requires Support to enable transfers for the source balance account. Configure the server to receive and accept webhooks and subscribe to Transfer webhooks. For different account holders, the sender needs sendToBalanceAccount and the recipient needs receiveFromBalanceAccount (lines 29–40).

The API credential needs TransferService Webservice Initiate. POST /transfers requires amount, source balanceAccountId, destination counterparty.balanceAccountId and category set to internal (lines 30, 50–60).

Customer Area users need Initiate internal transfers and Balance platform base role. Under Balances > Transfers, select the platform and Move funds > One-time transfer. Enter the amount, currency, date, Balance account counterparty type, receiving account and source account. Review the details and select Initiate transfer (lines 31–33, 465–489).

Request creation alone does not confirm booking. Track outgoing and incoming webhooks through received, authorised and booked, or check for failure. Customer Area shows separate debit and credit entries (lines 416–420, 450–459, 489, 512–516).

> [!warning] Contradiction
> Conflict in both captures concerns the optional API referenceForBeneficiary. The field description lists only letters and digits, but the curl example uses hyphens (2026-09-15 lines 102, 125 and 2026-12-27 lines 60, 83). The example does not establish that hyphens are accepted.
>
> On 2026-09-15, Customer Area used Transfer funds followed by Transfer funds > Yes, Transfer, with no transfer date listed (lines 48–70, 80–88). On 2026-12-27, it uses Move funds > One-time transfer, requires a transfer date and directs the user to Review and then Initiate transfer. Today is the example date (lines 465–489, 499–508). The API request table still lists the same required fields and no transfer date (2026-09-15 lines 92–102 and 2026-12-27 lines 50–60).
>
> The 2026-09-15 guide called status the transfer result and gave notEnoughBalance as a possible reason for refused (lines 419–424). The 2026-12-27 guide describes current status and omits that refusal example (lines 416–420). Both show received with reason pending and require webhook confirmation of booking (2026-09-15 lines 454–471 and 2026-12-27 lines 450–459, 512–516). The omission does not establish that the refusal reason was removed.
>
> The TEST SDK examples changed from individual version labels to ranges ending in “to latest”. Java now uses Config, .NET uses dependency injection and TransferFundsAsync, and both Node examples await transferFunds (2026-09-15 lines 134–143, 214–253, 259–282, 389–416 and 2026-12-27 lines 92–108, 179–236, 242–274, 381–413). These examples do not establish new minimum production versions. Access roles, source enablement and conditional cross-holder capabilities remain unchanged (2026-09-15 lines 27–38 and 2026-12-27 lines 29–40).

## Related

- [[adyen]] · [[adyen-platform-internal-transfers]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] Payout Service-path guide, last modified 2020-09-11 and captured 2026-09-15, explains on-demand movement between balance accounts through Customer Area or Transfers API POST `/transfers`. It belongs under [[adyen-platform-internal-transfers]]. The source balance account is debited and the counterparty balance account credited; this is internal movement, not a bank payout. The page's description mentions an internal direct debit, but its detailed request and EUR examples show a push from source to destination; do not derive a pull-request recipe from the push example alone.

### Key takeaways · 2026-09-15

- The stated prerequisites are an Adyen for Platforms integration, **TransferService Webservice Initiate** for the Transfers API credential, **Initiate internal transfers** and **Balance platform base role** for Customer Area, a server that receives/accepts Transfer webhooks, and Support enablement of transfers for the **source** balance account. When the balance accounts belong to different account holders, the source holder needs `sendToBalanceAccount` and the recipient holder needs `receiveFromBalanceAccount`; the page states this capability check conditionally, not for every same-holder transfer. See raw lines 21–38.
- In Customer Area, select the source balance account to debit, counterparty type `balanceAccount`, destination balance-account ID to credit, currency and amount, then confirm the request. Optional internal reference, description and beneficiary reference have distinct purposes and character/length constraints. Creation is not booked movement; check the Transfers view for booking. See raw lines 40–88.
- The API route uses POST `/transfers` with `amount`, source `balanceAccountId`, destination `counterparty.balanceAccountId` and `category: internal`; `description`, `reference` and `referenceForBeneficiary` are optional in this guide. The TEST curl and SDK examples push EUR 100.00 from a liable account to a user's account, with versioned Java/PHP/.NET/Node/Go/Python/Ruby samples; these are examples, not live execution evidence. See raw lines 90–417.
- The response includes transfer `id`, `status` and `reason`; its example is `received` / `pending`. A `refused` reason may be `notEnoughBalance`. Wait for Transfer webhooks to confirm booking rather than treating the POST response as proof. The guide describes separate outgoing-source and incoming-recipient webhook series progressing `received` → `authorised` → `booked`, with failure notifications. Customer Area likewise shows two entries, one debit and one credit. See raw lines 419–471.

### Evidence boundary · 2026-09-15

The introductory description says “send funds or initiate an internal direct debit” (raw lines 15–19), yet the operational fields and concrete examples in this page describe a source-initiated push (raw lines 54–58, 92–104). This page does not document a separate pull instruction, nor does it establish approval, booking, payout or bank receipt for a particular transfer. Use the linked webhook guide for event detail; do not infer an external bank payout from this internal balance-account route.

### Detail locators · 2026-09-15

- Requirements and conditional cross-holder capabilities: raw lines 21–38.
- Customer Area source/destination action and booking check: raw lines 40–88.
- API fields and versioned TEST examples: raw lines 90–417.
- Response status versus two-sided webhook booking: raw lines 419–471.

### Related · 2026-09-15

- [[adyen-platform-internal-transfers]]
- [[adyen-payouts]]
- [[source-adyen-docs-payouts-payout-service-internal-fund-transfers-internal-transfer-webhooks]]

## Raw Sources

- [[raw/adyen/docs/payouts/payout-service/internal-fund-transfers/on-demand-fund-transfers/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payouts/payout-service/internal-fund-transfers/on-demand-fund-transfers/2026-09-15|Payout Service on-demand internal funds transfer guide, 2026-09-15 capture]]

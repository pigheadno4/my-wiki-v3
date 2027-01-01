---
title: "Adyen Issuing: Manage recurring top-ups"
type: source
date_ingested: 2026-10-20
original_format: webpage
canonical_url: "https://docs.adyen.com/issuing/add-manage-funds/top-ups/manage-recurring-top-ups"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/issuing/add-manage-funds/top-ups/manage-recurring-top-ups/2026-12-27.md"
  - "adyen/docs/issuing/add-manage-funds/top-ups/manage-recurring-top-ups/2026-09-15.md"
tags: [adyen, issuing, balance-platform, top-ups]
---

## Overview

The 2026-12-27 Adyen Issuing guide covers viewing, updating and deleting recurring balance-account top-ups. Embedded issuing requires the Configuration API. Only Enterprise issuing can also use the Customer Area. On-demand top-ups are unsupported (lines 19–39, 302–306, 414–418, 456–460). Adyen triggers a top-up when a check finds the available balance below the threshold. A weekly schedule means a Monday check, without guaranteeing a transfer. A null schedule means continuous monitoring (lines 98–102).

## Key takeaways

API configuration requires the BankAPI Advanced Webservice role. Enterprise Customer Area configuration requires Balance platform base and Configure scheduled payouts. Subscribe to Configuration, Transfer and Transaction webhooks. Ensure sufficient source funds. For transfer instruments, verify that receiveFromTransferInstrument is active with a valid verificationStatus before attempting a transfer (lines 29–39).

GET /balanceAccounts/{balanceAccountId}/recurringTopUps lists schedules in creation order, ten per page by default. Omit cursor initially and use returned cursors for subsequent pages (lines 47–65, 194–195, 224–225).

Append /{topUpId} to PATCH settings or DELETE the schedule. Changing transferInstrumentId requires deactivation and a new schedule. When switching amount types, the table requires clearing the old field with null, although the target-to-fixed example omits that step. Setting status to inactive deactivates the schedule. Successful deletion returns 204 No Content (lines 314–339, 347–378, 426–452).

> [!warning] Contradiction
> Conflict between the general Customer Area instructions and the narrower December requirements is resolved by issuing model. The 2026-09-15 guide offered API or Customer Area management without distinguishing models and directed company users to Accounts & Balances → Balance Accounts (lines 19–36, 297–301, 407–411, 447–451). The 2026-12-27 guide retains the general wording but explicitly restricts Customer Area viewing, editing and removal to Enterprise issuing, changes the route to Balances → Balance accounts and requires Embedded issuing to use the API (lines 21–39, 300–306, 412–418, 454–460). September’s silence does not establish prior Embedded access or when the restriction took effect. Both captures exclude on-demand top-ups, retain threshold-based checks and require deactivation and recreation to change the funding source (2026-09-15 lines 34–36, 95–99, 313 and 2026-12-27 lines 36–39, 98–102, 318). Both PATCH tables require setting target to null when switching to fixed, yet both examples omit it (2026-09-15 lines 323–325, 344–373 and 2026-12-27 lines 328–330, 349–378).

## Related

- [[adyen]] · [[adyen-issuing]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen Issuing guide, captured 2026-09-15, for viewing, changing and deleting an existing recurring top-up of a balance account through the Balance Platform Configuration API or Customer Area. The `trigger.schedule` sets when Adyen checks the available balance (or `null` means continuous monitoring); Adyen triggers a top-up if that balance is below `trigger.threshold`. A weekly check therefore does not imply a transfer every Monday. This guide explicitly says the feature does not support on-demand top-ups. [[adyen]] [[adyen-issuing]]

### Key takeaways · 2026-09-15

- The page lists an Issuing integration, a BankAPI Advanced Webservice role for API schedule configuration, Balance platform base and Configure scheduled payouts roles for Customer Area configuration, and Configuration, Transfer and Transaction webhooks. For a transfer-instrument top-up, it requires `receiveFromTransferInstrument`; check that the capability is active with a valid `verificationStatus` before attempting a transfer. The top-up source must have enough balance. See raw **Requirements**, lines 23–36.
- GET `/balanceAccounts/{balanceAccountId}/recurringTopUps` lists schedules for that balance account in creation order. The first request omits `cursor`; subsequent requests may use the returned cursor with `limit` for pagination. The default page size stated here is 10. The Customer Area route is **Accounts & Balances → Balance Accounts → Schedule ID**. See raw **View recurring top-ups**, lines 38–62 and 162–301.
- PATCH `/balanceAccounts/{balanceAccountId}/recurringTopUps/{topUpId}` updates specified settings; omitted parameters retain their creation values. `transferInstrumentId`, the funding source, cannot be changed by PATCH. To change the source of funds, deactivate the current schedule and create a new one. See raw **Update a recurring top-up**, lines 303–334.
- The update section covers fixed versus target amounts, threshold, schedule, `active`/`inactive` status, description and beneficiary reference. Its amount-switching table calls for setting the old amount field to `null`; follow the exact direction in the raw table. The documented schedule values are weekdays, weekly, monthly, or `null` for continuous monitoring; the page does not state a timezone for its 07:00 examples. See raw **Update a recurring top-up**, lines 319–334.
- DELETE `/balanceAccounts/{balanceAccountId}/recurringTopUps/{topUpId}` removes a schedule; the guide says a successful request returns `204 No Content`. Customer Area uses the schedule action menu’s **Remove**. This is a destructive schedule action, distinct from setting `status` to `inactive` with PATCH. See raw **Delete a recurring top-up**, lines 413–451.

### Detail locators · 2026-09-15

- Response fields include schedule ID, transfer-instrument counterparty when applicable, fixed or target amount, trigger schedule/threshold, status and direct-debit beneficiary reference: raw lines 84–103.
- Pagination examples and response links: raw lines 104–295. The example payloads/URLs are illustrations; use the linked API reference for an implementation-specific request shape.
- PATCH example changes a target amount to a fixed amount and deactivates a schedule: raw lines 342–405.
- Related create and webhook guide links are in raw **See also**, lines 453–461.

### Related · 2026-09-15

- [[adyen-issuing]] — Issuing concept and source route.
- [[adyen]] — provider context.

## Raw Sources

- [[raw/adyen/docs/issuing/add-manage-funds/top-ups/manage-recurring-top-ups/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/issuing/add-manage-funds/top-ups/manage-recurring-top-ups/2026-09-15|Manage recurring top-ups — 2026-09-15 capture]]

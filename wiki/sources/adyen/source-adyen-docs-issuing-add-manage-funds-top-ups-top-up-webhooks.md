---
title: "Adyen Issuing recurring top-up webhooks"
type: source
date_ingested: 2026-10-20
original_format: webpage
canonical_url: "https://docs.adyen.com/issuing/add-manage-funds/top-ups/top-up-webhooks"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/issuing/add-manage-funds/top-ups/top-up-webhooks/2026-12-27.md"
  - "adyen/docs/issuing/add-manage-funds/top-ups/top-up-webhooks/2026-09-15.md"
tags: [adyen, issuing, top-ups, direct-debits, webhooks, balance-accounts]
---

## Overview

The 2026-12-27 Adyen Issuing guide explains how platforms track recurring top-up configurations and the direct debits they trigger. Top-up API operations are asynchronous. A successful response alone cannot confirm creation, update or deletion. The guide calls for an Issuing integration and a server that can receive and accept webhooks (lines 21–35).

## Key takeaways

Subscribe to Configuration webhooks for successful recurring top-up changes. Check data.accountId for the balance account, data.webhookTopUpConfiguration for configuration details and the outer type for the event. The creation example shows an inactive configuration (lines 37–89).

For a triggered direct debit, balancePlatform.transfer.created reports initiation and balancePlatform.transfer.updated reports status changes. The guide lists transfer category bank and type bankDirectDebit despite referring to payouts in the identification text (lines 166–180). Direction stays outgoing at received and authorised, then becomes incoming at booked when collected funds settle into the balance account (lines 182–190).

An accepted transfer can fail. The rejected and returned test examples both show incoming direction and earlier booked accounting entries. Check the transfer status before drawing conclusions from direction or booking history (lines 447–585, 637–715). Adyen sends balancePlatform.transaction.created only when it credits the balance account (lines 718–724).

> [!warning] Contradiction
> Conflict within the 2026-12-27 guide concerns how often direction changes. The 2026-09-15 guide described an outgoing request and showed outgoing at received and authorised but incoming at booked without explaining the difference (lines 166–178, 216, 240, 291, 328, 380, 427). The 2026-12-27 guide adds a stage table that explains those examples. Its general statement that direction changes whenever status changes is too broad. Both received and authorised remain outgoing, and booked is incoming (lines 182–190, 228, 252, 303, 340, 392, 439). The table resolves the earlier apparent discrepancy without establishing a change in processing. Asynchronous configuration, transfer failure notifications and credit-only Transaction webhooks remain unchanged (2026-09-15 lines 19–41, 437–439, 573, 708–712 and 2026-12-27 lines 21–43, 449–451, 585, 720–724). The December transaction example adds a timestamp and closes the payload, which establishes no new field requirement (2026-09-15 lines 746–750 and 2026-12-27 lines 758–764).

## Related

- [[adyen]] · [[adyen-issuing]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Issuing-path page, captured 2026-09-15 and marked modified 2020-09-11, maps **recurring Top-up API configuration changes** and their triggered **direct-debit top-ups** to Configuration, Transfer, and Transaction webhooks. A successful Top-up API response does not itself confirm that a recurring top-up was created, updated, or deleted. [[adyen-issuing]]

### Key takeaways · 2026-09-15

- The guide requires an Adyen Issuing integration and a server able to receive and accept webhooks. Subscribe to Configuration webhooks for successful recurring top-up creation, update, and deletion; their payload identifies the balance account (`data.accountId`), configuration (`data.webhookTopUpConfiguration`), and event `type` (raw lines 19–49).
- For a triggered direct debit, `balancePlatform.transfer.created` reports initiation and `balancePlatform.transfer.updated` reports status changes. The page labels the relevant transfer `category=bank` and `type=bankDirectDebit`; Transaction webhooks track the resulting movement of funds. `balancePlatform.transaction.created` is sent when funds are credited to the balance account, whereas Transfer webhooks cover status changes (raw lines 23, 30–32, 164–178, 706–712).
- An accepted initial request can still fail during processing. The guide supplies `rejected` (internal validation or transaction-rule failure) and `returned` (funds sent back after reaching a destination bank) examples. Inspect the actual status and accounting events rather than treating `created`, `received`, `authorised`, or an example `booked` event as irrevocable funding (raw lines 184–433, 435–439, 573–704).
- **Direction/example conflict:** prose calls `transfer.created` an *outgoing* direct-debit request from a balance account (raw line 168). The initiated/authorised examples show `direction: outgoing` (raw lines 216, 291), while the booked example shows `direction: incoming` (line 380); failure examples also show incoming direction and include a payment-instrument field (lines 492, 553–565, 625, 686–698). The identification heading calls these payout-related events even though this is a top-up guide (line 173). Do not derive a stable money-flow direction or Issuing-card relationship from these samples alone.

### Detail locators · 2026-09-15

- Configuration event names, payload fields, and three test-environment example notifications: raw lines 35–162. Example IDs, statuses, timestamps and amounts are illustrative.
- Transfer identification fields and received/authorised/booked test examples, including balance mutations and direct-debit metadata: raw lines 164–433.
- Rejected and returned transfer samples, including later reversal-style accounting rows: raw lines 435–704.
- Credited-balance-account Transaction webhook and sample `booked` transaction: raw lines 706–750.

### Related · 2026-09-15

- [[adyen]] — provider context.

- [[adyen-issuing]] — Issuing model and sources.
- [[source-adyen-docs-issuing-add-manage-funds]] — funding-route overview.
- [[source-adyen-docs-platforms-top-up-balance-account-top-up-webhooks]] — separate Platforms scheduled/on-demand top-up webhook guide with different transfer categories and flows.

## Raw Sources

- [[raw/adyen/docs/issuing/add-manage-funds/top-ups/top-up-webhooks/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/issuing/add-manage-funds/top-ups/top-up-webhooks/2026-09-15|Issuing recurring top-up webhooks guide, captured 2026-09-15]]

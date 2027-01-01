---
title: "GET managed payout schedule executions | Adyen Balance Platform API"
type: source
date_ingested: 2026-11-02
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/balanceplatform/latest/get/balanceAccounts/(balanceAccountId)/payoutSchedules/(id)/executions"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/balanceplatform/latest/get/balanceAccounts/(balanceAccountId)/payoutSchedules/(id)/executions/2026-12-27.md"
  - "adyen/api-explorer/balanceplatform/latest/get/balanceAccounts/(balanceAccountId)/payoutSchedules/(id)/executions/2026-11-02.md"
tags: [adyen, balance-platform, managed-payouts, payout-schedules, api-explorer]
---

## Overview

The 2026-12-27 Balance Platform API Explorer documents GET /balanceAccounts/{balanceAccountId}/payoutSchedules/{id}/executions on the TEST v2 server. An API caller uses it to retrieve payout attempts under one managed payout schedule on a specified balance account. A successful GET does not establish that a payout was sent or received by a bank (lines 5–10, 30–38).

## Key takeaways

Both path IDs are required. The query table marks offset required and gives a default of 1. It denotes a page number. Optional limit defaults to 10 items per page, with no maximum stated. Optional results filters by a comma-separated list of current statuses. The documented values are succeeded for a payout sent successfully and failed for one that could not be sent because of an error (2026-12-27, lines 14–26, 38).

The 200 response requires the payoutScheduleExecutions array. Each execution’s id, result, resultDetails and triggeredAt are optional. Within resultDetails, reason and reasonCode describe unsuccessful execution when applicable, and transferId identifies the resulting transfer if supplied. All three are optional (lines 30–43).

The reference lists 401 authentication, 404 missing resource, 422 validation and 500 processing errors. Each error schema makes invalidFields optional but requires message, name and value in each supplied entry (lines 46–119).

> [!warning] Contradiction
> Conflict in the documented status lists. On 2026-11-02, lines 26 and 38 listed succeeded, failed and skipped for the results query and execution result. On 2026-12-27, lines 26 and 38 list only succeeded and failed. The November wiki’s three-status description was supported by its capture but would overstate December’s documented values. Neither capture establishes whether the service now rejects skipped filters or can still return skipped. The second query example changed from results=failed,skipped to results=succeeded,failed (both captures, line 26). The first response example changed from skipped with noBalanceToPayOut to failed with counterpartyAccountBlocked. The succeeded example with a transfer ID stayed the same (2026-11-02 and 2026-12-27, lines 125–147). These examples do not establish that no-balance attempts became failures. The TEST v2 operation, path identifiers, pagination, response field requirements and error schemas were unchanged (both captures, lines 5–25, 30–37, 39–119).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-11-02

The following summary and its line numbers refer to the 2026-11-02 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-02

This [[adyen]] Balance Platform API Explorer snapshot documents `GET /balanceAccounts/{balanceAccountId}/payoutSchedules/{id}/executions` to view attempts to make payouts under one managed payout schedule on a specified balance account. The captured server is TEST `https://balanceplatform-api-test.adyen.com/bcl/v2`; `latest` in the documentation URL does not establish live availability. See [[adyen-platforms]] for platform context.

### Key takeaways · 2026-11-02

- The required path identifiers select a balance account (`balanceAccountId`) and its payout schedule (`id`). The query table marks `offset` required while also giving default 1 and describing it as the page number; preserve that tension rather than treating it as an item skip count. Optional `limit` defaults to 10. Optional comma-separated `results` filters current execution statuses: `succeeded` (sent), `failed` (not sent due to error) and `skipped` (not triggered as expected). No maximum page size is stated here. [Raw: lines 14–26]
- A 200 response requires `payoutScheduleExecutions`, an array. Within each execution, `id`, `result`, `resultDetails`, and `triggeredAt` are marked optional; optional details include human-readable `reason`, `reasonCode` and a `transferId` for a transfer from executing the payout. The illustrated skipped/no-balance and succeeded/transfer-ID records are examples, not guarantees of those outcomes. [Raw: lines 30–43, 121–147]
- This read reports recorded payout attempts and their current result values. `succeeded` is described as payout sent, not bank receipt; a listed transfer ID does not itself prove final transfer booking or arrival. `failed` and `skipped` are distinct: the former could not be sent because of an error, while the latter was not triggered as expected. [Raw: lines 7, 26, 36–43]
- The captured error headings cover 401 authentication, 404 missing resource, 422 validation and 500 server processing. The page gives no role grant, idempotency input, deletion behavior, reversal contract or webhook timing for this GET. [Raw: lines 46–119]

### Detail locators · 2026-11-02

- Purpose, TEST v2 server, path and query inputs: pinned raw lines 5–26.
- Success schema and result meanings: lines 28–43; error schemas: lines 46–119.
- Illustrative success response: lines 121–147.

### Related · 2026-11-02

- [[adyen-platforms]] — platform managed-payout context.
- [[source-adyen-docs-platforms-managed-payouts-view-payout-executions]] — separate guide for execution monitoring and transfer tracking.

## Raw Sources

- [[raw/adyen/api-explorer/balanceplatform/latest/get/balanceAccounts/(balanceAccountId)/payoutSchedules/(id)/executions/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/balanceplatform/latest/get/balanceAccounts/(balanceAccountId)/payoutSchedules/(id)/executions/2026-11-02|Captured API Explorer page (2026-11-02)]]

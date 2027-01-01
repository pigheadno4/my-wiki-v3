---
title: "Adyen Transfers API: list transfers"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/transfers/latest/get/transfers"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/transfers/latest/get/transfers/2026-12-27.md"
  - "adyen/api-explorer/transfers/latest/get/transfers/2026-09-15.md"
tags: [adyen, transfers, balance-platform, api-reference, pagination]
---

## Overview

The December 27, 2026 Transfers API v4 test-server reference documents GET /transfers for listing transfers related to a balance account, account holder or balance platform. The optional category filter and required category of each returned transfer include capital grant movements and business account interest settlements (lines 5–20, 32, 70).

## Key takeaways

Supply at least one of balanceAccountId, accountHolderId or balancePlatform. Balance account and account holder IDs supplied together must be related. A paymentInstrumentId also needs one of those scopes and must relate to the balance account or account holder supplied (lines 9–15, 34–37).

Both inclusive ISO 8601 creation bounds are required, at most six months apart. The example next-page URL spans nine months, contrary to that limit. Pages default to 10 items, maximum 100, with oldest first by default and cursor links when applicable (lines 17, 27–31, 433).

HTTP 200 indicates a successful read. Both _links and data are optional. Each returned item requires amount with currency and minor-unit value, category and status. In the outgoing example, booked means deduction from the user’s balance account. It does not establish beneficiary receipt. Events, tracing and tracking are optional (lines 41–59, 70, 88–105, 132–134).

> [!warning] Contradiction
> Conflict identified by the wiki in both the 2026-09-15 and 2026-12-27 captures. The example next-page URL spans March 21 to December 21, 2021 (line 433 in each), exceeding the six-month limit in both query tables (lines 30–31). Neither example establishes an exception.
>
> On 2026-09-15 the optional category filter and required response item category listed six values. On 2026-12-27 both add grants for capital grant movements and interest for settlement of accrued business account interest (lines 32 and 70 in each). September listed accounting and tracking for events[].type despite already describing tracingData and tracing. December also lists tracing (lines 102–105 and 133–134 in each). December expands the descriptions of networkReason.code, description and namespace and adds usAchCorrectionReasonCode for an ACH Notification of Change to September’s four namespaces. The parent description still refers only to rejection or return, so a correction code alone cannot establish either outcome (lines 116–119 in each).
>
> The October 30, 2026 wiki summary incorrectly placed error-model fields under 200 Success and overstated the need to inspect event and tracking records. Both captures put error bodies under 401, 403, 422 and 500 (lines 155–252 in each) and mark events and tracking optional (lines 88, 133–134 in each). Neither specifies a universal completion check. The test endpoint, query limits, requiredness markers, status examples and example payload otherwise remain unchanged (both captures, lines 5–37, 41–152, 254–437). The additions document possible values without establishing rollout dates, live eligibility or actual transfer outcomes.

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Captured Transfers API v4 test-server reference for `GET /transfers`, a read of transfers related to a balance account, account holder, or balance platform. It covers categories beyond internal transfers, including bank, card, issued-card, platform-payment, and top-up records. See [[adyen]] and [[adyen-platforms]].

### Key takeaways · 2026-09-15

- The request must include at least one of `balanceAccountId`, `accountHolderId`, or `balancePlatform`; the query table marks each individually optional because they are alternatives. `paymentInstrumentId` also needs one of these scope identifiers and must relate to a supplied balance account or account holder. When both account-holder and balance-account IDs are supplied, they must be related.
- `createdSince` and `createdUntil` are both marked required, use ISO 8601, and bound a window of no more than six months. `limit` defaults to 10 and permits at most 100 per page; `sortOrder` defaults to ascending creation date. Cursor pagination supplies next/previous links when applicable.
- The 200 schema has optional `_links` and `data`; each returned transfer has required `amount`, `category`, and `status` properties in the item schema. The `status` descriptions distinguish `received`, `authorised` (funds reserved), and `booked` (deducted from the user's balance account), as well as `refused`, `failed`, and `returned`. A list result or `booked` outbound status alone does not prove beneficiary-bank receipt or final settlement across categories; inspect applicable tracking and event records.
- The example next-page URL spans March to December 2021, exceeding the stated six-month date-window rule. Treat it as illustrative, not an exception to the parameter constraint.

### Detail locators · 2026-09-15

- Raw `## Parameters` / `### Query parameters`: scope/filter conditions, date window, category/reference, pagination and sort rules.
- Raw `## Responses` / `### 200 Success`: nested transfer, event, review, tracking, status and error-model fields. Nested properties marked required are conditional on their containing object being present.
- Raw `## Response examples`: two illustrative internal-transfer rows and a next-page link.

### Related · 2026-09-15

- [[adyen-platform-internal-transfers]] — internal balance-account movements are only one category in this list.
- [[source-adyen-docs-platforms-view-transfers-details]] — Platforms guide to list/detail inspection and event tracking.

## Raw Sources

- [[raw/adyen/api-explorer/transfers/latest/get/transfers/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/transfers/latest/get/transfers/2026-09-15|Transfers API v4 GET /transfers reference (2026-09-15 capture)]]

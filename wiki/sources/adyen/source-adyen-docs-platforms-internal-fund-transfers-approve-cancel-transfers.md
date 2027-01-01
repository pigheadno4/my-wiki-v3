---
title: "Adyen for Platforms transfer approval and cancellation"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/internal-fund-transfers/approve-cancel-transfers"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/internal-fund-transfers/approve-cancel-transfers/2026-12-27.md"
  - "adyen/docs/platforms/internal-fund-transfers/approve-cancel-transfers/2026-09-15.md"
tags: [adyen, platforms, transfers, approval, cancellation]
---

## Overview

The 2026-12-27 Adyen for Platforms guide describes optional review before Adyen processes a transfer. The platform selects team reviewers and triggers review by including the review object in POST /transfers. Approval authorizes further processing. Cancellation or 30 days without a decision after initiation causes the pending transfer to fail and prevents further processing (lines 19–23, 42–50).

## Key takeaways

The web service API key requires the TransferService Approval role, and the platform must subscribe to Transfer Webhooks (lines 25–32). To approve or cancel pending transfers, the reviewer uses POST /transfers/approve or POST /transfers/cancel with a required transferIds array of 1–500 identifiers. Verify HTTP 200 OK with no response content for either call (lines 54–62, 263–273, 474).

The balancePlatform.transfer.created webhook identifies pending review through data.status received, data.reason pending and data.review.numberOfApprovalsRequired 1. The balancePlatform.transfer.updated webhook reports authorised and approved for approval, or cancelled and unknown for cancellation. The guide mentions expiry without supplying a separate expiry payload (lines 476–501, 569–577, 659–666).

The outgoing bankTransfer test examples illustrate review states. Neither approval nor HTTP 200 establishes internal booking or beneficiary receipt (lines 48, 531–565, 608–655, 696–740).

> [!info] Documentation changes
> On 2026-09-15, the guide said successful approval and cancellation requests returned HTTP 200 OK without specifying the response body (lines 259, 468). On 2026-12-27, it explicitly instructs callers to verify HTTP 200 OK with no content for both operations (lines 263, 474). This clarifies the response check without establishing when or whether runtime behavior changed. Both captures retain optional review, the approval role and webhook subscription, the 1–500 identifier limit per request, continued processing after approval, and failure on cancellation or 30 days of inaction (2026-09-15 lines 19–30, 40–58, 261–267 and 2026-12-27 lines 21–32, 42–62, 265–273). Both use the same review webhook states and outgoing bank-transfer test examples (2026-09-15 lines 482–495, 525–559, 565–571, 602–649, 655–660, 690–734 and 2026-12-27 lines 488–501, 531–565, 571–577, 608–655, 661–666, 696–740).

## Related

- [[adyen]] · [[adyen-platform-internal-transfers]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen for Platforms guide, last modified 2020-09-11 and captured 2026-09-15, describes an optional additional-review gate on Transfers API requests. A platform includes a `review` object in POST `/transfers`; the request waits for a team reviewer to approve or cancel before Adyen processes it. Approval authorizes continued processing, cancellation fails the pending request, and no decision within 30 days also fails it. This page is filed under internal fund transfers, but its webhook examples identify `category: bank` and `type: bankTransfer`; do not treat those illustrative payloads as proof of a two-sided internal balance-account transfer or a bank receipt.

### Key takeaways · 2026-09-15

- Reviewers require a web service API key with **TransferService Approval role**, and the guide requires Transfer Webhooks. The platform decides which team members have review permission. The page does not specify a separate Customer Area review role or imply that this approval role grants the initial transfer-initiation role.
- POST `/transfers/approve` or `/transfers/cancel` with an array of one to 500 `transferIds`. The code samples target a test endpoint and show an idempotency key for API-library requests. A successful HTTP 200 response to either review call is request acknowledgement; approval means Adyen continues processing, not that funds are booked or received. Cancellation and 30-day no-action expiry stop processing of the pending request, according to this guide. It does not provide a retry, reversal, or post-processing cancellation procedure.
- The pending-review transfer-created webhook uses `status: received`, `reason: pending` and `review.numberOfApprovalsRequired: 1`. The approved transfer-updated webhook uses `status: authorised` and `reason: approved`; the cancellation example uses `status: cancelled` and `reason: unknown`. Do not infer that `reason: unknown` is a universal semantic explanation for cancellations, or that `authorised` proves booked funds. The page names cancellation and 30-day expiry webhook events but provides no separate expired-event payload here.
- The example webhook's `category: bank` and `type: bankTransfer` make its status illustration broader than an internal balance-account movement. Use the relevant transfer-process and webhook guides to check the actual source/destination legs and later outcomes. None of the illustrative webhook balances establishes a specific transfer's legal ownership, completion or beneficiary bank receipt.

### Detail locators · 2026-09-15

- `Requirements` and `How it works` — reviewer role, webhook subscription, POST `/transfers` review object, pending state, approve/cancel/30-day branches and multiple-transfer review (raw lines 23–50).
- `Approve transfers` — `/transfers/approve`, `transferIds` maximum 500, test request examples and HTTP 200 response (lines 52–259).
- `Cancel transfers` — `/transfers/cancel`, `transferIds` maximum 500, test request examples and HTTP 200 response (lines 261–468).
- `Get status updates on transfer reviews` — transfer-created/updated webhook route, pending/approved/cancelled status and reason values, no-action expiry mention, and bank-transfer example scope (lines 470–736).

### Related · 2026-09-15

- Company: [[adyen]]
- Main concept: [[adyen-platform-internal-transfers]]
- Parent concept: [[adyen-platforms]]
- Related source: [[source-adyen-docs-platforms-internal-fund-transfers-internal-transfer-webhooks]]

## Raw Sources

- [[raw/adyen/docs/platforms/internal-fund-transfers/approve-cancel-transfers/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/internal-fund-transfers/approve-cancel-transfers/2026-09-15|2026-09-15 Platforms transfer approval and cancellation guide]]

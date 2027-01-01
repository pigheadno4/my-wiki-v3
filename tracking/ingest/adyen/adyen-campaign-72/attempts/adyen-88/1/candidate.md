---
title: "Adyen Business Accounts: Approve or cancel transfer requests"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/business-accounts/send-funds/approve-cancel-transfers"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/business-accounts/send-funds/approve-cancel-transfers/2026-12-27.md"
  - "adyen/docs/business-accounts/send-funds/approve-cancel-transfers/2026-09-15.md"
tags: [adyen, business-accounts, transfers, approvals, sca]
---

## Overview

The 2026-12-27 Adyen Business Accounts guide describes optional team review before Adyen processes a balance platform transfer. Include the review object in the initiating POST /transfers request. The transfer then awaits a reviewer’s decision. Approval authorizes further processing. Cancellation or 30 days without action from initiation causes the transfer to fail and prevents further processing of that request (lines 21–23, 42–52).

## Key takeaways

Assign reviewer access in the Customer Area. The guide requires the TransferService Approval role on the web service API key and a Transfer Webhooks subscription (lines 21, 31–32).

For EEA and UK transfers, complete Strong Customer Authentication (SCA) before approval. Authenticate the user at initiation or the reviewer during approval. For the latter, set review.scaOnApproval to true in the initiating POST /transfers request. One SCA process can cover multiple transfers approved together (lines 265–274).

The reviewer uses POST /transfers/approve or POST /transfers/cancel with 1–500 transfer IDs in the required transferIds body array. Verify HTTP 200 OK with no content for either call (lines 58–62, 263, 280–284, 485). Neither the response nor approval establishes settlement. The webhook tables identify pending, approved and canceled reviews (lines 504–512, 580–588, 670–677).

> [!info] Documentation changes
> The 2026-09-15 guide described authentication options if SCA applied (lines 261–270). The 2026-12-27 guide explicitly requires SCA before approval for EEA and UK transfers and retains both authentication options, batch authentication and the initiating request flag (lines 265–274). This does not establish an exemption elsewhere or when the requirement took effect. September described HTTP 200 OK on successful approval and cancellation (lines 259, 479). December explicitly directs readers to verify HTTP 200 OK with no content for both calls (lines 263, 485). September did not specify a response body, so the wording does not establish a runtime change. The role, webhook subscription, review trigger, 30-day deadline, decision effects and 1–500 transfer IDs per call remain unchanged (2026-09-15 lines 29–30, 40–58, 274–278 and 2026-12-27 lines 31–32, 42–62, 280–284). Both introductory webhook lists omit approval, but both approved tabs document it (2026-09-15 lines 485–489, 574–582 and 2026-12-27 lines 491–495, 580–588).

## Related

- [[adyen]] · [[adyen-business-accounts]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 capture of an Adyen Business Accounts guide (page metadata last modified 2020-09-11) covers an optional additional review of an initiated balance-platform transfer. A reviewer with the stated API role approves or cancels the pending transfer. Approval authorizes Adyen to continue processing; cancellation or 30 days without action causes the pending transfer to fail. None of these review results establishes completed transfer or bank receipt.

### Key takeaways · 2026-09-15

- The flow begins when the initiating POST `/transfers` request includes a `review` object. The page requires the web-service API key to have the **TransferService Approval role** and a Transfer Webhooks subscription for the approval workflow.
- POST `/transfers/approve` or POST `/transfers/cancel` takes a body `transferIds` array of one to 500 transfer IDs. These identify transfers, not balance accounts or recipient bank accounts. A reviewer can act on multiple pending transfers in one request. Cancellation and 30-day inaction prevent further processing of that transfer request; approval resumes processing.
- If SCA applies, the guide says to authenticate either the initiating user or the approving reviewer. To perform SCA during approval, set `review.scaOnApproval: true` in the initial POST `/transfers` request. The page links to the separate SCA workflow for its implementation.
- HTTP 200 on an approve/cancel API call is a request response, not final settlement proof. Transfer webhooks communicate review state: a created event for `status: received`, `reason: pending`, `review.numberOfApprovalsRequired: 1`; updated events for approved `authorised/approved` or canceled `cancelled/unknown`. The guide describes expiry after 30 days but does not provide an expiry payload example.

> [!warning] Contradiction
> This dated guide names **TransferService Approval role**. The separately captured Transfers API v4 [[source-adyen-api-explorer-transfers-latest-post-transfers-approve]] names **TransferService Approve**. Preserve the two role labels in their source contexts; the snapshots do not establish that they are interchangeable.

### Detail locators · 2026-09-15

- `## Requirements` and `## How it works` (raw lines 23–50): credential role, webhook prerequisite, review initiation, decision consequences and 30-day deadline.
- `## Approve transfers` (52–259) and `## Cancel transfers` (272–479): endpoints, batch size, TEST examples and HTTP 200 responses. Versioned SDK examples include idempotency keys; this page does not state replay or duplicate-processing semantics.
- `### Strong Customer Authentication (SCA) for approving transfers` (261–270): conditional SCA choice and `scaOnApproval` placement on the initiating request. `## Get status updates on transfer reviews` (481–748): created/updated webhook routes and example status/reason pairs. The introductory event list omits approval, although the later approved tab explicitly documents it; use the approved tab for that path.

### Related · 2026-09-15

- [[adyen-business-accounts]] — Business Accounts product context.
- [[adyen]] — provider context.
- [[source-adyen-docs-business-accounts-send-funds-make-transfer-request]] — the initiating request and optional review field.

## Raw Sources

- [[raw/adyen/docs/business-accounts/send-funds/approve-cancel-transfers/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/business-accounts/send-funds/approve-cancel-transfers/2026-09-15|Approve or cancel transfers (captured 2026-09-15)]]

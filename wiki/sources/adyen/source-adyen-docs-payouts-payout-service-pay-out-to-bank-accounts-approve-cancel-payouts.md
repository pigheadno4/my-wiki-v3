---
title: "Adyen Payout Service approve or cancel bank payouts"
type: source
date_ingested: 2026-10-21
original_format: webpage
canonical_url: "https://docs.adyen.com/payouts/payout-service/pay-out-to-bank-accounts/approve-cancel-payouts"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payouts/payout-service/pay-out-to-bank-accounts/approve-cancel-payouts/2026-12-27.md"
  - "adyen/docs/payouts/payout-service/pay-out-to-bank-accounts/approve-cancel-payouts/2026-09-15.md"
tags: [adyen, payout-service, bank-payouts, transfer-review, transfers-api]
---

## Overview

The 2026-12-27 Adyen Payout Service guide covers optional review of bank payouts before processing. Include review in POST /transfers to trigger it. A team reviewer can approve the pending payout so Adyen continues processing, or cancel it. Cancellation or 30 days without action from initiation makes the payout fail and prevents further processing (lines 19–23, 43–53).

## Key takeaways

Subscribe to Transfer Webhooks. The web service API key needs the TransferService Approval role. Customer Area reviewers need Review Pending Transfers (lines 31–33).

For POST /transfers/approve or POST /transfers/cancel, supply the required transferIds array with 1–500 IDs per request. Verify HTTP 200 OK with no content (lines 63–67, 268, 290–294, 495).

In Customer Area, open Balances > Transfers > Bank transfers > Awaiting approval. Select one or more transfers, choose Approve or Reject and complete the SCA challenge for either decision (lines 270–280, 497–507).

The balancePlatform.transfer.created webhook identifies review by data.status received, data.reason pending and data.review.numberOfApprovalsRequired 1. The balancePlatform.transfer.updated webhook reports authorised/approved or cancelled/unknown as status/reason. Adyen also lists expiry notifications without a separate expiry payload. Approval permits processing without establishing bank receipt (lines 49–51, 509–534, 602–610, 662–699).

> [!info] Documentation changes
> On 2026-09-15, the guide described API approval and cancellation, required the TransferService Approval role on the web service API key and specified HTTP 200 OK for successful requests (lines 19–30, 52–58, 259–267, 468). On 2026-12-27, it also documents the Review Pending Transfers Customer Area role and the Approve and Reject actions, each completed through SCA. Both API instructions now specify an empty HTTP 200 OK response (lines 31–33, 57–67, 268–280, 284–294, 495–507). The optional review trigger, 30-day deadline, 1–500 IDs per API request and review webhook meanings remain unchanged (2026-09-15 lines 40–50, 58, 267, 470–495, 563–571, 653–660 and 2026-12-27 lines 43–53, 67, 294, 509–534, 602–610, 692–699). The captures do not establish when Customer Area review became available or whether its selection limit matches the API maximum.

## Related

- [[adyen]] · [[adyen-payouts]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] Payout Service bank-payout review guide, last modified 2020-09-11 and captured 2026-09-15, covers an **optional additional review** triggered on a Transfers API payout request. A team member must approve or cancel before Adyen processes it. It belongs under [[adyen-payouts]] and applies to the pending review state of this payout route, not the legacy Online Payout API or a general reversal of already booked payouts.

### Key takeaways · 2026-09-15

- Include a `review` object in POST `/transfers` to trigger an additional review. The request remains pending approval until a team reviewer acts. Approval authorizes Adyen to **continue processing**, while cancellation or no action within 30 days makes the request fail and prevents further processing. The reviewer permission is controlled by the **TransferService Approval role** on the web service API key; subscribe to Transfer webhooks. See raw lines 19–50.
- POST `/transfers/approve` or POST `/transfers/cancel` with a required `transferIds` array. Each endpoint accepts one or more IDs, up to **500** per request; examples use two IDs and TEST credentials. HTTP 200 is an API-request response, not proof of an individual transfer's later booking, bank credit or return-free completion. See raw lines 52–77, 259–286 and 468.
- Transfer webhooks distinguish a review-required `balancePlatform.transfer.created` with `status: received`, `reason: pending`, `review.numberOfApprovalsRequired: 1`, from an approved `balancePlatform.transfer.updated` with `status: authorised`, `reason: approved`, and a canceled update with `status: cancelled`, `reason: unknown`. The page also says expiry after 30 days generates a review-status notification, though it does not show a separate expiry payload. These are review-stage statuses, not bank-receipt evidence. See raw lines 470–495, 563–571 and 653–660.
- The prose describes cancellation/expiry as a payout that “fails,” while the displayed cancellation webhook uses `status: cancelled`; preserve the distinct prose outcome and event status rather than rewriting cancellation as `status: failed`. The approved sample's outgoing bank transfer has a reservation mutation; it does not show a booked debit or receiving-bank credit. See raw lines 44–48, 623–650 and 653–735.

### Evidence boundary · 2026-09-15

The review is optional and conditional on the payout request's `review` object. The guide does not say an already processed or booked payout can be cancelled through these endpoints. Approval is a gate that lets processing continue; it is not final payout authorization in a card-payment sense, booked debit, settlement or bank receipt. Batch HTTP 200 and TEST webhook examples do not establish a specific live recipient outcome.

### Detail locators · 2026-09-15

- Review trigger, role, 30-day expiry and outcomes: raw lines 19–50.
- Approve/cancel batch request shape and TEST examples: raw lines 52–468.
- Review-stage webhook types, fields and examples: raw lines 470–735.

### Related · 2026-09-15

- [[adyen-payouts]]
- [[source-adyen-docs-payouts-payout-service-payout-lifecycle]]
- [[source-adyen-docs-payouts-payout-service-pay-out-to-bank-accounts]]

## Raw Sources

- [[raw/adyen/docs/payouts/payout-service/pay-out-to-bank-accounts/approve-cancel-payouts/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payouts/payout-service/pay-out-to-bank-accounts/approve-cancel-payouts/2026-09-15|Payout Service bank-payout approval/cancellation guide, 2026-09-15 capture]]

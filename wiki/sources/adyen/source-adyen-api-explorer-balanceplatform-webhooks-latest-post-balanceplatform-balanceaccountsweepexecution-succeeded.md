---
title: "Balance Platform webhook: sweep execution succeeded"
type: source
date_ingested: 2026-11-07
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/balanceplatform-webhooks/latest/post/balancePlatform.balanceAccountSweepExecution.succeeded"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/balanceplatform-webhooks/latest/post/balancePlatform.balanceAccountSweepExecution.succeeded/2026-12-27.md"
  - "adyen/api-explorer/balanceplatform-webhooks/latest/post/balancePlatform.balanceAccountSweepExecution.succeeded/2026-11-07.md"
tags: [adyen, balance-platform, webhooks, sweeps]
---

## Overview

The December 27, 2026 Balance Platform webhooks latest reference describes POST balancePlatform.balanceAccountSweepExecution.succeeded. Adyen sends this notification to the webhook receiver when a sweep execution succeeds. The POST does not initiate a sweep (lines 5–7).

## Key takeaways

The request body requires data, environment (test or live) and type. All listed data properties are optional, including the originating balance account ID, sweep configuration ID, platform ID, resource ID, result, resultDetails and triggeredAt. The optional top-level timestamp records when the event was queued (December 27, lines 11–28).

The result description lists succeeded for a completed sweep payout and failed for a payout that did not complete because of an error. Listing failed does not establish a failure trigger for this event (lines 5–7 and 19). The resultDetails object and all its fields are optional. The test example shows succeeded and a transfer ID (lines 20–24 and 30–50).

The receiver can accept the webhook with any HTTP 2xx status despite the 200 response heading. The response field notificationResponse is optional. Acknowledgement does not establish bank receipt (lines 51–59).

> [!info] Documentation changes
> On 2026-11-07, line 19 listed succeeded, failed and skipped for optional data.result, defining skipped as a sweep payout that was not triggered as expected. On 2026-12-27, line 19 lists only succeeded and failed with unchanged meanings. The omission does not establish runtime removal of skipped or an effective date. The November 7 wiki summary, example locator and concept caption overstated the identification of data.id as an execution ID. Both captures describe it only as the resource ID (2026-11-07, line 18 and 2026-12-27, line 18). Adyen still sends the webhook when a sweep execution succeeds. Field types and requiredness, the test example and the receiver’s acceptance with any HTTP 2xx status remain unchanged (2026-11-07 and 2026-12-27, lines 5–7, 11–28, 30–50 and 51–59 in each).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-11-07

The following summary and its line numbers refer to the 2026-11-07 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-07

This 2026-11-07 Balance Platform webhooks `latest` snapshot describes Adyen's inbound `balancePlatform.balanceAccountSweepExecution.succeeded` event, sent when a sweep execution succeeds. It is an event delivered to a webhook receiver, not a merchant request to execute a sweep. See [[adyen]] and [[adyen-platforms]].

### Key takeaways · 2026-11-07

- The request body requires `data`, `environment` (`test` or `live`), and `type`. Within required `data`, balance-account ID, sweep-configuration ID, platform ID, execution resource ID, result, details, and trigger time are individually optional. `timestamp` for queuing is optional.
- The `result` description distinguishes `succeeded` (sweep payout completed), `failed` (not completed due to error), and `skipped` (not triggered as expected). The named event's example uses `succeeded` and includes a transfer ID, but neither `result` nor `resultDetails.transferId` is schema-required. A transfer ID is a correlation reference, not bank-credit evidence.
- Respond with any HTTP 2xx to accept the webhook; optional `notificationResponse` is the only documented response field. Receiver acknowledgement does not cause or prove sweep execution. The snapshot gives no delivery timing or bank-receipt confirmation.

### Detail locators · 2026-11-07

- Event purpose and full request-body requiredness/result semantics: pinned raw lines 5–28.
- Test example, including separate execution/configuration/account and transfer IDs: pinned raw lines 30–50.
- Receiver acknowledgement response: pinned raw lines 51–59.

### Related · 2026-11-07

- [[adyen-platforms]] — sweep configuration and execution context.

## Raw Sources

- [[raw/adyen/api-explorer/balanceplatform-webhooks/latest/post/balancePlatform.balanceAccountSweepExecution.succeeded/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/balanceplatform-webhooks/latest/post/balancePlatform.balanceAccountSweepExecution.succeeded/2026-11-07|Sweep execution succeeded webhook snapshot]]

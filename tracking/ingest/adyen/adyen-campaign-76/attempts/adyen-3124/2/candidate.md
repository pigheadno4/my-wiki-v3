---
title: "Adyen balance-account sweep execution failed webhook"
type: source
date_ingested: 2026-11-07
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/balanceplatform-webhooks/latest/post/balancePlatform.balanceAccountSweepExecution.failed"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/balanceplatform-webhooks/latest/post/balancePlatform.balanceAccountSweepExecution.failed/2026-12-27.md"
  - "adyen/api-explorer/balanceplatform-webhooks/latest/post/balancePlatform.balanceAccountSweepExecution.failed/2026-11-07.md"
tags: [adyen, balance-platform, webhooks, sweeps]
---

## Overview

The 2026-12-27 Balance Platform Webhooks latest reference describes POST balancePlatform.balanceAccountSweepExecution.failed. Adyen sends this webhook when a balance-account sweep execution fails. Optional data.resultDetails.sweepConfigurationDisabled can indicate that the configuration was disabled. The reference does not establish that failure caused the disablement or that every failure disables the configuration (lines 5–7, 20–24).

## Key takeaways

The request table requires data, environment (test or live) and type without separately marking the whole body required. All properties within data are optional. They include identifiers for the originating balance account, sweep configuration and balance platform. The table describes data.id only as a resource ID (2026-12-27, lines 11–28).

Optional data.result lists succeeded and failed despite the failure-specific trigger. Optional data.resultDetails can also contain reason, reasonCode and transferId, each optional. The test example illustrates missingCapabilities without establishing a general failure rule (lines 19–24, 30–51).

Optional data.triggeredAt records when execution was triggered. Optional timestamp records when the event was queued (lines 25–28). The receiver can return any HTTP 2xx to accept delivery. The documented 200 response has an optional notificationResponse string. Acceptance does not establish recovery, transfer booking or bank receipt (lines 52–60).

> [!warning] Contradiction
> Conflict in the documented result list. On 2026-11-07, line 19 listed succeeded, failed and skipped for optional data.result and described skipped as a sweep payout that was not triggered as expected. On 2026-12-27, line 19 lists only succeeded and failed, with their meanings unchanged. The 2026-11-07 wiki overstated the evidence by describing a shared execution payload and identifying data.id specifically as an execution ID. Both captures describe a failure-specific webhook and call data.id only the resource ID (2026-11-07, lines 5–7, 18–19 and 2026-12-27, lines 5–7, 18–19). Both place optional transferId and sweepConfigurationDisabled under optional data.resultDetails. The latter can report that the configuration was disabled without establishing why (2026-11-07 and 2026-12-27, lines 20–24). The remaining request schema, test example and acknowledgement instructions are unchanged (2026-11-07 and 2026-12-27, lines 11–18, 20–28, 30–51, 52–60). The shorter list does not establish runtime removal of skipped, an effective date or a change to other webhooks.

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-11-07

The following summary and its line numbers refer to the 2026-11-07 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-07

Captured incoming `balancePlatform.balanceAccountSweepExecution.failed` webhook reference. Adyen sends this event when a balance-account sweep execution fails. It reports an execution outcome, distinct from creating or deleting the sweep configuration and from a booked transfer or bank receipt. See [[adyen]] and [[adyen-platforms]].

### Key takeaways · 2026-11-07

- The request-body table marks `data`, `environment` (`test` or `live`) and `type` required; it does not separately mark the whole body required. Within `data`, balance-account ID, sweep-configuration ID, balance-platform ID, execution resource `id`, `result`, `resultDetails`, optional `transferId` and `triggeredAt` are all optional schema fields.
- `result` permits `succeeded`, `failed` and `skipped` in the shared execution payload, although this event type is specifically for failure. Optional `resultDetails` can carry reason, reason code and a boolean indicating a disabled sweep configuration. The example's `missingCapabilities` reason is illustrative, not an exhaustive failure rule.
- The event's `timestamp` is when it was queued; `triggeredAt` is when execution was triggered. The optional transfer ID does not itself establish transfer booking or payout arrival.
- Respond with any HTTP `2xx` to accept the webhook. The listed `200` response body has optional `notificationResponse`; acceptance is acknowledgement of delivery, not recovery, retry, successful payout, or funds movement. No authentication, retry, idempotency, or reversal contract is specified on this page.

### Detail locators · 2026-11-07

- Event name and trigger: raw lines 5–7.
- Request schema and identity/result fields: raw lines 9–28.
- Illustrative failed TEST payload: raw lines 30–51.
- Webhook acceptance response: raw lines 52–60.

### Related · 2026-11-07

- [[adyen-platforms]] — balance-account sweep and payout context.
- [[adyen]] — provider index.

## Raw Sources

- [[raw/adyen/api-explorer/balanceplatform-webhooks/latest/post/balancePlatform.balanceAccountSweepExecution.failed/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/balanceplatform-webhooks/latest/post/balancePlatform.balanceAccountSweepExecution.failed/2026-11-07|Sweep execution failed webhook, captured 2026-11-07]]

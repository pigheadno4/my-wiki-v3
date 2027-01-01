---
title: "Adyen Balance Platform webhook: payout schedule execution skipped"
type: source
date_ingested: 2026-10-31
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/balanceplatform-webhooks/latest/post/balancePlatform.balanceAccountPayoutScheduleExecution.skipped"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/balanceplatform-webhooks/latest/post/balancePlatform.balanceAccountPayoutScheduleExecution.skipped/2026-12-27.md"
  - "adyen/api-explorer/balanceplatform-webhooks/latest/post/balancePlatform.balanceAccountPayoutScheduleExecution.skipped/2026-09-15.md"
tags: [adyen, balance-platform, webhooks, managed-payouts]
---

## Overview

The December 27, 2026 Balance Platform Webhooks API Explorer reference describes the POST event balancePlatform.balanceAccountPayoutScheduleExecution.skipped. Adyen says it sent this notification when a scheduled payout execution was skipped. The reference describes an incoming webhook, gives no merchant operation for skipping a payout and leaves continued delivery unresolved. The latest route specifies no numbered API version (lines 1–7).

## Key takeaways

The webhook body requires data, environment (test or live) and type. The optional timestamp records when the event was queued (December 27, lines 11–14 and 24–26).

Every listed property of data is optional. These include the source balance account, managed payout schedule and balance platform identifiers, result, resultDetails and triggeredAt, which records when execution was triggered. Within resultDetails, reason, reasonCode and transferId are optional. The numeric reason code has string type. The transferId description does not establish that every skipped execution created a transfer (lines 15–23).

The response section lists 200 Success and explicitly allows the receiver to accept the webhook with any HTTP 2xx status. The notificationResponse string is optional. Accepting the webhook does not establish whether a payout occurred or a bank received funds (lines 28–36).

> [!info] Documentation changes
> On 2026-09-15, line 7 said Adyen “sends” the webhook when execution “is skipped”. On 2026-12-27, line 7 says Adyen “sent” it when execution “was skipped”. The earlier wiki summary ingested on 2026-10-31 accurately reflected the September capture but would overstate the evidence if read as confirmation of continued December delivery. The wiki also reports that the December Platforms catalog omitted the skipped event from its execution listings. Neither that omission nor the tense change establishes retirement, an effective date or reclassification as a failed execution. The POST event name, request schema and acceptance rules are unchanged (2026-09-15, lines 5 and 11–36, and 2026-12-27, lines 5 and 11–36).

## Related

- [[adyen]] · [[adyen-webhooks]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This captured Balance Platform Webhooks API Explorer POST reference describes the incoming `balancePlatform.balanceAccountPayoutScheduleExecution.skipped` event. Adyen sends it when a scheduled payout execution is skipped. It describes an event, not a merchant request to execute or skip a payout. The `latest` URL label does not state a numbered webhook API version. See [[adyen-webhooks]], [[adyen-platforms]], and [[adyen]].

### Key takeaways · 2026-09-15

- The event body requires `data`, `environment` (`test` or `live`), and `type`; `timestamp` is optional and records when the event was queued.
- All listed properties inside `data` are marked optional: `balanceAccountId` (source balance account), `balanceAccountPayoutScheduleId` (managed payout schedule), `balancePlatform`, `result`, `resultDetails`, and `triggeredAt` (execution trigger time). Within optional `resultDetails`, `reason`, `reasonCode` (a string containing a numeric code), and `transferId` are also marked optional. The `transferId` description calls it an identifier of a transfer created for the execution; the schema does not guarantee that a skipped event includes one or that a transfer completed.
- The page gives no request example, result values, reason-code mapping, or state-transition sequence. The skipped notification alone does not prove a payout was sent, booked, settled, returned, or received by a bank. The response table says any HTTP `2xx` accepts the webhook; `notificationResponse` is optional. This reference does not establish delivery ordering, retry, deduplication or signature rules.

### Detail locators · 2026-09-15

- Event name and trigger: pinned raw lines 5–7.
- Required envelope and optional execution, reason and transfer fields: pinned raw lines 11–26.
- Acknowledgment response: pinned raw lines 28–36.

### Related · 2026-09-15

- [[adyen-webhooks]] — webhook family and receipt context.
- [[adyen-platforms]] — platform managed-payout context.
- [[source-adyen-docs-platforms-managed-payouts-view-payout-executions]] — separate schedule execution and transfer lifecycle guide.

## Raw Sources

- [[raw/adyen/api-explorer/balanceplatform-webhooks/latest/post/balancePlatform.balanceAccountPayoutScheduleExecution.skipped/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/balanceplatform-webhooks/latest/post/balancePlatform.balanceAccountPayoutScheduleExecution.skipped/2026-09-15|Payout schedule execution skipped webhook reference, captured 2026-09-15]]

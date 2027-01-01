---
title: "Balance Platform webhook: sweep execution skipped"
type: source
date_ingested: 2026-11-07
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/balanceplatform-webhooks/latest/post/balancePlatform.balanceAccountSweepExecution.skipped"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/balanceplatform-webhooks/latest/post/balancePlatform.balanceAccountSweepExecution.skipped/2026-12-27.md"
  - "adyen/api-explorer/balanceplatform-webhooks/latest/post/balancePlatform.balanceAccountSweepExecution.skipped/2026-11-07.md"
tags: [adyen, balance-platform, webhooks, sweeps]
---

## Overview

The December 27, 2026 Balance Platform Webhooks latest reference describes POST balancePlatform.balanceAccountSweepExecution.skipped in the past tense. Adyen sent this notification when a sweep execution was skipped. The reference leaves current delivery unresolved (lines 5–7).

## Key takeaways

The request requires data, environment (test or live) and type. All listed data fields are optional, including the source balance account and sweep configuration identifiers, result, resultDetails and triggeredAt. The optional data.triggeredAt records the execution trigger time, while the optional top-level timestamp records when the event was queued (December 27, lines 11–28).

The data.result description lists succeeded for a completed payout and failed for a payout left incomplete by an error. The test example still shows skipped with data.resultDetails.reasonCode set to noBalanceToPayOut. The example establishes no universal cause. Optional data.resultDetails can include a reason, reason code, configuration-disabled flag or transfer ID (December 27, lines 19–24 and 30–51).

The receiver can accept this webhook with any 2xx HTTP status. The 200 response table marks notificationResponse optional. Acknowledgment establishes no payout or transfer outcome (December 27, lines 52–60).

> [!warning] Contradiction
> Conflict identified by the wiki between the December result description and the retained skipped example. On 2026-11-07, line 7 said Adyen sends the webhook, and line 19 listed skipped for a sweep payout that was not triggered as expected. On 2026-12-27, line 7 changed to past tense and line 19 retained only succeeded and failed. Both captures retain the skipped POST event heading (line 5), the same request fields and requiredness (lines 11–28), the skipped test example (lines 30–51) and the same acknowledgment instructions (lines 52–60).
>
> The 2026-11-07 wiki source called result an enum (line 19) and asserted that acceptance does not change the sweep result (line 20). Its reciprocal webhook concept entry asserted that acceptance does not trigger a transfer (line 36). Both the 2026-11-07 and 2026-12-27 captures describe data.result as an optional string with possible results (line 19) and specify how to accept delivery without defining either receiver-side effect (lines 52–60). The December edits establish neither cessation of delivery nor runtime rejection of skipped.

## Related

- [[adyen]] · [[adyen-webhooks]]

## Historical snapshot · 2026-11-07

The following summary and its line numbers refer to the 2026-11-07 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-07

This captured Balance Platform webhook reference describes an inbound `balancePlatform.balanceAccountSweepExecution.skipped` event that Adyen sends when a sweep execution is skipped. It is a notification to the receiver, not an outbound sweep command. See [[adyen]] and [[adyen-webhooks]].

### Key takeaways · 2026-11-07

- The request schema requires top-level `data`, `environment` (`test` or `live`), and `type`. Within required `data`, balance account, sweep configuration, platform and resource identifiers, `result`, `resultDetails`, and `triggeredAt` are all marked optional. `timestamp`, when present, is when the event was queued.
- The `result` enum distinguishes `succeeded`, `failed`, and `skipped`; `skipped` means the sweep payout was not triggered as expected. Optional `resultDetails` can carry a reason, reason code, disabled-configuration flag, or transfer ID. The sample's `noBalanceToPayOut` reason is illustrative, not a universal skipped cause.
- The documented 200 response schema has optional `notificationResponse` and says to respond with any `2xx` HTTP status to accept the webhook. Receiver acceptance does not change the sweep result or prove any payout, transfer booking, settlement, or bank receipt.

### Detail locators · 2026-11-07

- Event purpose and request-body field table: raw lines 5–28.
- Illustrative skipped event payload: raw lines 30–51.
- Receiver response and acknowledgment: raw lines 52–60.

### Related · 2026-11-07

- [[adyen-webhooks]] — Adyen webhook receipt and acknowledgment.

## Raw Sources

- [[raw/adyen/api-explorer/balanceplatform-webhooks/latest/post/balancePlatform.balanceAccountSweepExecution.skipped/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/balanceplatform-webhooks/latest/post/balancePlatform.balanceAccountSweepExecution.skipped/2026-11-07|Balance Platform skipped sweep-execution webhook (2026-11-07)]]

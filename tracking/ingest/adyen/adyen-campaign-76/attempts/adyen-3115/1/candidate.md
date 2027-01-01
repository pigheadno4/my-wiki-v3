---
title: "Adyen Configuration webhooks v2 overview"
type: source
date_ingested: 2026-10-31
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/balanceplatform-webhooks/latest/overview"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/balanceplatform-webhooks/latest/overview/2026-12-27.md"
  - "adyen/api-explorer/balanceplatform-webhooks/latest/overview/2026-09-15.md"
tags: [adyen, webhooks, balance-platform, configuration]
---

## Overview

The December 27, 2026 API Explorer overview identifies Configuration webhooks v2. When a platform event occurs, Adyen sends an HTTP POST containing event details in the request body to a URL on the receiver’s server. Updating internal statuses after a capability status change is an example of how the receiver can use the information (lines 5–10).

## Key takeaways

The catalog covers account holders, balance accounts, recurring top-ups and managed payout schedules. It distinguishes automatic schedule application failure from failed, skipped and successful payout schedule executions (December 27, 2026, lines 17–30 and 37–39).

Sweep creation, deletion and updates have separate entries from failed, skipped and successful sweep executions (lines 31–36). The remaining entries cover card orders, mandates, network tokens, payment instruments and score signals (lines 40–48).

The table supplies POST event names and summaries. It gives no payload schemas, acknowledgement codes, authentication requirements or delivery guarantees. An execution label alone does not establish transfer booking, settlement or bank receipt (lines 12–48).

> [!info] Documentation changes
> On 2026-09-15, lines 31–36 listed sweep creation, deletion and updates followed immediately by platform-level payout schedules. On 2026-12-27, lines 31–39 retain those entries and insert three POST events at lines 34–36 for balancePlatform.balanceAccountSweepExecution.failed, balancePlatform.balanceAccountSweepExecution.skipped and balancePlatform.balanceAccountSweepExecution.succeeded. The v2 description, POST direction, optional status-update example and earlier rows remain unchanged (both captures, lines 5–33), as do the remaining rows (2026-09-15, lines 34–45 and 2026-12-27, lines 37–48). The wiki’s statement that December lists only failed and successful payout schedule executions would be too broad if applied to this overview. Both captures explicitly list balancePlatform.balanceAccountPayoutScheduleExecution.skipped at line 29. Neither capture establishes actual delivery or when support began.

## Related

- [[adyen]] · [[adyen-webhooks]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Captured API Explorer overview headed **Configuration webhooks v2**. Adyen describes events on a platform, including account-holder capability changes and sweep-configuration changes, for which it sends an HTTP POST with event details to a URL on the receiver's server. The `POST` rows below describe incoming webhook types, not merchant-initiated API calls. See [[adyen]], [[adyen-webhooks]], and [[adyen-platforms]].

### Key takeaways · 2026-09-15

- The catalog lists account-holder, balance-account, recurring-top-up, managed-payout-schedule, sweep, card-order, mandate, network-token, payment-instrument, and score-signal events. It distinguishes create/update/delete event names where listed, plus payout-schedule automatic-application failure and execution failed/skipped/succeeded names. These are route labels and summaries; the overview does not define event payload fields or what each named outcome proves.
- The page suggests using webhook information to update internal statuses when a capability status changes. That example does not define a required status transition or establish verification, authorization, transfer booking, payout settlement, or bank receipt.
- The captured heading names v2 while the trusted URL contains `latest`; this snapshot alone does not prove a currently served version. The overview does not specify event delivery order, retry or deduplication behavior, authentication or signature rules, or failure/reversal semantics beyond the listed event names. Follow the individual event reference and relevant webhook guidance for those details.

### Detail locators · 2026-09-15

- Family name, sender, receiver, POST direction and illustrative uses: pinned raw lines 5–10.
- `## Endpoints` → `### General`: event names and summaries, pinned raw lines 12–45.

## Raw Sources

- [[raw/adyen/api-explorer/balanceplatform-webhooks/latest/overview/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/balanceplatform-webhooks/latest/overview/2026-09-15|Captured Configuration webhooks v2 overview (2026-09-15)]]

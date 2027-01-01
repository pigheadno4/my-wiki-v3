---
title: "Webhook structures and types for platforms | Adyen Docs"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/webhook-types"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/webhook-types/2026-12-27.md"
  - "adyen/docs/platforms/webhook-types/2026-09-15.md"
tags: [adyen, platforms, webhooks, transfers, balances]
---

## Overview

The December 27, 2026 Adyen for Platforms catalog identifies webhook types for resource changes, request initiation and funds movements. The general body contains data, environment and type. Only some events include data.status. The balancePlatform.accountHolder.created example uses the test environment (lines 21–80).

## Key takeaways

Managed payout schedules can apply to a balance platform or balance account. Successful execution means payout initiation. Check resultDetails for the transferId or failure reason. Failures persist until the cause is resolved (lines 100–112).

Ask your Adyen contact to enable balancePlatform.score.triggered. Onboarding on invite reports default resources Adyen created for the account holder (lines 129–143).

For a payment method addition request scheduled for removal in 30 days, provide missing KYC information. After removal, submit another request (lines 145–153).

Use transfer webhooks instead of deprecated payment webhooks. Distinguish transfer requests by category, type and counterparty (lines 155–174, 200–211).

Balance changes have a separate webhook despite omission from the opening subscription list. After more than 20 days of negative balance, the compensation warning reports a scheduled automatic transfer from the platform’s liable balance account. Report creation signals download readiness (lines 27–34, 176–198).

> [!info] Documentation changes
> On 2026-09-15, the managed payout table included balancePlatform.balanceAccountPayoutScheduleExecution.skipped when conditions were unmet, such as insufficient balance, and said no action was required (lines 109–111). On 2026-12-27, the table lists only succeeded and failed for execution (lines 111–112). The omission does not establish that Adyen stopped sending skipped events or reclassified them as failures. Both captures distinguish successful initiation from persistent failure. The 2026-09-15 wiki summary’s broad reference to payment method removal needs qualification. Although both introductory descriptions mention removal requests, the removal rows concern a request to add a payment method, not removal of an existing payment method (2026-09-15 lines 146–152, 2026-12-27 lines 147–153). The earlier wiki also shortened event names. The full transfer creation type is balancePlatform.transfer.created in both captures (2026-09-15 line 160, 2026-12-27 line 161). Payment webhooks were already deprecated on 2026-09-15 (lines 199–201) and remain so on 2026-12-27 (lines 200–202).

## Related

- [[adyen]] · [[adyen-webhooks]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen for Platforms catalog maps webhook families, event `type` values, broad payload structure and object-specific meanings. It is a routing reference for asynchronous platform events, not evidence that a particular subscription was configured, an event was delivered, a payout reached a bank, or funds actually moved. See [[adyen]], [[adyen-platforms]], and [[adyen-webhooks]].

### Key takeaways · 2026-09-15

- The catalog says webhooks may follow resource creation/update, request initiation, or funds movement. A general body has `data`, `environment` and `type`; `data` varies by type and some types include `data.status`. The listed initial groups are Configuration, onboarding on invite, payment method, Transfer, negative-balance warning and Report, while a separate Balance section also appears later (raw lines 19–46, 175–181).
- Configuration events cover account holders, balance accounts, managed payout schedules at balance-platform/balance-account/payout-execution grains, custom payout sweeps, payment instruments and an optionally enabled risk signal. A payout-schedule execution `succeeded` means a payout was initiated and its resulting `transferId` is in `resultDetails`; skipped/failed executions have distinct reasons. Schedule creation or an initiated payout does not prove booking or beneficiary-bank receipt (raw lines 80–132).
- Onboarding-on-invite `accountHolder.onboarded` concerns default resources; payment-method events concern request outcomes/removal; transfer `created` is a request and `updated` is a request status change. The table distinguishes payment/capture, refund, chargeback, payout, internal transfer and third-party bank transfer using category/type/counterparty fields. These are object/event distinctions, not one interchangeable payment status (raw lines 134–173).
- Balance `balanceAccount.balance.updated` reports a balance change. The negative-balance compensation warning reports a transfer scheduled after more than 20 days negative balance, and report-created means a report is ready for download. Legacy payment webhook types are explicitly deprecated in favor of transfer webhooks; their status examples must not be used as the current platform event path (raw lines 175–210).
- Some managed-payout schedule rows visibly include spaces after `balancePlatform.` in rendered link labels. Consult the linked API Explorer schema for exact event identifiers and payloads rather than copying those labels verbatim (raw lines 100–111). The example `accountHolder.created` payload is a test illustration, not a delivered event for a real account (raw lines 48–78).

### Detail locators · 2026-09-15

- General structure/example: raw lines 34–78.
- Configuration resource and payout-schedule event tables: raw lines 80–132.
- Onboarding, payment method, Transfer event distinctions and classification table: raw lines 134–173.
- Balance, negative-balance warning, report, and deprecated payment groups: raw lines 175–210.

### Related · 2026-09-15

- [[adyen-webhooks]]
- [[adyen-platforms]]
- [[source-adyen-docs-platforms-payout-webhooks]]

## Raw Sources

- [[raw/adyen/docs/platforms/webhook-types/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/webhook-types/2026-09-15|Pinned Adyen platform webhook types catalog]]

---
title: "Adyen Managed Risk webhook — blocked balance released"
type: source
date_ingested: 2026-10-31
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/managed-risk-webhooks/latest/post/balancePlatform.managedRisk.balance.block.released"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/managed-risk-webhooks/latest/post/balancePlatform.managedRisk.balance.block.released/2026-12-27.md"
  - "adyen/api-explorer/managed-risk-webhooks/latest/post/balancePlatform.managedRisk.balance.block.released/2026-09-15.md"
tags: [adyen, managed-risk, webhooks, balance-platform]
---

## Overview

The 2026-12-27 Managed Risk Webhooks latest reference marks POST balancePlatform.managedRisk.balance.block.released as deprecated. Adyen directs subscribers to the Balance Webhooks v1 event balancePlatform.balanceAccount.balance.block.released instead. The deprecated webhook reports when previously blocked funds associated with a balance account are released and become available. It does not initiate a release or confirm a payout (lines 5–9, 17–24).

## Key takeaways

The request requires data, environment (test or live) and type. Within data, accountHolder, balanceAccount and amount are required. Each resource’s description, id and reference are optional. The released amount requires a three-character ISO currency code and an integer value in minor units (2026-12-27, lines 13–27, 38–40).

The platform identifier, batch reference and blockedBalanceBefore and blockedBalanceAfter snapshots are optional. Each supplied snapshot requires currency and value. Optional data.creationDate records the trigger time, data.valueDate the release time and top-level timestamp the queue time (lines 28–39).

The test example shows a release of 25000 EUR minor units and negative blocked balances. It establishes no general sign rule (lines 42–79). The receiver can acknowledge delivery with any HTTP 2xx code. The reference shows 200 Success and marks notificationResponse optional (lines 80–88).

> [!info] Documentation changes
> The 2026-09-15 reference described the release event without a deprecation notice (lines 5–9). The 2026-12-27 capture is the first of the two to mark it deprecated and direct subscribers to Balance Webhooks v1 balancePlatform.balanceAccount.balance.block.released (lines 5–11). The trigger, request schema, test example and acknowledgement instructions are unchanged (2026-09-15, lines 7–38, 40–77, 78–86 and 2026-12-27, lines 9–40, 42–79, 80–88). The 2026-10-31 wiki summary went beyond the example by giving a converted amount of EUR 250. Both captures specify EUR and 25000 minor units without stating the conversion factor (2026-09-15, lines 19–21, 51–54 and 2026-12-27, lines 21–23, 53–56). The new notice gives no effective date, shutdown date or assurance of replacement payload compatibility.

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 API Explorer `latest` snapshot defines the incoming `balancePlatform.managedRisk.balance.block.released` webhook. Adyen sends it when previously blocked funds are released, making them available. It concerns Managed Risk blocked funds associated with a balance account; the webhook is not a merchant release API operation or a payout result. See [[adyen]], [[adyen-platforms]] and [[adyen-webhooks]].

### Key takeaways · 2026-09-15

- The request table requires top-level `data`, `environment` (`test` or `live`) and `type`; `timestamp` is optional and means when the event was queued. Within `data`, `accountHolder`, `amount` and `balanceAccount` are required objects. The released `amount` has required ISO currency and integer value in minor units. The account-holder and balance-account resource IDs and references are optional properties of their required parent objects.
- Optional `balancePlatform` identifies the balance platform; optional `batchReference` identifies the released batch. `blockedBalanceBefore` and `blockedBalanceAfter` are optional amount objects, each with required currency and minor-unit value if present. `creationDate` is when the event was triggered, while `valueDate` is when the amount was released; both are optional and the page gives ISO 8601 extended-format examples.
- The sample's released amount has currency `EUR` and numeric value `25000` in minor units (EUR 250); it also shows negative blocked-balance values before and after. It illustrates one event and does not define a universal sign convention, payout, bank receipt or settlement result.
- The response section shows `200 Success` and says to respond with any `2xx` HTTP status code to accept the webhook. That receiver acknowledgement is distinct from the release event.

### Detail locators · 2026-09-15

- Event identity and purpose: raw lines 5–7. Full request schema, including optional resource identifiers, amount units and distinct dates: raw lines 9–38.
- Test-environment JSON example with account holder, balance account, released amount, batch reference and blocked-balance snapshots: raw lines 40–77. Receiver response: raw lines 78–86.

### Related · 2026-09-15

- [[adyen]] — provider context.
- [[adyen-platforms]] — balance-platform context.
- [[adyen-webhooks]] — incoming webhook and acknowledgement context.

## Raw Sources

- [[raw/adyen/api-explorer/managed-risk-webhooks/latest/post/balancePlatform.managedRisk.balance.block.released/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/managed-risk-webhooks/latest/post/balancePlatform.managedRisk.balance.block.released/2026-09-15|Adyen Managed Risk balance block released webhook, captured 2026-09-15]]

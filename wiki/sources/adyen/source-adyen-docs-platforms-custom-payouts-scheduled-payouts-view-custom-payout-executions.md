---
title: "View Adyen Platforms custom payout schedule executions"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/custom-payouts/scheduled-payouts/view-custom-payout-executions"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/custom-payouts/scheduled-payouts/view-custom-payout-executions/2026-12-27.md"
  - "adyen/docs/platforms/custom-payouts/scheduled-payouts/view-custom-payout-executions/2026-09-15.md"
tags: [adyen, platforms, custom-payouts, scheduled-payouts, sweep-executions]
---

## Overview

The 2026-12-27 Adyen for Platforms guide explains how to inspect custom payout schedule executions on a balance account. If the balance is zero or below targetAmount, or the schedule is disabled, Adyen does not execute the payout, show an Events entry or send an execution webhook (lines 19–21, 60, 103).

## Key takeaways

Customer Area users need Balance platform base role and Configure scheduled payouts. Select the account holder’s balance account, then the custom schedule under Scheduled transfers. Events shows the next payout date and past execution dates and statuses. Sent means created and sent. Failed indicates an error that will persist until its cause is resolved (2026-12-27, lines 30–31, 39–49, 57–58).

The Configuration API credential needs Bank Scheduled Payouts Merchant Role. GET /balanceAccounts/{balanceAccountId}/sweeps/{id}/executions returns sweepExecutions (lines 29, 66–94).

Subscribe to Configuration and Transfer webhooks. Successful executions supply resultDetails.transferId. Follow the transfer separately through authorization, capture or possible bank return. Execution success does not establish bank receipt (lines 32–33, 107–111, 187–191).

Failed executions report reason and reasonCode. A final failure disables the schedule and sets sweepConfigurationDisabled to true. The API example instead shows sweepDisabled as a string. The API example and failure table use counterpartyAccountBlocked, while the test webhook shows counterpartyBlocked (lines 86–91, 136–162, 174–183).

> [!warning] Contradiction
> Conflict between the 2026-09-15 and 2026-12-27 guidance on untriggered custom payouts. On 2026-09-15, Events included Not sent for unmet conditions such as low balance, with no action required. The API example showed skipped executions for no balance and disabled schedules. The guide also described a skipped webhook and listed four skip reasons (lines 55–57, 80–97, 149–158, 174–202). On 2026-12-27, a zero balance, a balance below targetAmount or a disabled schedule means no execution, no Events entry and no execution webhook (lines 57–60, 99–103). The revised API example shows only succeeded and failed, and the reason table lists failures only (lines 74–94, 136–153). These omissions do not establish that the API can never return skipped or explain every former skip case. Both guides retain the viewing roles, execution endpoint, final-failure disabling and separate transfer tracking (2026-09-15, lines 27–31, 63–65, 206–213, 240–242, and 2026-12-27, lines 29–33, 66–68, 155–162, 189–191).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen for Platforms guide explains how to inspect each *execution* of a custom payout schedule on a balance account. An execution is a payout initiated by that schedule. Customer Area Events and a Configuration API executions endpoint show whether that attempt was sent, skipped, or failed; a successful execution supplies the resulting transfer ID. The execution result identifies schedule initiation, while the resulting bank-transfer lifecycle and eventual beneficiary bank receipt require separate evidence.

### Key takeaways · 2026-09-15

- For API viewing, the Configuration API credential needs `Bank Scheduled Payouts Merchant Role`. Customer Area viewing needs `Balance platform base role` and `Configure scheduled payouts`. To track execution and resulting fund movement, the page asks for Configuration and Transfer webhooks. The Customer Area route is account holder → balance account → **Scheduled transfers** → custom schedule → **Events**, which shows next payout and past execution dates/statuses. The UI distinguishes a managed schedule's estimated arrival time from a custom schedule's transfer schedule.
- Customer Area execution statuses are **Sent** (payout created and sent), **Not sent** (conditions did not trigger payout, such as low balance), and **Failed** (error, including bank-account or capability issues). The page says failed schedules will continue failing until the root cause is resolved. These labels describe scheduled attempt status, not beneficiary-bank receipt.
- The Configuration API `GET /balanceAccounts/{balanceAccountId}/sweeps/{id}/executions` returns a `sweepExecutions` array with execution IDs, `triggeredAt`, `result`, and details. The sample shows `succeeded` with `transferId`, `skipped` with `noBalanceToPayOut` or `disabledConfiguration`, and `failed` with a blocked-counterparty reason. Use the resulting transfer ID to follow the separate transfer lifecycle; a successful sweep execution does not establish booked or bank-received payout.
- Configuration webhooks describe `balancePlatform.balanceAccountSweepExecution.succeeded`, `.skipped`, and `.failed`. Success includes the sweep and execution IDs plus `resultDetails.transferId`; skip/failure includes reason and reason code. The reason table includes low balance/threshold or disabled/manual skip, and failures such as insufficient reserve collateral, routing, counterparty, capability, account hierarchy, amount, or address problems. A failure may be flagged final, disabling the schedule; the failed webhook's `sweepConfigurationDisabled` boolean reports that condition. The API example instead shows `sweepDisabled` as a string, and the blocked-counterparty reason code differs between its table/API example and failed webhook sample; treat these as example inconsistencies and verify actual payload schema.
- After a successful execution triggers a funds transfer, Transfer webhooks provide its later status, including authorization, capture, or a possible bank return. A `Sent` UI state, `succeeded` execution, or downstream balance booking is not evidence of beneficiary bank receipt. The illustrated webhook payloads use the TEST environment.

### Detail locators · 2026-09-15

- `## Requirements` and `## View payout schedule executions in Customer Area`: access roles, webhook subscriptions, UI path and managed/custom schedule display distinction.
- `### Execution event statuses and reasons`: Sent, Not sent, Failed meanings and root-cause warning.
- `## View payout schedule executions through API`: Configuration API endpoint and `sweepExecutions` response example.
- `## Execution results and reasons`: webhook event types, reason-code table, `sweepConfigurationDisabled` final-failure behavior and example inconsistencies.
- `### Track fund movements`: follow the resulting transfer with Transfer webhooks, including possible return.

### Related · 2026-09-15

- [[adyen-platforms]] — main Platforms concept and source route.
- [[source-adyen-docs-platforms-custom-payouts-scheduled-payouts]] — custom payout schedule configuration.
- [[source-adyen-docs-platforms-custom-payouts]] — custom payout overview and bank-transfer scope.
- [[adyen]] — provider profile.

## Raw Sources

- [[raw/adyen/docs/platforms/custom-payouts/scheduled-payouts/view-custom-payout-executions/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/custom-payouts/scheduled-payouts/view-custom-payout-executions/2026-09-15|Adyen view custom payout executions (fetched 2026-09-15)]]

---
title: "Adyen for Platforms custom scheduled payouts"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/custom-payouts/scheduled-payouts"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/custom-payouts/scheduled-payouts/2026-12-27.md"
  - "adyen/docs/platforms/custom-payouts/scheduled-payouts/2026-09-15.md"
tags: [adyen, platforms, scheduled-payouts, sweeps, balance-accounts]
---

## Overview

The 2026-12-27 Adyen for Platforms guide explains how a platform schedules automatic payouts from a balance account to a user's verified bank account. Meeting all schedule conditions triggers a transfer request. Regional bank transfer cutoffs affect expected receipt time (lines 19–23, 42–53).

## Key takeaways

The platform needs the specified Transfers API and Customer Area roles. The user needs sendToTransferInstrument, and the account holder and destination transfer instrument must share a legal entity. Adyen recommends calculating routes first (lines 31–40).

Create a schedule in Customer Area or through Configuration API POST /balanceAccounts/{balanceAccountId}/sweeps. The API uses the balance account's time zone for cron evaluation. Schedules default to active and support PATCH updates (lines 57–101, 132–144, 471–475).

The default payout covers the available balance. The trigger is inclusive. To retain a target balance, set the trigger above the target. For a fixed payout, set it at least as high as the payout (lines 518–528).

Adyen recommends recognizable descriptions and documents fallbacks (lines 122–124, 146–148). Priorities affect speed and fees. Each must have a valid route at configuration, and execution uses the first valid route for the amount (lines 1212–1218). Schedule creation, execution, transfer status and account deduction are distinct from bank receipt (lines 1491–1540).

> [!warning] Contradiction
> Conflict within the examples persists across captures. On 2026-09-15 the Wednesday curl request used USD, while SDK requests and the response showed EUR (lines 140–155, 185–189, 352–361, 413–418, 431–455). On 2026-12-27 the Wednesday curl and SDK requests use USD, but the response still shows EUR (lines 150–165, 202–206, 393–403, 459–464, 477–501). This does not establish currency conversion. Under Priorities, the 2026-09-15 curl and several SDK examples set bank priorities, while Python and TypeScript set amounts (lines 849–889, 995–1069). On 2026-12-27 only curl in that section sets bank priorities. The SDK examples set trigger and target amounts instead (lines 1220–1489). The route rules remain unchanged (2026-09-15 lines 841–847, 2026-12-27 lines 1212–1218).
>
> The 2026-09-15 guide described platform defaults and explicit overrides (lines 37, 509–513). Both creation paths on 2026-12-27 add a recommendation to use recognizable descriptions and explain the fallback to a configured account or platform description, then EXT BAL SWEEP followed by the sweep execution ID (lines 122–124, 146–148, 845–849). The placeholder table shows the reference without the prefix (lines 859–860). Both captures use referenceForBeneficiary in the API table but remittanceForBeneficiary in the placeholder instructions (2026-09-15 lines 132–133, 513, 2026-12-27 lines 138–139, 849). Neither establishes that the fields are interchangeable.
>
> The API tables retain an inclusive trigger despite examples saying the balance exceeds the threshold (2026-09-15 lines 476–482, 2026-12-27 lines 522–528). Tracking instructions and the Customer Area view remain unchanged (2026-09-15 lines 1099–1140, 2026-12-27 lines 1519–1560).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen for Platforms guide, last modified 2022-04-20 and captured 2026-09-15, describes configuring an automatic custom payout schedule from a balance account to a user's verified bank account represented by a transfer instrument. A schedule evaluates timing and balance conditions, then triggers a transfer request when all conditions are met. Creating or updating a sweep configuration is distinct from executing a transfer and from beneficiary bank receipt. The page does not identify a merchant of record, legal owner of funds, current account eligibility, or a successful live payout.

### Key takeaways · 2026-09-15

- Prerequisites include a Platforms integration; a Transfers API credential with **TransferService Webservice Initiate role**; Customer Area **Balance platform base role** and **Configure scheduled payouts**; the user's **sendToTransferInstrument** capability; and an account holder and transfer instrument linked to the same legal entity. The guide recommends calculating available transfer routes before configuration. It does not establish that a particular user or bank route has been verified or enabled.
- Create a schedule in Customer Area or with Configuration API POST `/balanceAccounts/{balanceAccountId}/sweeps`. The API guide names the destination transfer instrument, payout currency, `schedule.type: cron`, `schedule.cronExpression` evaluated in the balance account's time zone, and `type: push`. The response includes an ID and default `active` status; PATCH can update the schedule. `balancePlatform.balanceAccountSweep.created` and `.updated` webhooks concern schedule creation and updates, not money arriving at the bank. Examples use test endpoints and differ in their illustrated currencies, so each example must be read in its own context.
- By default, the API schedule pays out the available balance at evaluation. Optional `triggerAmount` requires available balance at least that high; `targetAmount` keeps an amount on the balance account and requires `triggerAmount` higher than `targetAmount`; `sweepAmount` fixes the payout size and requires `triggerAmount` at least that amount. Customer Area also offers all-available, maintained-balance and specific-amount choices plus a minimum balance trigger. These conditions gate an initiated transfer request; they do not promise receipt at the scheduled time.
- A bank-transfer priority or ordered list affects route speed and fees. When setting priorities, specify `category: bank`; the guide says all listed priorities must have valid routes at configuration, while execution uses the first priority yielding a valid route for the transfer amount. Some routes impose amount limits. The unspecified default priority differs by region. Regional method cutoffs affect expected bank receipt time, so scheduled evaluation time is not a delivery guarantee. The source gives no general business-day, approval, cancellation, insufficient-funds retry or returned-payout rule; consult the linked route and payout-execution guidance for those outcomes.
- For movements, use Customer Area plus transfer-created/updated, `balanceAccountSweepExecution`, and transaction-created webhooks. They have different grains: scheduled sweep configuration, execution result, transfer status, and deduction from a balance account. The page says transfer updates include an event history and sequence number. None alone is beneficiary bank receipt proof.

### Detail locators · 2026-09-15

- `Requirements` and `How it works` — roles, capability, shared legal entity, route recommendation, schedule conditions and transfer-request trigger (raw lines 23–51).
- `Create a custom payout schedule` / `Customer Area` — balance account, destination instrument, currency, trigger, amount mode, frequency, timing and priority controls (lines 53–118).
- `Create a custom payout schedule` / `API` — POST sweep fields, cron time zone, push direction, default status, PATCH route and creation webhook; test curl and library examples carry different sample currencies (lines 120–458).
- `Optional configuration` / `Sweep configuration` — available-balance default, trigger/target/sweep amount relationships and illustrative EUR balances (lines 460–503).
- `Dynamic transfer statement description` and `Priorities` — placeholder descriptions, reconciliation reference, bank category, ordered priorities and amount-dependent route limit (lines 507–526, 830–847).
- `Track fund movements` and `View sweep details` — execution/transfer/transaction event distinctions and Customer Area schedule view (lines 1071–1140).

### Related · 2026-09-15

- Company: [[adyen]]
- Main concept: [[adyen-platforms]]

## Raw Sources

- [[raw/adyen/docs/platforms/custom-payouts/scheduled-payouts/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/custom-payouts/scheduled-payouts/2026-09-15|2026-09-15 custom scheduled payouts guide]]

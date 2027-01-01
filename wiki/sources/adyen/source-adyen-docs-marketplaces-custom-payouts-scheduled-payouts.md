---
title: "Adyen Marketplaces custom scheduled payouts"
type: source
date_ingested: 2026-10-21
original_format: webpage
canonical_url: "https://docs.adyen.com/marketplaces/custom-payouts/scheduled-payouts"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/marketplaces/custom-payouts/scheduled-payouts/2026-12-27.md"
  - "adyen/docs/marketplaces/custom-payouts/scheduled-payouts/2026-09-15.md"
tags: [adyen, marketplaces, platforms, custom-payouts, scheduled-payouts, sweeps]
---

## Overview

The 2026-12-27 Adyen Marketplaces guide explains how a marketplace schedules automatic payouts from a balance account to a user's verified bank account. Meeting all schedule conditions triggers a transfer request. Regional bank-method cutoffs affect expected arrival (lines 19–23, 42–53).

## Key takeaways

The marketplace needs an Adyen for Platforms integration, the Transfers API credential's TransferService Webservice Initiate role and the Customer Area roles Balance platform base role and Configure scheduled payouts. The user needs sendToTransferInstrument. The account holder and transfer instrument must share a legal entity (lines 31–40).

Create the schedule in Customer Area or through Configuration API POST /balanceAccounts/{balanceAccountId}/sweeps. The API uses the balance account's time zone for cron evaluation. Status defaults to active and can be changed by PATCH (lines 55–101, 126–144, 471–475).

At setup, all configured priorities must lead to valid routes. At execution, Adyen uses the first priority with a valid route for the actual payout amount (line 1216).

The default payout covers all available funds. Available balance must meet any triggerAmount. To retain targetAmount, set the trigger strictly higher. For fixed sweepAmount, set it at least as high as the fixed amount (lines 516–528).

Use a recognizable description for reconciliation. If omitted, Adyen uses the configured account or platform description, otherwise EXT BAL SWEEP followed by the sweep execution ID (lines 122–124, 146–148). Track schedule configuration, execution, transfer status and debit separately. These events alone do not establish bank receipt (lines 1491–1542).

> [!warning] Contradiction
> Conflict within the examples persists across captures. On 2026-09-15 the Wednesday creation curl used USD while the SDK requests and sample response used EUR (lines 144–161, 164–193, 395–422, 431–455). On 2026-12-27 the SDK requests also use USD, but the response still shows EUR (lines 154–171, 174–210, 436–468, 477–501). This does not establish currency conversion. The priority PATCH curl still sets priorities and category, but the C# and TypeScript examples that previously did so now update targetAmount and triggerAmount, like the other SDK examples under that heading (2026-09-15 lines 849–895, 934–961, 1079–1099 and 2026-12-27 lines 1220–1266, 1305–1343, 1461–1488). The routing rules remain unchanged (2026-09-15 lines 839–847 and 2026-12-27 lines 1210–1218).
>
> The 2026-09-15 guide described optional descriptions, platform defaults and placeholders (lines 37, 132–133, 507–524). The 2026-12-27 guide adds the recognizable-description recommendation and explicit fallback in both creation paths (lines 122–124, 146–148). Its fallback wording associates the value with $transferReference, while the placeholder table shows only the 30-character reference without the EXT BAL SWEEP prefix (lines 148, 859). Both captures use referenceForBeneficiary in the creation table and remittanceForBeneficiary in the placeholder instructions (2026-09-15 lines 133, 513 and 2026-12-27 lines 139, 849). They do not establish that the names are interchangeable.
>
> December adds SDK examples for the minimum-balance update and revises creation and dynamic-description examples, with mixed SDK versions across sections (2026-09-15 lines 164–193, 484–503, 552–583, 867–895 and 2026-12-27 lines 174–210, 530–586, 888–926, 1238–1266). The threshold table still includes equality despite examples saying the balance exceeds the trigger (2026-09-15 lines 476–482 and 2026-12-27 lines 522–528). The webhook names, acknowledgement instruction and sequence count remain unchanged (2026-09-15 lines 1140–1151 and 2026-12-27 lines 1529–1540).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2022-modified, 2026-09-15-captured [[adyen]] Marketplace guide describes a custom payout schedule on a user's balance account in [[adyen-platforms]]. The schedule evaluates time and balance conditions, then initiates a transfer request to a verified bank account represented by a transfer instrument. Schedule creation, sweep execution, transfer status, balance-account debit and beneficiary-bank receipt are separate evidence stages; this guide does not prove any specific payout arrived.

### Key takeaways · 2026-09-15

- Prerequisites include an Adyen for Platforms integration, a Transfers API credential with **TransferService Webservice Initiate role**, Customer Area **Balance platform base role** and **Configure scheduled payouts**, the user's **sendToTransferInstrument** capability, and an account holder and transfer instrument linked to the same legal entity. The guide recommends checking available transfer routes and regional bank-method cutoffs; optional default platform transfer description setup uses Support. These are stated setup gates, not proof of a particular account's roles, capability or bank-route availability. See raw lines 19–38.
- Create a schedule in Customer Area or with Configuration API POST `/balanceAccounts/{balanceAccountId}/sweeps`. The API table specifies destination `counterparty.transferInstrumentId`, payout currency, `schedule.type=cron`, a `cronExpression` evaluated in the balance account's time zone, and `type=push`; optional bank `priorities` require `category=bank`. A created schedule has an ID and default **active** status, changeable by PATCH. A sweep-created or sweep-updated webhook confirms configuration, not payout or bank credit. See raw lines 53–99, 120–140, 425–458 and 1102–1128.
- By default, the API sweep targets all available balance at evaluation. Optional `triggerAmount` requires available balance at least that amount; `targetAmount` preserves a balance and requires `triggerAmount` higher than `targetAmount`; `sweepAmount` fixes the payout amount and requires `triggerAmount` at least `sweepAmount`. Customer Area offers corresponding all-available, maintained-balance and fixed-amount controls. When all schedule conditions hold, a transfer request is triggered, not a guaranteed final transfer. See raw lines 40–51, 71–99 and 460–503.
- Priorities can affect speed and fees. The page recommends an ordered list; it says all supplied priorities must have valid routes when configuring, then execution uses the first priority yielding a valid route for the actual amount. Unspecified priority defaults differ by region, and some routes have amount limits. The priority-update curl and some SDK examples show different fields; the creation curl uses USD while several SDK examples use EUR. Treat each test example as illustrative, and verify the intended currency/fields before implementation. See raw lines 144–422 and 839–1100.
- For observation, the page separates `balanceAccountSweepExecution` success/failure events from transfer-created/updated status changes and `balancePlatform.transaction.created` debit events. Transfer updates include event history and sequence number. Customer Area shows schedule and payout details. None of these labels alone establishes beneficiary-bank receipt; follow the transfer/return lifecycle for an actual case. See raw lines 1130–1171.

### Detail locators · 2026-09-15

- Scope, cutoff warning, roles/capability/legal-entity gates: raw lines 19–38.
- Conditions and Customer Area schedule controls: raw lines 40–118.
- Configuration API POST fields, balance-account time zone and TEST examples: raw lines 120–458.
- Optional trigger/target/fixed amount relationships and example: raw lines 460–503.
- Dynamic descriptions, short transfer reference, bank-priority route rules and discrepant update examples: raw lines 507–1102.
- Sweep-created webhook and execution/transfer/transaction tracking: raw lines 1104–1153.
- Schedule detail view: raw lines 1155–1171.

### Related · 2026-09-15

- [[adyen]] — provider profile.
- [[adyen-platforms]] — modern Marketplace balance-platform payout route.
- [[source-adyen-docs-platforms-custom-payouts-scheduled-payouts]] — separate Platforms URL with closely related guide; preserve provenance.
- [[source-adyen-docs-marketplaces-managed-payouts]] — Adyen-contact managed schedule, distinct from custom sweep configuration.
- [[adyen-payouts]] — separate legacy Payout API concept, not this balance-account sweep.

## Raw Sources

- [[raw/adyen/docs/marketplaces/custom-payouts/scheduled-payouts/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/marketplaces/custom-payouts/scheduled-payouts/2026-09-15|Configure custom payout schedules — pinned 2026-09-15 raw snapshot]]

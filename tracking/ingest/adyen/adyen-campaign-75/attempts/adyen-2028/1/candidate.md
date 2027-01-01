---
title: "Adyen Platforms sales-day fund settlement"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/settle-funds"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/settle-funds/2026-12-27.md"
  - "adyen/docs/platforms/settle-funds/2026-09-15.md"
tags: [adyen, platforms, settlement, balance-accounts, payouts]
---

## Overview

Adyen routes processed funds through a platform merchant account for splitting between users and the platform and settlement in their respective balance accounts. Under sales-day settlement, Adyen groups funds by capture day and settles each batch together after that sales day ends and the configured delay passes. Settlement does not establish bank receipt (December 27, lines 19, 38–42, 68–69).

## Key takeaways

The default 24-hour sales day runs from 00:00 through 23:59 in the balance account’s local time. The platform can set a later close for businesses operating past midnight. Capture normally follows authorization immediately. Delayed automatic or manual capture can move funds into a later sales day’s batch (lines 34–40).

Pass-through settlement is deprecated and unavailable to new integrations except for Affirm and maestro_USA, which follow payment-method schedules (lines 27–28).

Adyen deducts costs, refunds, chargebacks, reversals and other adjustments as they occur, including adjustments from earlier batches. If Adyen has not received funds within 30 days after capture, it subtracts them from the current batch (lines 52–60, 98).

The contract default varies by region and payment method. Adyen optimizes managed payout delays against the contractual ETA. Platforms using custom payouts can override the delay in business days. Adyen settles available funds on weekdays excluding bank holidays (lines 64–69, 73–92).

> [!info] Documentation changes
> On 2026-09-15, lines 38–40 already assigned funds by capture sales day. On 2026-12-27, lines 38–44 explicitly distinguish default immediate capture after authorization from delayed automatic or manual capture on a later sales day. The later capture determines the batch. December also specifies that funds within each batch settle together. The September wiki summary overstated line 19 by saying Adyen applies a configured split. Both 2026-09-15 line 19 and 2026-12-27 line 19 describe the allocation without specifying how the split is configured. The earlier summary also narrowed deprecation to new integrations. Both captures at lines 27–28 describe pass-through settlement as deprecated and separately restrict new integrations, with Affirm and maestro_USA exceptions. September already carried that warning. Net deductions, payout-dependent delays, holiday examples and the 30-day reversal remain unchanged (2026-09-15 lines 48–56, 60–88, 94 and 2026-12-27 lines 52–60, 64–92, 98).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen for Platforms page describes when processed user transactions become settled balance-account funds. Adyen routes payment proceeds through a merchant account, applies the configured split between user and platform balance accounts, groups captures by sales day, and settles net batches after a settlement delay. Settlement makes funds available on balance accounts for a later managed or custom payout path; it is a different event from initiating a bank transfer or receiving funds at a beneficiary bank.

### Key takeaways · 2026-09-15

- The sales-day model groups funds captured within a 24-hour sales day into related settlement batches and settles them after that day ends. By default, the sales day uses the balance account's local timezone, midnight to the following 23:59; the closing time can be configured later for businesses closing after midnight. Settlement timing is described as independent of when schemes or payment methods transfer funds to Adyen.
- Net settlement deducts transaction costs, refunds, chargebacks, settlement reversals and other adjustments such as balance transfers from user sales. Adjustments are included when they occur, so the current settlement batch can contain an adjustment related to an earlier sales day. Do not treat a settlement batch as gross sales or as a one-to-one payment receipt.
- The default settlement delay is set by contract and varies by region and payment method. Managed payouts optimize that delay against the contract's estimated time of arrival. Custom payouts can override the default with a business-day delay that governs when a batch becomes available for scheduled or on-demand payout requests. Adyen says it settles available funds on working days excluding bank holidays; the dated tables illustrate time, closing-time, and holiday effects, not a guaranteed bank receipt.
- The pass-through settlement model is deprecated for new integrations, with stated exceptions for Affirm and `maestro_USA`; those variants settle on their payment-method schedule rather than the sales-day close. This page does not establish eligibility for those exceptions. If Adyen has not received a captured payment's funds within 30 days, it subtracts them from the current settlement batch as a reversed settlement. This is a consequential reduction of the available batch, distinct from a shopper refund.
- The page does not show transaction-specific settlement webhooks, payout booking, bank transfer status, legal ownership, or beneficiary bank credit. Follow the linked closing-time and custom-delay guides for configuration and the payout/transfer sources for later stages.

### Detail locators · 2026-09-15

- `# Settle funds` and `## Requirements`: merchant-to-balance-account framing and deprecated pass-through exceptions.
- `## Sales day settlement` and `## How fund settlement works`: local sales-day boundary, capture batching, delay, and net settlement.
- `## Settlement calculation`: deductions and cross-sales-day adjustments.
- `## Settlement delay`: contract default, managed ETA versus custom override, business days/holidays and illustrative tables.
- `## Settlement reversal`: 30-day non-receipt subtraction from current batch.

### Related · 2026-09-15

- [[adyen-platforms]] — main Platforms concept and source route.
- [[source-adyen-docs-platforms-custom-payouts]] — later custom bank-transfer request path.
- [[adyen]] — provider profile.

## Raw Sources

- [[raw/adyen/docs/platforms/settle-funds/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/settle-funds/2026-09-15|Adyen settle funds (fetched 2026-09-15)]]

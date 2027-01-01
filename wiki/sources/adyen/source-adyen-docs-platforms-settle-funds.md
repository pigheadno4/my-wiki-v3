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

Adyen sends processed funds to a platform merchant account. Funds are split among users and the platform and settled in their balance accounts. Under sales-day settlement, capture determines batch assignment. Adyen settles each batch together after its sales day closes and the configured delay passes, independently of scheme or payment-method remittance (2026-12-27, lines 19, 38–44).

## Key takeaways

The default sales day runs from 00:00 through 23:59 in the balance account’s local time. Platforms can set a later close for businesses closing after midnight. Capture is immediate after authorization by default. Delayed automatic or manual capture can move funds into a later sales day’s batch (lines 34–40).

Pass-through settlement is deprecated. New integrations cannot use it except for Affirm and maestro_USA, which follow payment-method schedules (lines 27–28).

Adyen nets costs, refunds, chargebacks, reversals and other adjustments as they occur, including adjustments related to earlier batches. Adyen subtracts funds it has not received within 30 days after capture from the current batch (lines 52–60, 98).

The contractual settlement delay varies by region and payment method. For managed payouts, Adyen automatically optimizes that delay for the contractual ETA without manual configuration. For custom payouts, platforms can override it in business days before scheduled or on-demand availability. Adyen settles available funds on weekdays excluding bank holidays (lines 64–69, 73–92).

> [!info] Documentation changes
> The 2026-09-15 guide assigned funds by capture sales day and described related batches settling together after close and the configured delay (lines 38–40). The 2026-12-27 guide specifies that each batch relates to one sales day and its funds settle together. It distinguishes default immediate capture after authorization from delayed automatic or manual capture that can place funds in a later sales day’s batch (lines 38–44). This clarifies batch assignment without establishing a new capture policy or guaranteeing simultaneous settlement across separate batches.
>
> The wiki summary of the 2026-09-15 guide overstated Adyen’s role by saying it applies a configured split. Both guides describe funds being split without specifying the configuration mechanism (2026-09-15, line 19 and 2026-12-27, line 19). The wiki also narrowed deprecation to new integrations. Pass-through settlement was already labeled deprecated on 2026-09-15. Both guides separately restrict new integrations, except for Affirm and maestro_USA, which follow payment-method schedules (2026-09-15, lines 27–28 and 2026-12-27, lines 27–28).
>
> Net deductions, managed and custom settlement-delay rules, working-day and holiday examples, and the 30-day non-receipt reversal remain unchanged (2026-09-15, lines 48–56, 60–88, 94 and 2026-12-27, lines 52–60, 64–92, 98).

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

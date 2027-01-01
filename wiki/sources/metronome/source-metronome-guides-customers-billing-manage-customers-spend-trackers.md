---
title: "Spend trackers"
type: source
date_ingested: 2026-07-31
date_updated: 2026-12-29
canonical_url: "https://docs.metronome.com/guides/customers-billing/manage-customers/spend-trackers"
original_format: webpage
raw_files:
  - "metronome/guides/customers-billing/manage-customers/spend-trackers-2026-12-29.md"
  - "metronome/guides/customers-billing/manage-customers/spend-trackers-2026-08-28.md"
  - "metronome/guides/customers-billing/manage-customers/spend-trackers-2026-07-13.md"
tags: [metronome, spend-trackers, contracts, commits, prepaid-balance-thresholds, discounts, public-beta]
---

## December 29, 2026 · Spend trackers

In the guide’s example, discounted manual and threshold-recharge commit purchases both count toward a billing-period cap. Once qualifying spend reaches the cap, new threshold commits receive no discount until the next billing period.

- The December 29, 2026 guide labels spend trackers Public Beta, warns of possible breaking changes before general availability and directs readers to the Metronome support portal to request access (line 23).
- Configure a tracker during package creation, contract creation or contract editing. It sums eligible commit purchases over the period set by `reset_frequency`. Within `applicable_spend_specifiers`, `sources` selects manual commits, threshold recharges or both. The optional `discounted` filter selects purchases by discount status (lines 29–35).
- For `POST /v1/contracts/create`, the optional `commits[].spend_tracker_attributes` object is immutable after creation. If supplied, it requires the boolean `counts_as_discounted`. Setting it to `true` counts the commit as discounted for trackers using `DISCOUNTED_ONLY` (December 29 Create a contract schema, lines 468–471, 1038–1046 and 2717–2726).
- The optional `prepaid_balance_threshold_configuration.discount_configuration` requires `payment_fraction`. The example’s `0.90` means the customer pays 90% of the original amount, a 10% discount. An optional `cap` requires `spend_tracker_alias` and `amount`. The example uses `promo-cap` and `20000` without specifying the ceiling’s unit or scale (guide lines 48–58, 62–74 and 88, December 29 Create a contract schema, lines 1485–1493, 1520–1524, 3045–3064 and 4524–4535).
- Query the contract for the selected tracker’s current-period `accumulated_spend.amount`, `period_starting_at` and `period_ending_before`. The `v2/contracts/get` example puts a response-shaped `data` object in the curl body. For an internal cap on payment-gated commits, the guide suggests checking that tracker before issuing the commit and enforcing the rule in your application (lines 92–126).

The July 13 and August 28, 2026 guides used `spend_tracker_attributes.count_as_discounted` for manual commits and `prepaid_balance_threshold_configuration.discount_config` for threshold billing. Their `POST /v1/contracts/create` examples nested `fraction` and `cap` under `discount_config` (both captures, lines 27, 32, 54–66 and 80). The December 29, 2026 guide uses `spend_tracker_attributes.counts_as_discounted` and `prepaid_balance_threshold_configuration.discount_configuration`, with `payment_fraction` and `cap` under `discount_configuration` (lines 35, 40, 62–74 and 88). The cap still references a tracker alias and amount, and reaching it still suspends discounts on new threshold commits until the next billing period (July 13 and August 28, lines 62–65 and 80, December 29, lines 70–73 and 88).

The December 29, 2026 `POST /v1/contracts/create` schema confirms the December spellings and resolves the fraction ambiguity for `payment_fraction`. It measures the share of the original amount the customer pays. The cited schema definitions omit the earlier `count_as_discounted`, `discount_config` and `fraction` spellings. Acceptance of those earlier names as aliases remains unverified. The comparison establishes a documentation change only for this operation (Create a contract, lines 78, 468–471, 555–556, 1038–1046, 1485–1493, 1520–1524, 2717–2726 and 3045–3064).

For beta access, the July 13, 2026 guide directed readers to a Metronome representative (line 14). The August 28, 2026 guide pointed to `https://support.metronome.com/` (line 14). The December 29, 2026 guide points to `https://app.metronome.com/support` (line 23).

Evidence — [[raw/metronome/guides/customers-billing/manage-customers/spend-trackers-2026-12-29|Spend trackers, December 29]] · December 29, 2026 guide, lines 19–23 for beta access, `Create a spend tracker` lines 29–35 and 48–88 for eligibility and the discount cap, `Get spend tracker total` lines 92–126 for retrieval and application enforcement

Schema comparison — [[raw/metronome/api-reference/contracts/create-a-contract-2026-12-29|Create a contract, December 29]] · `CommitInput`, `SpendTrackerAttributesInput`, `PrepaidBalanceThresholdConfiguration` and `DiscountConfiguration`.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

Metronome spend trackers accumulate selected contract spend over a reset period so another contract configuration or a merchant application can make a spend-based decision. In the documented public-beta scope, the only eligible spend type is commit purchases; the tracker can distinguish manual from threshold-recharge commits and optionally select purchases marked as discounted.

## Key takeaways

- Spend trackers are in Public Beta, can change before general availability, and require access through a Metronome representative.
- A tracker can be configured during package creation, contract creation, or contract edit, and returns the sum of matching charges for its reset period.
- `applicable_spend_specifiers` currently support only `COMMIT_PURCHASE`, with source selection for manual and/or threshold-recharge commits and an optional discounted-status filter.
- A prepaid-balance threshold discount can reference a tracker alias and cap. After qualifying spend reaches the cap, new threshold commits receive no discount until the next billing period.
- The contract query returns `accumulated_spend` with an amount and current-period boundaries. For pricing rules that are not wired to a contract configuration, the merchant must query the tracker and enforce the rule itself.

## Public-beta scope

The guide labels spend trackers Public Beta, warns that breaking changes can occur before general availability, and directs customers to a Metronome representative for access. The create-contract API's broader feature-gating caution remains relevant: the presence of spend-tracker fields in documentation does not establish availability for every account.

## Tracker definition and eligible spend

A contract tracker has an alias, credit type, reset frequency, and one or more applicable-spend specifiers. The guide says it can be set during package creation, contract creation, or contract edit. It does not define the corresponding package or edit API requests, mutation semantics, or the complete set of reset-frequency values.

The documented specifier fields are:

- `spend_type`: only commit purchases are currently eligible.
- `sources`: select manual commits, threshold-billing commits, or both.
- `discounted`: optionally select whether purchases marked discounted count. Manual commits use `spend_tracker_attributes.count_as_discounted`; threshold-billing commits use `discount_config`.

This scope is purchase spend, not customer usage-event volume, rated usage, invoice totals, balance consumption, or a general ledger. The page does not define when a commit purchase begins counting or how pending, payment-gated, failed, voided, canceled, refunded, or reversed purchases affect the total.

## Threshold-discount cap

The example creates a `promo-cap` tracker that resets each billing period and includes discounted manual and threshold-recharge commit purchases. A prepaid-balance threshold's `discount_config.cap` points to that tracker alias with an amount. When the cap is reached, subsequent threshold commits are not discounted until the next billing period.

The guide does not define the cap amount's unit or scaling, equality versus crossing behavior, concurrency handling around the cap, or whether previously discounted purchases can later be removed from accumulated spend. Its example uses `fraction: 0.90`; the related threshold guide already records that the documentation does not explicitly resolve whether this is a retained-price fraction or a discount fraction.

## Retrieval and merchant-owned enforcement

The guide says querying the contract returns current-period `accumulated_spend`, including `amount`, `period_starting_at`, and `period_ending_before`, alongside the tracker definition. It does not state calculation freshness, consistency, pagination, historical-period retrieval, or a standalone tracker endpoint. The shown `v2/contracts/get` curl body contains a response-shaped `data` object, so it should not be treated as an authoritative request schema without the dedicated API reference.

A tracker can directly drive a configuration that supports it, such as the threshold-billing discount cap. For a separate internal pricing rule, the guide makes enforcement merchant-owned: its payment-gated-commit example tells the user to check the tracker before issuing the commit. The page does not document a spend-tracker alert, webhook, customer-facing display component, automatic denial of manual commits, or product-access action.

## Documentation boundaries

Spend trackers aggregate selected commit-purchase spend for a defined reset period. This source does not establish a general customer-usage metric, an alert state machine, invoice or payment state, balance availability, revenue recognition, or payment success. It also leaves alias uniqueness, edit and backfill behavior, period reset timing, time zones, late-arriving or backdated purchases, multi-currency conversion, credit-type compatibility, threshold-cap atomicity, and error behavior unspecified.

## Related

- Company: [[metronome]]
- Concepts: [[metronome-spend-trackers]], [[metronome-credits-and-commits]], [[metronome-customers-and-contracts]], [[metronome-alerts-and-notifications]]
- Related sources: [[source-metronome-guides-customers-billing-optimize-customer-experience-prepaid-balance-thresholds]], [[source-metronome-api-reference-contracts-create-a-contract]], [[source-metronome-guides-pricing-packaging-apply-credits-and-commits-manual-payment-gated-commits]]

## Raw Sources

- [[raw/metronome/guides/customers-billing/manage-customers/spend-trackers-2026-12-29|December 29, 2026 · Spend trackers]]

- [[raw/metronome/guides/customers-billing/manage-customers/spend-trackers-2026-08-28|Previous capture for comparison]]

- [[raw/metronome/guides/customers-billing/manage-customers/spend-trackers-2026-07-13|2026-07-13 snapshot — spend-tracker scope, threshold-discount cap, retrieval, and enforcement boundary]]

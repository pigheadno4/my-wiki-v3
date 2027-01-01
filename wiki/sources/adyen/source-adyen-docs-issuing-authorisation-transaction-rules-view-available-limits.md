---
title: "Adyen Issuing: View available card limits"
type: source
date_ingested: 2026-10-19
original_format: webpage
canonical_url: "https://docs.adyen.com/issuing/authorisation/transaction-rules/view-available-limits"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/issuing/authorisation/transaction-rules/view-available-limits/2026-12-27.md"
  - "adyen/docs/issuing/authorisation/transaction-rules/view-available-limits/2026-09-15.md"
tags: [adyen, issuing, transaction-rules, limits, cards]
---

## Overview

The 2026-12-27 Adyen Issuing guide describes checking a user's card limits during their active interval. Transaction rules govern amounts and counts. Capability levels can limit ATM withdrawals, spending or withdrawals in restricted countries, and spending in restricted industries (lines 21–40).

## Key takeaways

The integration needs Configuration API access with the Bank Manage TransactionRules role. The setup specifies a rule using totalAmount or matchingTransactions. Only payment-instrument-level limits qualify. The calculation excludes matchingValues combined with matchingTransactions. The blockList rule type has no limits (lines 50–59).

Adyen counts authorized amounts and transactions throughout the interval, including activity before rule creation, regardless of capture. Expiry or full cancellation restores both amount and count. Partial cancellation or refund restores only the canceled or refunded amount. The transaction still counts (lines 61–68).

GET /paymentinstruments/{id}/limits requires the card ID. Without the optional transactionRuleId, Adyen uses the rule hierarchy. The response reports calculation time and may include amount and count limits with usage, remainder, source and interval (lines 74–110).

Rolling and sliding durations have a 90-day maximum or equivalent. The table lists timezone with a UTC default and fixed resets in CET. Both sample intervals use timeZone with CST and show timeOfDay for weeks despite the table specifying hours (lines 116–133, 163–171, 185–193).

> [!info] Documentation changes
> The 2026-09-15 guide counted authorizations regardless of capture and described expiry or cancellation as releasing the amount or count without distinguishing partial cancellation or refunds (lines 59–66). The 2026-12-27 guide explicitly includes transactions earlier in the same interval than rule creation. It specifies that expiry or full cancellation restores both counters, while partial cancellation and refunds restore only the affected amount and leave the transaction counted (lines 61–68). The access requirements, supported restrictions, aggregation exclusions and hierarchy fallback remain unchanged (2026-09-15 lines 48–57, 72–77 and 2026-12-27 lines 50–59, 74–79). Neither capture establishes when the calculation behavior took effect.

## Related

- [[adyen]] · [[adyen-issuing]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Issuing guide (last modified 2025-01-07; captured 2026-09-15) describes viewing available limits on an Adyen-issued card's payment instrument. It distinguishes transaction-rule amount/count limits from capability-level ATM, restricted-country and restricted-industry limits. The GET `/paymentinstruments/{id}/limits` lookup reports the limit, used and remaining amounts or counts, source and active interval at calculation time. It is a read of configured and authorized activity, not proof of card activation, a future authorization decision, capture or settlement. [[adyen]] [[adyen-issuing]]

### Key takeaways · 2026-09-15

- **Scope and access:** The requirements name an Adyen Issuing integration, Configuration API access and the **Bank Manage TransactionRules role**. The guide says to have created a rule with `totalAmount` or `matchingTransactions` restrictions for the transaction-rule path. The broader opening also discusses limits from capability levels; do not assume every capability limit is covered by the rule setup step. See raw lines 19-30 and 48-57.
- **Return limits are narrower than all configured rules:** the feature supports `totalAmount` and `matchingTransactions` restrictions only, excludes `matchingValues` combined with `matchingTransactions`, returns only limits aggregated at the **payment instrument** level rather than higher levels, and excludes `blockList` because it has no limits. A missing result therefore does not prove there is no higher-level or otherwise unsupported restriction. See raw lines 54-56.
- **Authorization-based counters:** amount uses total authorized card amount and count uses number of authorized card transactions. All authorizations reduce available limit whether captured or not; an expired or canceled authorization releases its amount/count back. Do not equate `spent` or `remaining` with captured or settled funds. See raw lines 59-66.
- **Lookup and hierarchy:** GET `/paymentinstruments/{id}/limits` requires the issued-card/payment-instrument ID. `transactionRuleId` is optional; when omitted, the page says the response returns the limit applying to that card according to transaction-rule hierarchy. The response has `calculatedAt`, optional `amountLimits`/`countLimits` arrays, and entries with `limit`, `spent`, `remaining`, `source` and `interval`. `calculatedAt` marks the snapshot time, not a promise that the remaining value will persist. See raw lines 68-108.
- **Interval/schema caution:** The interval table lists per-transaction, daily, weekly, monthly, lifetime, rolling and sliding types, with duration/start fields conditional on type or unit (raw lines 110-131). It names the field `timezone` and default `UTC`, while the JSON example uses `timeZone` with `CST` (raw lines 131, 168, 190). Treat the sample as illustrative and verify the applicable schema and actual response before parsing field casing or applying a timezone assumption.

### Detail locators · 2026-09-15

- **Opening and benefits**, raw lines 15-46: rule versus capability sources, amount/count and ATM/geography/industry examples, warning/budget use cases.
- **Requirements**, raw lines 48-57: integration, role, supported restrictions, aggregation level, `blockList` exclusion and transaction-rule setup.
- **Calculating limits**, raw lines 59-66: authorized amount/count, uncaptured deductions and expiry/cancellation release.
- **View available limits**, raw lines 68-108: path and optional query ID, hierarchy fallback, `calculatedAt` and amount/count result fields.
- **Interval fields and illustrative response**, raw lines 110-196: interval types and conditional duration/start fields, sample amount/count limit and `timezone`/`timeZone` discrepancy.

### Related · 2026-09-15

- [[adyen-issuing]] — Issuing concept and evidence boundary.
- [[source-adyen-docs-issuing-authorisation-transaction-rules]] — rule scope and hierarchy context.
- [[source-adyen-docs-issuing-authorisation-transaction-rules-create-and-manage]] — rule creation and lifecycle context.

## Raw Sources

- [[raw/adyen/docs/issuing/authorisation/transaction-rules/view-available-limits/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/issuing/authorisation/transaction-rules/view-available-limits/2026-09-15|Adyen Issuing available-limits guide, captured 2026-09-15]]

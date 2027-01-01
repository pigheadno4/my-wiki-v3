---
title: "Stripe — Reporting categories and types"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/reports/reporting-categories"
raw_files:
  - "stripe-reports-reporting-categories-2026-12-29.md"
  - "stripe-reports-reporting-categories-2026-11-07.md"
tags: [stripe, financial-reporting]
---

## December 29, 2026 · Reporting categories and types

Use `BalanceTransaction.reporting_category` to group Stripe balance transactions for financial reporting. The API version determines whether a partial capture produces a separate reversal to reconcile.

- When authorization and capture are separate and you capture less than authorized, API versions before `2025-03-31.basil` produce a full authorization entry and a reversal for the uncaptured amount. Their sum equals the captured amount. The reversal shares `type=refund` with a later refund but has `reporting_category=partial_capture_reversal` (L19–23).
- With `2025-03-31.basil` or later, reconcile the single entry for the captured amount. There is no partial-capture reversal (L21).
- The grouping table includes `transfer_refund` under `transfer_reversal`. The capture ends before the promised category groups appear, so it provides no complete reference (L37, L51–53).

> [!warning] Contradiction
> The prose groups Connect platform fee refunds under `fee` (L17), while the table maps `application_fee_refund` to `platform_earning_refund` (L46). The guide does not explain when each treatment applies.

November 7, 2026 described two balance transactions for partial capture without an API version qualification and omitted `transfer_refund` from the `transfer_reversal` row (L21–23, L37). December 29, 2026 limits that two-entry description to versions before `2025-03-31.basil`, documents one entry with no reversal from that version onward and adds `transfer_refund` to the row (L21–23, L37). Both captures distinguish the reversal from a later refund using `partial_capture_reversal` (L23).

Evidence — [[raw/stripe-reports-reporting-categories-2026-12-29|Reporting categories and types, December 29]] · December 29, 2026, L15–23 for adjustments and partial captures, L25–49 for grouping and naming tables, L51–53 for the incomplete reference.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide explained how `BalanceTransaction.reporting_category` grouped balance transactions for financial reporting and distinguished transactions that shared the same `type`, including partial-capture reversals and later refunds.

## Key takeaways and detail locators

- The guide split `type=adjustment` into categories including disputes, dispute reversals and failed refunds. It also described several fees and Connect platform fee refunds as `reporting_category=fee` (L15–17).
- When authorization and capture were separate and the captured amount was less than the authorization, the guide described one transaction for the full authorization and another reversing the uncaptured amount. Their sum equaled the captured amount. The reversal shared `type=refund` with a later refund but had the distinct category `partial_capture_reversal`, allowing it to be counted against the original sale (L19–23).
- The grouping table combined `charge` and `payment` under `charge`, and `refund` and `payment_refund` under `refund`. It also grouped payout cancellations and failures under `payout_reversal` and listed transfer and transfer reversal mappings (L25–37).
- The naming table mapped `application_fee` to `platform_earning`, `application_fee_refund` to `platform_earning_refund` and `stripe_fee` to `fee`. It distinguished `reserve_transaction` as `connect_reserved_funds` from `reserved_funds` as `risk_reserved_funds` (L39–49).
- The capture ended before the promised reporting category groups appeared. The tables therefore provide examples only, with no complete classification in this capture (L51–53).

> [!warning] Contradiction
> The prose grouped Connect platform fee refunds under `fee` (L17), while the table mapped `application_fee_refund` to `platform_earning_refund` (L46). The guide did not explain when each treatment applied.

## Related

- [[stripe]]
- [[stripe-financial-reporting]]

## Raw Sources

- [[raw/stripe-reports-reporting-categories-2026-12-29|December 29, 2026 · Reporting categories and types]]

- [[raw/stripe-reports-reporting-categories-2026-11-07|reports/reporting-categories · 2026-11-07]]

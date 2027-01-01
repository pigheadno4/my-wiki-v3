---
title: "Upgrade to Sales day payout | Adyen Docs"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/account/sales-day-payout/upgrade-to-sdp"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/account/sales-day-payout/upgrade-to-sdp/2026-12-27.md"
  - "adyen/docs/account/sales-day-payout/upgrade-to-sdp/2026-09-15.md"
tags: [adyen, sales-day-payout, merchant-settlement, reconciliation, payable-batch]
---

## Overview

The 2026-12-27 Adyen guide explains merchant reconciliation when moving from Pass-through payout to Sales day payout. Pass-through books funds on scheme or payment method settlement. Sales day payout groups one sales day into one payable batch and pays it after a fixed, unspecified delay. Adyen can advance funds pending settlement (lines 19–25).

## Key takeaways

Adyen books advances when the merchant initiates capture or refund. Pass-through failures never appear in the Settlement Details Report (SDR). Under Sales day payout, reversals before the value date leave no SDR entry. After that date, the SDR shows a CaptureFailed debit or, for a previously debited refund, a RefundFailed credit (lines 35–39, 47–48, 71–75, 93–97).

Adyen automatically debits SettledReversed for funds missing 30 days after capture or credits RefundNotCleared for a refund the acquirer has not processed 30 days after initiation. The guide says the shopper has received the funds in the latter case. Late clearing restores the original booking. Definitive failure after reversal adds no SDR entry (lines 41, 49–50, 77–83, 99–105).

Enable SETTLED_REVERSED and REFUND_NOT_CLEARED on the Standard webhook page to receive these events. Both are disabled by default. Neither CAPTURE nor REFUND confirms settlement (lines 63, 85, 108).

> [!warning] Contradiction
> Conflict. The 2026-09-15 tables showed no webhook for either 30-day reversal (lines 64, 68, 86, 90). The 2026-12-27 tables identify SETTLED_REVERSED and REFUND_NOT_CLEARED, both disabled by default and enabled on the Standard webhook page (lines 63, 78, 82, 100, 104). The September capture note named the acquirer as the CAPTURE recipient (line 71). December names the merchant endpoint, excludes automatic captures and instructs merchants using delayed automatic capture to enable CAPTURE on the Standard webhook page (line 85).
> 
> September described adjustment bookings against the next payout (lines 35–36). December specifies the current payable batch and says a capture failure reduces the next payout (lines 47–48). December also makes the prefinancing cap and Pass-through failure exclusion explicit (lines 35–41). The payout models, four adjustments, value-date distinction and late-clearing outcomes remain consistent (2026-09-15 lines 21–38, 57–69, 79–91 and 2026-12-27 lines 21–50, 71–83, 93–105).
> 
> The pre-value-date refund failure record in the Payment Accounting Report changed from CaptureFailed (2026-09-15 line 80) to RefundFailed (2026-12-27 line 94). Both versions still describe refund reversals as debits despite the after-date SDR credit and refer to funds already debited after a 30-day credit (2026-09-15 lines 79–83, 90–91 and 2026-12-27 lines 93–97, 104–105). The REFUND message still establishes request processing only (2026-09-15 line 94 and 2026-12-27 line 108).

## Related

- [[adyen]] · [[adyen-sales-day-payout]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 [[adyen]] Docs snapshot explains how moving a merchant from Pass-through payout to Sales day payout changes **merchant payable-batch booking** and the Settlement Details Report, Payment Accounting Report, Customer Area status and webhook picture. It concerns Adyen's ordinary payout of merchant sales funds, not the legacy Payout API for sending money to another recipient. [[adyen-sales-day-payout]] [[adyen-reporting]]

### Key takeaways · 2026-09-15

- Under Pass-through payout, funds enter a payable batch when the card scheme or payment method settles, so one sales day's transactions can span batches. Under Sales day payout, Adyen groups a sales day's transactions in one payable batch and pays it after a **fixed payout delay**, potentially booking funds to the merchant batch before Adyen receives them from the scheme or method. This guide does not give the delay length, cutoff, time zone, region, fees or eligibility rules. See raw lines 15–23.
- The Sales day payout Settlement Details Report adds `CaptureFailed` (debit), `RefundFailed` (credit), `SettledReversed` (debit after 30 days without funds), and `RefundNotCleared` (credit after 30 days without refund clearing). They adjust earlier `Settled` or `Refunded` entries, rather than representing new payments or refunds. A late clearing can produce a subsequent `Settled` or `Refunded` booking. See raw lines 25–40.
- The capture and refund flow tables map each scenario separately across SDR entry, PAR record type, Customer Area status and webhook. A reversal before the **value date** may appear in PAR/status but leave no SDR entry; after the value date, the SDR records an adjustment. A 30-day reversal is shown without its own webhook, while a later settlement or definitive failure has its own mapped route. Do not equate a PAR record, Customer Area status or webhook with bank payout arrival. See raw lines 42–94.
- The raw refund table contains internal inconsistencies: the failure-before/after-value-date prose calls the reversal a debit while the after-date SDR cell says `RefundFailed` credit; the before-date PAR cell says `CaptureFailed` under a refund scenario; the definitive-failure row says funds were already debited after showing a credit reversal. Use the exact scenario rows rather than silently resolving those conflicts. See raw lines 79–91.
- The refund footnote says a `REFUND` webhook reflects processing of the request for a captured payment and gives no insight into successful acceptance by the external payment method. See raw line 94.

### Detail locators · 2026-09-15

- **Payout-model comparison:** raw lines 15–23.
- **Four additional journal types and 30-day adjustments:** raw lines 25–40.
- **Capture mapping by value date and 30-day outcome:** raw lines 42–71.
- **Refund mapping, conflicting wording and webhook qualification:** raw lines 73–94.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-sales-day-payout]]
- [[adyen-reporting]]
- [[source-adyen-docs-reporting-settlement-reconciliation-transaction-level-settlement-details-report]] — SDR field and journal reference
- [[source-adyen-docs-reporting-invoice-reconciliation-payment-accounting-report]] — PAR reference

## Raw Sources

- [[raw/adyen/docs/account/sales-day-payout/upgrade-to-sdp/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/account/sales-day-payout/upgrade-to-sdp/2026-09-15|Upgrade to Sales day payout — collected 2026-09-15]]

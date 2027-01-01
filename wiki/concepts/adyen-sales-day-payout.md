---
title: "Adyen Sales Day Payout"
type: concept
category: technology
tags: [adyen, sales-day-payout, merchant-settlement, payable-batch, reconciliation]
---

## Definition

Sales day payout groups the transactions from one sales day into a payable batch, including when the scheme or payment method has yet to transfer funds to Adyen. The payout delay measures time from sale to batch assignment. Payout frequency governs batch closure, so a batch can include several sales days. At close, a positive payable balance triggers the payout instruction. Bank posting is a later step. [[source-adyen-docs-account-sales-day-payout]] · [[source-adyen-docs-account-getting-paid]] · [[source-adyen-docs-account-sales-day-payout-upgrade-to-sdp]]

Pass-through payout instead books funds when the scheme or payment method settles. That can spread one sales day across several payable batches. Both are merchant settlement models. The legacy Payout API addresses payments to another recipient. [[source-adyen-docs-account-sales-day-payout-upgrade-to-sdp]]

## Reconciliation boundary

The four Settlement Details Report adjustments cover failed capture, failed refund, delayed settlement and uncleared refund. The entries adjust earlier `Settled` or `Refunded` bookings. Use the report and Customer Area statuses in their respective contexts. Neither establishes posting to the merchant’s bank. [[source-adyen-docs-account-sales-day-payout-upgrade-to-sdp]]

> [!warning] Contradiction
> For a refund failure before the value date, the September 15 Payment Accounting Report example showed `CaptureFailed`. The December 27 example corrects this to `RefundFailed`. A separate inconsistency remains. The refund reversal prose describes a debit while the Settlement Details Report shows a credit for an after-date failure of a previously debited refund. Check the specific row before reconciling. [[source-adyen-docs-account-sales-day-payout-upgrade-to-sdp]]

## December 27, 2026 guide revisions

> [!warning] Contradiction
> September 15 listed no webhook for either 30-day reversal. The December 27 upgrade guide identifies `SETTLED_REVERSED` and `REFUND_NOT_CLEARED`. Both are disabled by default and can be enabled on the Standard webhook page. Keep these adjustments separate from successful settlement. [[source-adyen-docs-account-sales-day-payout-upgrade-to-sdp]]
>
> The September 15 Sales day payout guide listed Africa, Brazil and Turkey as Pass-through-only markets. The December 27 list names Africa, Brazil and India. Removing Turkey from this list does not establish eligibility there. [[source-adyen-docs-account-sales-day-payout]]
>
> September estimated up to two days for bank arrival. December separates one to two business days from batch close to payout initiation and up to three additional business days for posting, depending on currencies and banks. [[source-adyen-docs-account-getting-paid]]

## Sources

- [[source-adyen-api-explorer-webhooks-latest-post-settled-reversed]] — 2026-09-15-captured SETTLED_REVERSED webhook reference for debit reversal of settled capture after 30-day scheme/method nonreceipt, scoped to enabled Sales Day Payout merchants.


- [[source-adyen-docs-account-pass-through-payout]] — 2020-modified, 2026-09-15-captured Adyen guide to pass-through merchant settlement: scheme/method receipt assigns sales to payable batches, one sales day can span batches, adjustments join as they occur and currency-specific bank holidays delay timing; batch assignment is not bank receipt.


- [[source-adyen-docs-account-getting-paid]] — 2026-12-27 · Adyen’s Getting paid guide covers sales day and pass-through settlement for live merchant accounts and how to investigate a missing payout.


- [[source-adyen-docs-account-sales-day-payout]] — 2026-12-27 · Adyen’s Sales day payout guide covers merchant settlement timing, payable batch adjustments and payout troubleshooting.


- [[source-adyen-docs-account-sales-day-payout-upgrade-to-sdp]] — 2026-12-27 · Adyen’s 2026-12-27 guide explains how upgrading from Pass-through payout to Sales day payout changes merchant payable-batch reconciliation.

## Related

- [[adyen]]
- [[adyen-reporting]]

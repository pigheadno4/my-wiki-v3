---
title: "Refund third-party multi pay-in payments in Adyen Marketplaces"
type: source
date_ingested: 2026-10-21
original_format: webpage
canonical_url: "https://docs.adyen.com/marketplaces/multi-pay-in/refunds"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/marketplaces/multi-pay-in/refunds/2026-12-27.md"
  - "adyen/docs/marketplaces/multi-pay-in/refunds/2026-09-15.md"
tags: [adyen, marketplaces, platforms, multi-pay-in, refunds, split-payments]
---

## Overview

The December 27 Adyen Marketplaces guide covers third-party payments settled into users' balance accounts. The marketplace requests a Checkout API refund to return funds to its multi pay-in account. Establish a repayment process with the pay-in partner first. The partner is responsible for paying the customer (lines 19–25).

## Key takeaways

When the customer requests a refund, POST /payments/{paymentPspReference}/refunds with the original payment PSP reference, merchantAccount and amount. Match the authorization currency and refund the captured amount or less for a partial refund (lines 25–41).

Adyen strongly recommends explicit splits for partial refunds. The table requires splits[].account per item, but the TEST v72 Commission example omits it. Runtime acceptance remains unresolved (lines 41, 47–60, 69–98).

Without splits, the limited pilot applies configured refund defaults first. If none applies, only refunding one full capture in full, including an overcapture, uses the capture ratio. The liable account bears all other refunds in full, including refunds of partial captures. Outside the pilot, original-payment-amount refunds may still follow authorization splits or debit the liable account in full if authorization lacked splits (lines 540–548).

The API checks split format only. A specified nonexistent account or one linked to a closed account holder shifts the entire transaction and fees to the liable account. An internal transfer can correct balances (lines 846–850).

REFUND reports the asynchronous request outcome. Transfer and transaction webhooks track balance movements without establishing customer repayment (lines 844–865, 1731–1765).

> [!warning] Contradiction
> Conflict arises for marketplaces in the pilot when refund requests omit splits. On 2026-09-15, lines 39 and 501–511 specified the authorization split ratio for refunds equal to the original payment amount and explicitly excluded capture instructions. If authorization lacked splits, the marketplace's liable balance account bore the entire refund. On 2026-12-27, lines 41 and 540–548 describe a limited pilot that first applies any applicable default refund logic configured for the balance platform. If none applies, Adyen uses the capture ratio only when refunding the full amount of one full capture, including an overcapture. The marketplace's liable balance account bears the entire refund in all other cases, including refunds of partial captures. The previous authorization rule can still apply outside the pilot. Neither capture establishes a particular marketplace's enrollment or the effective date of the change.
>
> Both guides strongly recommend explicit partial-refund splits and assign customer repayment to the pay-in partner. Both mark account required per split item while omitting it from the Commission example, leaving runtime acceptance unresolved (2026-09-15 lines 19–39, 45–58, 67–96 and 2026-12-27 lines 21–41, 47–60, 69–98).
>
> Both guides warn that a specified nonexistent balance account or one linked to a closed account holder can cause the entire transaction and fees to be booked to the liable account despite apparent success. The earlier summary overstated the remedy. Both captures describe an internal transfer as an available correction without establishing it as the only remedy (2026-09-15 lines 783–785 and 2026-12-27 lines 848–850).
>
> Both curl variants retain Checkout TEST v72. The SDK examples change from individual version labels to ranges and revise client setup and calls. The .NET examples move from v32.2.1 synchronous calls to asynchronous calls labeled v34.0.0 to latest (2026-09-15 lines 67, 206–267, 518, 598–633 and 2026-12-27 lines 69, 215–296, 555, 642–696). These examples establish no production upgrade requirement.

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Marketplace-path guide covers refunds of payments processed by a third-party pay-in provider but settled into a marketplace user's Adyen balance account. The marketplace initiates a Checkout API refund that deducts funds from user and/or platform balance accounts and returns funds to the multi pay-in account. The pay-in partner is separately responsible for sending the money to the user's customer; the page says to establish that partner-side process before initiating at Adyen. An Adyen refund request or booked balance movement does not prove the customer received the refund. [[adyen]] [[adyen-platforms]]

### Key takeaways · 2026-09-15

- Use the original payment PSP reference from the API response or authorization/transfer webhooks in POST `/payments/{paymentPspReference}/refunds`. The request specifies `amount` and `merchantAccount`; `amount.value` equals the captured amount for a full refund or is less for a partial one, while `amount.currency` matches the authorization currency. The outcome arrives asynchronously through a `REFUND` webhook. See raw lines 23-39 and 779.
- Refund `splits` can specify deductions from user or platform balance accounts. The field table marks `account`, `amount.value` and `type` Required for each split item, with `reference` required for `BalanceAccount`; it also covers commission, Adyen-fee and remainder types and conditional split `amount.currency` for a different deduction currency. However, the TEST curl example's `Commission` split omits `account`, while its `BalanceAccount` split includes `account` and `reference`. The table/example conflict is unresolved; do not treat the example as proof of the table's per-item requiredness or as a validated request. The guide strongly recommends explicit splits for partial refunds. See raw lines 39, 43-60 and 67-96.
- The no-`splits` example is framed for a **full** refund equal to the original payment amount when the authorization included split instructions: it reuses the authorization ratio, **not** capture instructions. If authorization had no splits, the full amount is debited from the marketplace's liable balance account. Do not generalize that example to partial refunds. See raw lines 501-511.
- The API validates split format but **not** the named balance accounts. A nonexistent balance account or one whose account holder is closed causes the full transaction and fees to book to the marketplace's liable balance account, even when the transaction appears successful. Correcting balances requires a separate internal transfer. See raw lines 781-785.
- Track the `REFUND` request outcome separately from transfer and transaction webhooks. The examples depict outgoing refund deductions from the user's account and the platform's liable commission account, followed by an incoming `internalTransfer` credit to the multi pay-in account; `received` and `authorised` are intermediate statuses, while `refunded`/`booked` and transaction-created events document the respective balance postings. No such leg proves the pay-in partner refunded the customer. See raw lines 787-813, 969-971, 1100-1118, 1412-1424 and 1666-1702.
- API v72 and library snippets use TEST examples. Their amounts and identities are illustrative and inconsistent across sections: the request example refunds USD 8,000 minor units (raw lines 67-96), while the later user-deduction and multi pay-in webhook examples show USD 39,600 and 40,000 (raw lines 833-835 and 1444-1446); the booked incoming-transfer section repeats a `received` description (raw lines 1569-1572). Do not join those samples as one reconciled ledger or infer a live outcome.

### Detail locators · 2026-09-15

- Opening and `## Refund a payment`, raw lines 15-41: third-party versus Adyen/partner roles, original PSP reference, required request fields, captured-amount and authorization-currency constraints.
- `### Tab: Refund with split instructions (recommended)`, raw lines 43-499: split field matrix, fee/commission types and TEST API v72/library examples.
- `### Tab: Use split instructions from payment authorization`, raw lines 501-778: full-refund conditions, authorization-versus-capture ratio and liable-account fallback.
- `### Troubleshooting`, raw lines 781-785: format-only validation, invalid destination fallback and separate internal correction.
- `## Track fund movements`, raw lines 787-1702: three example legs, transfer and transaction webhook statuses, and differing example values/identities.

### Related · 2026-09-15

- [[adyen-platforms]] — Marketplace route within the current Adyen for Platforms model.
- [[source-adyen-docs-platforms-multi-pay-in-refunds]] — separately pinned Platforms-path refund guide; its own raw controls its claims and locators.
- [[adyen-platform-internal-transfers]] — separate balance-account correction path, not automatic refund completion.

## Raw Sources

- [[raw/adyen/docs/marketplaces/multi-pay-in/refunds/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/marketplaces/multi-pay-in/refunds/2026-09-15|Adyen Marketplace multi pay-in refunds guide, captured 2026-09-15]]

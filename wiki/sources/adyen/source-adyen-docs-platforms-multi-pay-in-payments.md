---
title: "Adyen Platforms multi pay-in allocation of third-party payments"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/multi-pay-in/payments"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/platforms/multi-pay-in/payments/2026-12-27.md"
  - "adyen/docs/platforms/multi-pay-in/payments/2026-09-15.md"
tags: [adyen, platforms, multi-pay-in, payments, split-payments, reconciliation]
---

## Overview

Adyen’s 2026-12-27 multi pay-in guide explains how platforms allocate third-party payments to balance accounts. The platform needs Checkout API credentials and a subscription to Transfer or Transaction webhooks, or both. It must allocate each payment within 24 hours of settlement in the multi pay-in account, using a separate POST /payments for each payment (lines 17–42).

## Key takeaways

Include amount, merchantAccount, reference and splits. Set paymentMethod.type to multi_payin and additionalData.tokenDataType to MultiPayIn. The literal key BalancePlatform.balanceAccount inside additionalData identifies the source account. The response returns reference as merchantReference (lines 44–54, 89–103, 719–737).

BalanceAccount requires a destination account and a unique split reference for refunds and reconciliation. Commission credits the platform’s liable account without requiring an account field. Adyen recommends explicit fee splits. Without fee instructions, all transaction fees go to the liable account. The table marks amount.value required, although the AdyenFees example omits it (lines 56–71, 103–126).

Reconcile each movement separately. The source debit reaches booked, while user and commission credits and the illustrated fee debit reach captured. Corresponding transactions show booked. An Authorised response alone cannot confirm allocation (lines 726–748, 911–1019, 1213–1325, 1527–1646, 1843–1955). The Balance Platform Accounting Report covers all affected accounts. Scheduled or on-demand payout follows settlement in the user’s account (lines 1980–2003).

> [!warning] Contradiction
> Conflict within both captures concerns the examples. The split table marks amount.value required, but the AdyenFees split omits it (2026-09-15 lines 60, 120–125 and 2026-12-27 lines 62, 121–126). The 2026-10-16 summary overstated the evidence by saying each split specifies an amount. Neither capture resolves fee-split validation. Both show a captured user account ending in 00002 despite the requested and booked account ending in 00001, a booked commission of -400 despite a positive credit, and different fee transaction IDs across the transfer, transaction and report (2026-09-15 lines 108, 919, 1027, 1290, 1322–1334, 1619, 1638, 1683 and 2026-12-27 lines 109, 1231, 1339, 1602, 1634–1646, 1931, 1950, 1995). These samples cannot establish actual bookings.
>
> The 2026-10-16 summary incorrectly described nested request fields as top-level fields. Both request bodies put type inside paymentMethod and put tokenDataType and the literal key BalancePlatform.balanceAccount inside additionalData (2026-09-15 lines 46–52, 86–102 and 2026-12-27 lines 48–54, 88–103).
>
> The 2026-10-16 summary also referred to live SDK examples. Every SDK snippet in both captures selects test. The guidance about liveEndpointUrlPrefix appears in comments (2026-09-15 lines 142–143, 162–163, 184–189, 204–208, 266–270, 287–288, 341–342, 393–397 and 2026-12-27 lines 147–151, 219–220, 306–310, 396–400, 472–476, 547–548, 601–602, 653–657).
>
> The 2026-10-16 summary’s description of a later Transaction webhook reflects the illustrated sequence only. Both guides associate the final transfer update and transaction notification with the same debit or credit. Neither establishes that the transaction notification arrives last (2026-09-15 lines 599, 695, 901, 1001, 1215, 1322, 1531, 1631 and 2026-12-27 lines 911, 1007, 1213, 1313, 1527, 1634, 1843, 1943).
>
> The test curl example changed from Checkout v71 with returnUrl on 2026-09-15 (lines 82–102) to v72 without returnUrl on 2026-12-27 (lines 84–103). Neither required-field table lists returnUrl (2026-09-15 lines 42–52 and 2026-12-27 lines 44–54). September’s JavaScript request already omitted it (2026-09-15 lines 213–249). December expands SDK request construction and replaces single-version comments with ranges ending in “to latest” (2026-09-15 lines 130–405 and 2026-12-27 lines 131–717). These edits establish no mandatory upgrade, change in returnUrl validation or verified SDK compatibility.
>
> The allocation deadline, per-payment request, fee default, webhook stages, reporting and payout guidance remain unchanged (2026-09-15 lines 33–69, 427–450, 597–695, 899–1001, 1213–1322, 1529–1631, 1668–1691 and 2026-12-27 lines 35–71, 739–762, 909–1007, 1211–1313, 1525–1634, 1841–1943, 1980–2003).

## Related

- [[adyen]] · [[adyen-multi-pay-in]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's multi pay-in guide describes allocating payments **processed by a third-party pay-in partner** after their funds are collected in a multi pay-in account, using separate split instructions to credit user and platform balance accounts. It is a distinct allocation route from an ordinary Adyen-acquired pay-in; the guide does not establish the external PSP's payment result, seller/merchant-of-record identity, legal ownership of funds, or a completed transfer. See [[adyen]] and [[adyen-platforms]].

### Key takeaways · 2026-09-15

- Prerequisites are Checkout API credentials and subscription to Transfer and/or Transaction webhooks. Adyen says each individual payment must be allocated to balance accounts within 24 hours from settlement in the multi pay-in account; the page frames this as a regulatory-compliance limitation. The guide states no region list or partial-failure/atomicity rule, so do not infer either. See **Requirements**, raw lines 27–36.
- Make one POST `/payments` for **each individual third-party payment**. Its required top-level fields include `amount`, `paymentMethod.type=multi_payin`, `additionalData.tokenDataType=MultiPayIn`, `additionalData.BalancePlatform.balanceAccount` identifying the multi pay-in account, `merchantAccount`, `reference`, and `splits`. The request `reference` returns as `merchantReference`; `resultCode: Authorised` in the test example is not proof of downstream balance booking or bank receipt. See raw lines 38–52, 79–128, and 407–425.
- Each split specifies a target and amount according to its `type`. `BalanceAccount` allocates to a user's or platform's chosen balance account; `Commission` books platform commission to the liable balance account and does not require an `account` field. `AdyenMarkup`, `AdyenCommission`, `PaymentFee`, and `AdyenFees` are fee-booking types. The split `reference` is required for `BalanceAccount` and needed for refund/reconciliation. Distinguish the source multi pay-in BA from destination user BA and platform liable BA. See raw lines 54–67.
- Adyen recommends explicit transaction-fee splits. If no fee-booking instructions are supplied, it says **all transaction fees default to the platform liable balance account**. The USD 400 example allocates USD 396 to the user, USD 4 commission to the liable account, and fee deduction from liable; these are example amounts, not universal fee rates or final balances. See raw lines 69–75, 79–128, and 1361–1373.
- Webhooks and accounting report rows represent separate legs: outgoing `internal/internalTransfer` from multi pay-in, incoming `platformPayment/capture/BalanceAccount` to the user, incoming `Commission` to liable, and outgoing fee capture from the selected or default liable account. Transfer `received`, `authorised`, and `booked`/`captured` stages and a later Transaction webhook should be checked for the relevant leg; an authorization response or one leg does not prove every leg completed. See raw lines 427–450, 454–1036, 1038–1360, and 1361–1667.
- The 2024 test examples contain internal inconsistencies: the user-credit captured transfer shows balance-account suffix `00002` although the request, preceding user-credit events, and booked transaction show `00001`; the commission “Transaction booked” sample shows `-400` despite the commission-credit narrative and transfer samples showing a positive 400. Preserve exact live event IDs, account IDs, signs, currencies, and timestamps in actual reconciliation; do not use these sample values as operational proof. See raw lines 108, 767–769, 918–920, 1026–1029, 1038–1051, and 1320–1334.

### Detail locators · 2026-09-15

- **Allocation request and sample response:** raw lines 38–426. Language-library snippets use pinned versions and mostly test environments; live examples mention `liveEndpointUrlPrefix` (raw lines 130–405). They are examples, not claims of tested integration or current API version.
- **Fund movements:** raw lines 427–1667, with outgoing multi pay-in debit (438–731), user credit (732–1036), platform commission (1038–1360), and fee debit (1361–1667). Match `category`, `direction`, `type`, `platformPaymentType`, references and transaction IDs to the leg before interpreting `received`, `authorised`, `booked`, or `captured`.
- **Reports and reconciliation:** Balance Platform Accounting Report includes multi pay-in, liable, and user balance-account changes. Its excerpt has booking/value dates, time zones, currencies, amounts, statuses and separate reference fields; it is an illustrative report excerpt, not bank settlement evidence. See raw lines 1668–1688.
- **Pay out:** after settlement into the user's balance account, the guide routes to the already configured payout schedule or an on-demand payout. It does not show payout initiation or bank arrival for a given payment. See raw lines 1689–1691.
- **Refund navigation:** linked next-step guide is separate, unread behavioral authority. See raw lines 1693–1697.

### Related · 2026-09-15

- [[adyen-platforms]] — Adyen for Platforms context.
- [[adyen-reporting]] — report navigation; the exact multi pay-in report excerpt remains in this raw.
- [[source-adyen-docs-platforms-manage-liable-accounts]] — liable-balance account context.

## Raw Sources

- [[raw/adyen/docs/platforms/multi-pay-in/payments/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/multi-pay-in/payments/2026-09-15|Adyen Allocate third-party payments, fetched 2026-09-15]]

---
title: "Split transactions between balance accounts | Adyen for Platforms"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/online-payments/split-transactions"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/online-payments/split-transactions/2026-12-27.md"
  - "adyen/docs/platforms/online-payments/split-transactions/2026-09-15.md"
tags: [adyen, platforms, online-payments, split-transactions, balance-accounts]
---

## Overview

Adyen for Platforms describes how a platform directs the booking of online transaction funds and fees between its users’ balance accounts and its liable balance account. For a specific transaction, API split instructions override automatic split configuration profiles applied to the user’s store (2026-12-27, lines 15–25).

## Key takeaways

The Checkout timing list covers authorization, authorized amount updates, capture and refunds. Splitting a payment at capture requires a payment method that supports separate captures (2026-12-27, lines 34–48).

For explicit payment or refund splits, cover the full transaction amount with one object per part in the splits array. The request table covers authorization, capture and refunds. For potential chargebacks, the guide places platformChargebackLogic on authorization or capture requests. Neither field table documents amount updates (lines 78–111).

Each split needs a type. An omitted account directs that split to the liable balance account where omission is permitted. BalanceAccount requires account, amount and reference. TopUp requires account and amount, with reference recommended (lines 113–135).

Lines 50–76 distinguish payment and refund amounts, commissions, fees and conversion remainders, user top-ups, and disputed amounts and chargeback fees. Instructions alone do not establish successful booking or payout.

> [!info] Documentation changes
> On 2026-09-15, the guide described automatic splitting for all transactions through a user’s store and said the whole transaction amount and fees went to the liable balance account if neither a profile nor an API request supplied instructions (lines 19–30). On 2026-12-27, the guide focuses on specific transactions and retains API precedence over store profiles without restating that whole-transaction default (lines 15–32). Its omission establishes no change in processing. Both captures separately describe the liable-account destination for an individual split without an account, subject to type-specific requirements (2026-09-15, lines 120–140 and 2026-12-27, lines 115–135).
>
> The wiki’s 2026-10-18 statement that payment and refund requests use a splits array was too broad if read as requiring explicit splits on every request. Both guides describe the array for per-request instructions and recognize store profiles (2026-09-15, lines 21–30 and 87–97 and 2026-12-27, lines 21–27 and 82–92). Both timing lists include amount updates, but neither chargeback table establishes platformChargebackLogic for that operation (2026-09-15, lines 39–47 and 105–114 and 2026-12-27, lines 34–42 and 100–109). The separate-capture condition is unchanged. The capture link that pointed to in-person payments on 2026-09-15 (line 102) now points to online payments on 2026-12-27 (line 97), matching both Next steps sections (lines 148–150 and 143–145 respectively).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2024-last-modified [[adyen]] for Platforms overview, captured 2026-09-15, maps how online transaction amounts and fees are assigned to users' balance accounts and the platform's liable balance account. A store-linked automatic split configuration can supply instructions, while split instructions in an API request override that profile. If neither supplies instructions, the whole transaction amount and fees book to the liable balance account. These are booking rules; the page does not determine a legal seller, merchant of record, payee, payment outcome or bank payout. [[adyen-platforms]]

### Request timing and booking scope · 2026-09-15

- The overview routes per-transaction instructions to Checkout `/payments` or `/sessions` at authorization, `/payments/{paymentPspReference}/amountUpdates` for an authorization amount update, `/payments/{paymentPspReference}/captures` at capture, and `/payments/{paymentPspReference}/refunds` for refunds. Capture-time splitting is possible only for payment methods supporting separate captures. Potential chargeback booking logic is placed in `platformChargebackLogic` on an authorization or capture request, rather than in the payment/refund `splits` array. See raw lines 39–53 and 105–116.
- For payments, the page lists sale amount, platform commission, payment fees, currency-conversion remainder and user top-up as possible booking subjects; for refunds it lists returned sale amount, refunded commission, refund fees and conversion remainder; for chargebacks it lists disputed amount and chargeback fees. This is orientation to split subjects, not a promise that each product, payment method, fee or lifecycle operation is eligible in every account. See raw lines 55–81.
- Payment and refund requests use a `splits` array with one object per part of the full transaction amount. `type` identifies a split's purpose; the table at raw lines 118–140 distinguishes `BalanceAccount`, `Commission`, fee aggregates and granular fees, `VAT`, `Remainder`, `Surcharge` and `TopUp`, with type-specific required or recommended `account`, `amount` and `reference` fields. For a `BalanceAccount` split the table lists `account`, `amount` and `reference` as required. The page says an unspecified `account` routes a split to the liable balance account, but that general statement should not be read as making a required `BalanceAccount.account` optional or defining invalid-account behavior.

### Evidence and source boundaries · 2026-09-15

- This overview provides no webhook trace or executed transaction. Request instructions, profile settings and split-type tables do not prove authorization, capture, refund, chargeback, balance booking, payout or bank receipt. Specific authorization, capture, refund, chargeback, fee and automatic-configuration guides supply their own conditions and outcome evidence; do not infer invalid-account fallbacks, capability status, partial-operation behavior or fee allocation from this overview alone.
- **Pinned wording/navigation caveats:** the refund list calls the returned commission a “marketplace's commission” at raw line 72 even though the page frames the integration as a platform; that word does not establish a marketplace or merchant-of-record model. The payment/refund related-links list points “Split a payment at capture” to an in-person URL at raw line 102, while this page's Next steps link points to the online capture route at lines 148–150. Use the route appropriate to the online flow rather than treating the first link as online behavior evidence.

### Detail locators · 2026-09-15

- **Store profile, request override and liable-account default:** raw lines 19–30.
- **Authorization/amount-update/capture/refund endpoints and separate-capture condition:** raw lines 39–53.
- **Payment, refund and chargeback booking subjects:** raw lines 55–81.
- **`splits` object scope, API links and chargeback-logic route:** raw lines 83–116.
- **Split-type field table, account wording and remaining online-capture link:** raw lines 118–154.

### Related · 2026-09-15

- [[adyen-platforms]]
- [[adyen-automatic-split-configuration]] — store-linked profile context
- [[source-adyen-docs-platforms-online-payments-split-transactions-split-payments-at-authorization]] — authorization-time conditions
- [[source-adyen-docs-platforms-online-payments-split-transactions-split-payments-at-capture]] — online capture conditions
- [[source-adyen-docs-platforms-online-payments-split-transactions-split-refunds]] — refund conditions
- [[source-adyen-docs-platforms-online-payments-split-transactions-split-chargebacks]] — chargeback conditions
- [[source-adyen-docs-platforms-online-payments-transaction-fees]] — fee allocation detail

## Raw Sources

- [[raw/adyen/docs/platforms/online-payments/split-transactions/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/online-payments/split-transactions/2026-09-15|Adyen Platforms online split-transactions overview — collected 2026-09-15]]

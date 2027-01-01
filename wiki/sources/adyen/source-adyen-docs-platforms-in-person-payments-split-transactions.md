---
title: "Split Adyen Platforms in-person transactions between balance accounts"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/in-person-payments/split-transactions"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/in-person-payments/split-transactions/2026-12-27.md"
  - "adyen/docs/platforms/in-person-payments/split-transactions/2026-09-15.md"
tags: [adyen, platforms, in-person-payments, split-payments, balance-accounts]
---

## Overview

The December 27, 2026 Adyen for Platforms guide explains how a platform can split in-person transaction funds across any number of balance accounts on the platform, including the user's balance accounts and the platform's liable balance account. Request instructions override automatic split profiles applied to the user's store (lines 19–25, 55–57).

## Key takeaways

Beyond the general in-person requirements, the platform needs a Terminal API integration with payment terminals or a Mobile solution. Standalone does not support individual payment or refund split instructions (lines 34–40).

For Terminal API payment authorizations and referenced refunds, send form-encoded key-value pairs or Base64-encoded JSON in `SaleToAcquirerData`. For Checkout API `/payments/{paymentPspReference}/captures`, use the authorization PSP reference and the `splits` array despite the broader `SaleToAcquirerData` wording under Split types (lines 42–53, 83–95, 103–105).

Identify each split's purpose with `type`. Omitting `account` directs that split to the platform's liable balance account. A `BalanceAccount` split requires the user's destination balance account ID in `account`, plus `amount` and `reference`. `Commission` requires `amount` and recommends `reference` (lines 105–114). Lines 115–124 cover fees, VAT, surcharges and tips. The chargeback section lists disputed amounts and fees and points to online payment guidance (lines 76–81).

> [!info] Documentation changes
> On 2026-09-15, the guide explicitly described automatic splitting of all transactions through a user's store. It said the entire transaction amount and fees went to the platform's liable balance account if neither a profile nor an API request supplied instructions (lines 15–26). On 2026-12-27, the title and introduction focus on specific transactions and omit that whole-transaction default (lines 15–32). Both captures retain request precedence over store profiles (2026-09-15 line 38, 2026-12-27 line 25). Both distinguish Terminal API authorizations and referenced refunds from Checkout API captures despite the broader `SaleToAcquirerData` wording under Split types (2026-09-15 lines 90–100 and 110, 2026-12-27 lines 85–95 and 105). Both retain the liable-account fallback for an individual split missing `account` and require the user's balance account ID for a `BalanceAccount` split (2026-09-15 lines 112–119, 2026-12-27 lines 107–114). December's omission leaves the outcome without any instructions unconfirmed and does not establish a change in booking behavior or withdrawal of automatic profiles.

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen for Platforms overview, last modified 2024-04-23 and captured 2026-09-15, routes in-person transaction split instructions between a user's balance accounts and the platform's liable balance account. It distinguishes automatic store split configuration from request-level instructions for authorization, capture, and referenced refund. It names chargeback split purposes but directs chargeback detail to a separate online-payments page. This overview describes booking instructions, not proof that a payment was authorized, funds booked, or a payout completed.

### Key takeaways · 2026-09-15

- Split configuration profiles can automatically apply to transactions through a user's store. Split instructions in a specific API request override those profiles. If neither route supplies instructions, the page says the entire transaction amount and fees are booked to the platform's liable balance account. A missing `account` within a split instruction also routes that split amount to the liable balance account; these are different fallback conditions.
- The stated per-request integration requires Terminal API with payment terminals or a Mobile solution, in addition to general in-person Platforms requirements. Standalone does not support adding split instructions to individual payments or refunds. This does not rule out automatic store profiles for standalone; their setup belongs to the linked configuration guide.
- Authorization uses a Terminal API payment request; capture uses Checkout API `/payments/{paymentPspReference}/captures`; refunds use Terminal API *referenced* refund requests. Terminal API payment and referenced-refund splits go in `SaleToAcquirerData` as form-encoded key-value pairs or Base64-encoded JSON. Capture uses the original authorization PSP reference and a `splits` array in the Checkout capture request. The `## Split types` prose broadly mentions `SaleToAcquirerData`, but the page's capture-specific instructions use `splits`; follow the operation-specific path.
- The page lists payment booking purposes including sale amount, platform commission, transaction fees, and user top-up; refund purposes include returned sale amount, returned commission, and refund fees. Its chargeback tab lists disputed amount and chargeback fees but does not document an in-person chargeback request or booking sequence. The table identifies `BalanceAccount`, `Commission`, fee components and aggregates, `VAT`, `Surcharge`, and `Tip`; `BalanceAccount` requires an account, amount, and reference, while `Commission` requires amount. See the raw table for other fields and fee variants.
- This overview does not specify split currency units, partial capture/refund rules, original split references, invalid-target behavior, payment-method eligibility, webhook outcome evidence, or settlement ownership. Use its linked operation-specific guides and current API contracts for those details. The user balance account and platform liable balance account are distinct destinations; their mention does not establish Merchant of Record, legal seller, or funds ownership.

### Detail locators · 2026-09-15

- `## Requirements` and `## Split specific transactions`: Terminal API/Mobile scope, standalone limitation, request-over-profile precedence.
- `## When to provide split instructions`: separate authorization, Checkout capture, referenced refund routes; `### Tab: Chargebacks` lists booking purposes only.
- `## Send split instructions`: Terminal `SaleToAcquirerData` encoding versus capture `splits` array and payment PSP reference.
- `## Split types`: required/recommended fields by split type and omitted-account liable fallback.
- `## Next steps`: linked operation-specific guides for authorization, capture, and refund.

### Related · 2026-09-15

- [[adyen-platforms]] — main Platforms concept and source route.
- [[adyen]] — provider profile.

## Raw Sources

- [[raw/adyen/docs/platforms/in-person-payments/split-transactions/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/in-person-payments/split-transactions/2026-09-15|Adyen split transactions between balance accounts (fetched 2026-09-15)]]

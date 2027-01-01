---
title: "Process online payments for Adyen for Platforms"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/online-payments"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/online-payments/2026-12-27.md"
  - "adyen/docs/platforms/online-payments/2026-09-15.md"
tags: [adyen, platforms, online-payments, split-payments, balance-accounts]
---

## Overview

Adyen for Platforms lets platforms process online payments on behalf of users and allocate funds and fees between users’ balance accounts and the platform’s liable balance account. The December 27, 2026 guide explains how Adyen selects split instructions and illustrates booking, settlement and payout (lines 19, 41–64, 68–87).

## Key takeaways

The platform needs an online payments integration and checkout UI, Checkout and Transfers API credentials, a server that accepts standard webhooks and a subscription to transfer or transaction webhooks or both. Account holders need receivePayments, receiveFromPlatformPayments and sendToTransferInstrument. Without valid receiveFromPlatformPayments, Adyen cannot allocate funds to that holder’s balance account and books the full amount to the platform’s liable account (lines 27–35). Sessions is the recommended server-side default. Advanced supports more use cases (lines 36–37).

The platform can link conditional split rules to a user’s store or send a splits array in authorization, capture or refund requests. For chargebacks, use platformChargebackLogic in authorization or capture requests instead. A balance platform can also have default chargeback logic (lines 51–52).

Request instructions take precedence over the store profile. If neither applies, Adyen checks transaction-specific fallback rules before booking the entire amount and fees to the liable account if none applies (line 62).

> [!warning] Contradiction
> Conflict. The 2026-09-15 guide said that without profile or API split instructions, the entire transaction amount and fees went to the platform’s liable balance account (lines 43–48). The wiki’s 2026-10-16 summary repeated that rule without qualification (line 20). It accurately reflected September’s wording but overstates the rule for 2026-12-27. December retains request precedence over the store profile, then applies transaction-specific fallback rules when neither source supplies applicable instructions. Only if no fallback applies does this sequence end in full liable-account booking (lines 60–64). December also explains conditional store rules, default chargeback logic and the distinct request fields for individual transactions and chargebacks (lines 47–52). September described generic per-request instructions (lines 43–46). The unchanged capability restriction independently directs the full amount to the liable account when receiveFromPlatformPayments is not valid (both captures, line 35). The checkout requirements and illustrated payment-to-payout amounts remain unchanged (2026-09-15, lines 27–37 and 54–73, 2026-12-27, lines 27–37 and 68–87). The revised wording establishes no implementation date.

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen for Platforms online-payments overview, last modified 2023-04-28 and captured 2026-09-15, explains how a platform processes online transactions on behalf of users and directs payment amounts, commissions, fees and costs between user balance accounts and the platform's liable balance account. It gives prerequisites, split-instruction precedence and an illustrative flow from customer payment through booking, settlement and payout. It does not establish a specific merchant of record, legal fund owner, successful authorization, completed settlement or actual bank receipt.

### Key takeaways · 2026-09-15

- The stated prerequisites are an Adyen online-payments integration and checkout UI; Checkout API and Transfers API credentials; a server able to receive standard webhooks, with subscription to transfer and/or transaction webhooks; and account holders with `receivePayments`, `receiveFromPlatformPayments` and `sendToTransferInstrument` capabilities. If `receiveFromPlatformPayments` is not in a valid state, funds cannot be allocated to that account holder's balance account and the full amount is booked to the platform's liable balance account. Credential possession or a capability name alone does not prove a valid grant.
- For the online-payments integration the page offers server-side Sessions flow (one Checkout API `/sessions` request) and Advanced flow (`/paymentMethods`, `/payments`, `/payments/details` requests). Sessions is the recommended default for most integrations; Advanced supports more use cases. The page does not set a specific Checkout API version or payment-method entitlement.
- The platform must direct funds and fees to the intended balance accounts. It can define automatic instructions with a store split-configuration profile or include split instructions per API request. Request-level instructions override profile instructions. If neither is supplied, the whole transaction amount and fees are booked to the liable balance account. A split instruction is not itself evidence of final booking or payout.
- The diagram's USD 400 payment, USD 396 user allocation, USD 4 platform commission, USD 2 fee deducted from the liable balance account and later USD 396/USD 2 payouts are one example. They are not universal fees, currencies, split ratios or guaranteed lifecycle outcomes. Booking, settlement and payout are separate stages. The page links detailed manual-split and automatic-profile guides; their behavior is not imported here.
- The captured page does not prescribe test/live activation steps or describe authorization, capture, refund or chargeback state transitions. Later payment and webhook records must establish any particular outcome.

### Detail locators · 2026-09-15

- `## Requirements`: Checkout integration/UI, credentials, webhook, capability and Sessions/Advanced prerequisites.
- `## Split transactions`: profile versus request-level instructions, precedence and missing-instruction fallback.
- `## Flow of funds`: illustrative USD 400 booking, settlement and payout sequence.
- `## Next steps`: manual and automatic split guide links.

### Related · 2026-09-15

- [[adyen-platforms]] — platform-specific integration and source route.
- [[adyen-online-payments]] — general online checkout integration context.
- [[adyen]] — provider profile.

## Raw Sources

- [[raw/adyen/docs/platforms/online-payments/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/online-payments/2026-09-15|Adyen process online payments for Platforms (fetched 2026-09-15)]]

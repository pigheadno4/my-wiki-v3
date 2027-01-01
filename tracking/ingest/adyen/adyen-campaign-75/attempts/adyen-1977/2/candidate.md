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

The December 27, 2026 Adyen for Platforms guide explains how platforms process online payments on behalf of users and how Adyen selects split instructions. Its USD 400 example illustrates booking, settlement and payout without proving any actual outcome (lines 19, 41–64, 68–87).

## Key takeaways

The platform needs an online payments integration and checkout UI, Checkout and Transfers API credentials, a server that accepts standard webhooks and a subscription to transfer or transaction webhooks or both. Account holders need receivePayments, receiveFromPlatformPayments and sendToTransferInstrument. Without valid receiveFromPlatformPayments, Adyen cannot allocate funds to that holder’s balance account and books the full amount to the platform’s liable account (lines 27–35). Sessions is the recommended server-side default. Advanced supports more use cases (lines 36–37).

The platform must define how to split funds between users’ balance accounts and its liable balance account to book funds and fees correctly. It can link conditional split rules to a user’s store or send a splits array in authorization, capture or refund requests. For chargebacks, it can configure balance-platform default logic or send platformChargebackLogic in authorization or capture requests (lines 41–52).

Adyen prioritizes request instructions over the store profile. If neither supplies applicable instructions, Adyen uses transaction-specific fallback rules. If no fallback applies, Adyen books the full amount and fees to the platform’s liable account (lines 60–64).

> [!warning] Contradiction
> Conflict. The 2026-09-15 guide said that without profile or API split instructions, Adyen booked the entire transaction amount and fees to the platform’s liable balance account (lines 43–48). The 2026-10-16 wiki repeated that rule at line 20. Applying it directly to 2026-12-27 would skip a step. Adyen still prioritizes request instructions over the store profile. When neither supplies applicable instructions, Adyen uses transaction-specific fallback rules. If no fallback applies, Adyen books the full amount and fees to the liable account. The overview does not specify what each applicable fallback books (2026-12-27, lines 60–64).
>
> Both guides require the platform to define split instructions (lines 41–43 in each). September described automatic store splits and per-request instructions generally (2026-09-15, lines 45–46). December explains conditional store rules, the splits array for authorization, capture or refund requests, and separate chargeback options using balance-platform default logic or platformChargebackLogic in authorization or capture requests (2026-12-27, lines 51–52). The checkout prerequisites and independent full-amount booking to the liable account when receiveFromPlatformPayments is not valid remain unchanged (lines 27–37 in both captures).
>
> The 2026-10-16 wiki overstated the evidence required for outcomes at line 22. Both the 2026-09-15 and 2026-12-27 guides require a server that accepts standard webhooks and a subscription to transfer or transaction webhooks or both (lines 30–31 in each). Neither requires a combination of payment and webhook records to establish every outcome or identifies confirming events for each stage. The unchanged USD 400 example illustrates booking, settlement and payout without proving that any occurred (2026-09-15, lines 54–73 and 2026-12-27, lines 68–87). The revision establishes no operational effective date.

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

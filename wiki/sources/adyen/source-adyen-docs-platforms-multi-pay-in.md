---
title: "Multi pay-in overview | Adyen for Platforms"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/multi-pay-in"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/platforms/multi-pay-in/2026-12-27.md"
  - "adyen/docs/platforms/multi-pay-in/2026-09-15.md"
tags: [adyen, platforms, multi-pay-in, third-party-payments, balance-accounts, refunds]
---

## Overview

Adyen for Platforms multi pay-in consolidates Adyen and third-party payment volume in one balance platform. The December 27 guide describes a limited pilot and directs interested platforms to their Adyen contact (lines 19–24).

## Key takeaways

Platforms need an online payments integration, Checkout and Transfers API credentials, and a subscription to Transfer or Transaction webhooks or both. Account holders need sendToBalanceAccount and receiveFromBalanceAccount. Multi pay-in does not support separate authorization and capture (lines 26–39).

Adyen creates a separate payout account for each pay-in partner and legally holds it solely for users’ benefit pending allocation. The platform must allocate funds within 24 hours of receipt. It sends a Checkout POST /payments request for each payment, specifying splits between user and platform liable balance accounts. Without split instructions, all funds and fees go to the platform’s liable balance account (lines 43–53, 57–61).

Partial and full refunds vary by partner. Generally, the partner refunds the customer and withholds the amount from the next payout. The platform then requests a Checkout refund so Adyen debits the specified balance accounts and credits the multi pay-in account. This offset alone cannot confirm customer receipt. The example mixes EUR deductions with a USD transfer (lines 84–94, 100–107).

> [!warning] Contradiction
> Conflict in the refund example persists across both captures. EUR 98 and EUR 2 deductions accompany a USD 100 transfer, with no conversion explained (2026-09-15 lines 95–102, 2026-12-27 lines 100–107). The 2026-09-15 introduction described consolidation without stating availability (lines 17–21). The 2026-12-27 introduction adds limited pilot availability and directs interested platforms to their Adyen contact (lines 17–24). Neither capture establishes when the pilot began or whether a particular platform qualifies. The prerequisites, capture restriction, 24-hour allocation deadline, split default and partner-dependent refund sequence remain unchanged (2026-09-15 lines 27–40, 46–56, 81–89, 2026-12-27 lines 32–45, 51–61, 86–94). The earlier summary’s description of separate top-up navigation was misleading. Both captures label a top-up option but point it to the refunds page (2026-09-15 lines 114–116, 124–126, 2026-12-27 lines 119–121, 129–131).

## Related

- [[adyen]] · [[adyen-multi-pay-in]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] for Platforms page introduces **multi pay-in**, a service that brings Adyen-acquired and third-party pay-in-partner volume into one Adyen balance-platform environment. Third-party payment proceeds first enter a dedicated multi pay-in account and are then allocated to user and platform liable balance accounts. The page describes a product flow, not proof that a particular partner, region, currency, account or payment is enabled, settled, booked or paid out. See [[adyen-multi-pay-in]] and [[adyen-platforms]].

### Key takeaways · 2026-09-15

- **Prerequisites and limit.** The guide requires an Adyen for Platforms **online payments** integration, credentials for **Checkout API and Transfers API**, Transfer and/or Transaction webhook subscription, and account-holder `sendToBalanceAccount` and `receiveFromBalanceAccount` capabilities. Multi pay-in **does not support separate authorization and capture**. These are stated requirements, not evidence that any account currently has the capabilities or that a third-party provider supports a proposed flow. [Raw: Requirements, lines 21–34]
- **Account identity and time boundary.** Adyen says it creates a multi pay-in account in the balance platform when the service is requested, one per pay-in partner, to receive that partner's payouts. It says this account is legally held by Adyen solely for the users' benefit while their funds await allocation. The platform must allocate funds received there to balance accounts within **24 hours** for the stated regulatory reason. This source does not specify a region/currency availability list or prove legal ownership, Merchant-of-Record status, or the destination of a particular transaction. [Raw: How it works and 1. Receive funds, lines 36–50]
- **Allocate third-party payments.** After funds reach the source multi pay-in account, the platform makes Checkout POST `/payments` requests with split instructions to allocate each payment to a user's balance account and, where applicable, its own liable balance account. With no split instructions, the page says **all funds and fees book to the liable balance account**. The diagram illustrates a user sale credit, platform commission, partner-deducted processing fees and balance-platform payouts; it is an example, not a universal fee allocation or completed funds movement. The linked allocation guide supplies per-payment request and webhook details. [Raw: 2. Allocate payments, lines 52–77]
- **Refund responsibility.** A partial or full third-party-payment refund can use multi pay-in, but the process varies by partner. The page's general sequence has the **pay-in partner transfer the refund amount to the user's customer** and withhold that amount from a later payout batch; the platform then requests an Adyen Checkout refund to debit specified balance accounts and move the offset to the multi pay-in account. An Adyen debit or internal offset alone does not prove the partner returned funds to the customer. The refund diagram mixes EUR 98/EUR 2 balance deductions with a **USD 100** full-refund transfer; do not infer a conversion rate or a validated currency-consistent refund from it. [Raw: 3. Refund payments, lines 79–104]

### Detail locators · 2026-09-15

- Raw `Requirements` (lines 21–34): online-channel/API/webhook/capability prerequisites and separate-authorisation/capture limitation.
- Raw `How it works` and `1. Receive funds` (lines 36–50): pay-in partner, source account, Adyen-held-for-user-benefit wording and 24-hour allocation.
- Raw `2. Allocate payments` (lines 52–77): Checkout allocation, split fallback and illustrative diagram; deeper request and webhook behavior is in the linked allocation source.
- Raw `3. Refund payments` (lines 79–104): partner-owned customer return, Adyen debit/offset sequence and inconsistent example currencies.
- Raw `Next steps` (lines 106–126): separate receive-funds, top-up, allocation and refund navigation; these links do not by themselves prove behavior or outcomes.

### Related · 2026-09-15

- [[adyen-multi-pay-in]] — focused service concept
- [[adyen-platforms]] — platform/user and balance-account context
- [[source-adyen-docs-platforms-multi-pay-in-payments]] — detailed allocation route
- [[source-adyen-docs-platforms-multi-pay-in-refunds]] — detailed refund route
- [[source-adyen-docs-platforms-multi-pay-in-top-up-multi-pay-in]] — internal top-up route

## Raw Sources

- [[raw/adyen/docs/platforms/multi-pay-in/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/multi-pay-in/2026-09-15|Adyen multi pay-in overview — collected 2026-09-15]]

---
title: "Adyen gift cards"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/gift-cards"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/gift-cards/2026-12-27.md"
  - "adyen/docs/payment-methods/gift-cards/2026-09-15.md"
tags: [adyen, gift-cards, stored-value, online-payments, point-of-sale]
---

## Overview

Adyen’s December 27, 2026 guide covers online and in-person acceptance of virtual and plastic stored-value gift cards. Merchants must first complete onboarding with a gift card provider. Some plastic cards are reloadable, while others are disposable (lines 19–21).

## Key takeaways

When the balance falls short, the shopper can pay the remainder with another method. In Sessions, the merchant server sends only /sessions for the full purchase amount. Web, iOS and Android Drop-in handle all order and partial-payment requests. Web Components also handle those requests, but the merchant creates Components for the remaining payment options. In Advanced, the merchant creates an order through /orders and submits partial payments through /payments (lines 25–32).

For merchant-only cards, the merchant receives funds upfront and redemption deducts value without exchanging funds. For multi-business cards, the provider pays the redeeming merchant (lines 36–40). Balance checks and deactivation depend on provider and channel (line 44).

The Loyalty program row marks refunds, partial refunds and separate captures as supported, and recurring payments, partial captures and chargebacks as unsupported. Check applicable transaction limits with the provider (lines 46–50). Integration routes appear at lines 52–70. The directory permits genericgiftcard for unlisted cards and also assigns it to Savvy. Netscard’s country entry ends in a question mark (lines 72–120).

> [!info] Documentation changes
> On 2026-09-15, lines 23–27 allowed shoppers with insufficient gift card balances to pay the remainder another way and referred merchants to integration-specific instructions. On 2026-12-27, lines 23–32 retain that option and specify who makes the requests. In Sessions, the merchant server sends only /sessions for the full purchase amount. Web, iOS and Android Drop-in or Web Components handle the order and partial payments. Merchants using Web Components must create Components for the remaining payment options. In Advanced, merchants use /orders to create the order and /payments for partial payments. Both captures retain provider onboarding, funding arrangements, provider and channel restrictions, the Loyalty program capability row, transaction-limit advice and the same brand directory (2026-09-15 lines 19–21, 29–45 and 67–115, 2026-12-27 lines 19–21, 34–50 and 72–120). The added detail does not establish when these flows became available.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen gift-card overview, last modified 2023-08-23 and captured 2026-09-15, describes virtual or plastic stored-value cards, online and in-person acceptance, partial payments, provider funding arrangements, other stored-value transactions, and a dated brand/provider table. It is not a current provider-availability list, merchant entitlement, or payment recipe. See [[adyen]], [[adyen-online-payments]], and [[adyen-pos-gift-cards]] for adjacent integration routes.

### Key takeaways · 2026-09-15

- Gift cards store monetary value on the card rather than in a bank account; some plastic cards can be reloaded and others are disposable. Adyen says it can process online and in-person gift-card payments, but merchant onboarding with a gift-card provider comes first. See raw lines 19–21.
- If balance is below the full purchase amount, a gift card can cover part and another method the rest; additional steps depend on integration. For a card usable only at the merchant, Adyen's page says funds are received upfront and redemption removes value through the provider without a new funds exchange. For a card usable at multiple businesses, the provider pays the redeeming merchant. These are distinct funding descriptions, not a settlement schedule. See raw lines 23–35.
- Other transactions, such as balance inquiry or deactivation, use separate stored-value guidance and depend on provider and online-versus-POS channel. The page routes to Web UI, API-only merchant UI, and in-person POS guides. See raw lines 37–39 and 47–65.
- A single capability row labeled “Loyalty program” lists Direct flow, International/Multiple scope, recurring and chargebacks unavailable, refunds/partial refunds and separate captures available, and partial captures unavailable. The refunds cell points to note [1], whose text discusses regulatory transaction-amount limits for some gift cards. Treat the row as a dated table entry, not a universal gift-card or account guarantee. See raw lines 41–45.
- The supported gift-card table maps named cards to country/region labels, paymentMethod.brand and provider; genericgiftcard is stated for cards not listed. These are dated directory labels. For example, Netscard's country cell includes a question mark, and Savvy is itself listed with genericgiftcard. Do not infer current country coverage, brand uniqueness, or provider onboarding from the table alone. See raw lines 67–115.

> [!warning] Dated matrix and directory qualifications
> The capability row is labeled “Loyalty program,” not every provider/card; its refunds footnote leads to a general transaction-amount limit statement (raw lines 41–45). The table includes an uncertain Netscard geography and a listed Savvy/genericgiftcard pairing (raw lines 69 and 95–102). Check provider and channel conditions before applying these entries to a specific program.

### Detail locators · 2026-09-15

- Stored-value definition and provider onboarding: raw lines 19–21.
- Partial payment and funding models: raw lines 23–35.
- Other operations and channel/provider limits: raw lines 37–39.
- Capability row and amount-limit note: raw lines 41–45.
- Web, API-only, POS navigation: raw lines 47–65.
- Brand/provider/country table and genericgiftcard statement: raw lines 67–115.

### Related · 2026-09-15

- [[adyen-online-payments]]
- [[adyen-pos-gift-cards]]
- [[source-adyen-docs-point-of-sale-alternative-payment-methods-gift-cards-terminal-api]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/gift-cards/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/gift-cards/2026-09-15|Gift cards overview, captured 2026-09-15]]

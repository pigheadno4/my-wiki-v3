---
title: "Stripe: Link"
type: source
date_ingested: 2026-05-07
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/link"
raw_files:
  - "stripe-payments-link-2026-11-07.md"
  - "stripe-link-2025.md"
tags: [stripe, wallets, link, digital-wallet, instant-bank-payments, klarna, card-wallet, manual-capture, recurring]
date_updated: 2026-12-21
---

## November 2026 · payments/link

The November 7, 2026 overview describes Link as a digital wallet that lets customers save and reuse payment details across supported checkout integrations. It covers country restrictions, returning-customer authentication, available funding methods and settlement.

- Link is unavailable in India. In Brazil and Thailand, the restriction applies specifically to Link in the Payment Element. (L15–17)
- Link recognizes enrolled customers by email address, phone number or browser cookie. Customers receive a one-time passcode to authenticate their session. Successful authentication triggers autofill of card or bank payment details and shipping information. (L24–28)
- After enrollment, customers can add backup payment methods and change shipping addresses. They can manage their account, review purchases and contact support at link.com. (L13, L30)
- Customers can use cards, bank accounts, buy now, pay later options and other methods where available. The November overview labels Klarna on Link as a public preview. (L9, L40–44)
- Link confirms transactions immediately. Successful payments settle to the merchant’s Stripe balance on the card payment timeline regardless of funding method. (L11)
- The guide lists Checkout, Payment Links, Web Elements, Mobile Elements and Invoicing. It directs merchants to payment method settings and links to separate guides for integration choices, custom checkout and future payments. (L32–66)

- [[stripe]]

## Summary

Overview of Stripe's Link digital wallet. Two integration paths produce different PaymentMethod types. Instant Bank Payments available exclusively through Link. Payment Element not supported in Thailand or Brazil. Manual capture and recurring supported.

## Key Details

**API enum**: `link` (as payment method path) or `card` + `card.wallet.type: 'link'` (card-specific path).

**Two integration paths**:
1. **Link as payment method** (recommended): PaymentMethod type = `link`, no `wallet` hash. Works with dynamic payment methods, no extra config
2. **Link within card-specific integration**: PaymentMethod type = `card`, `card.wallet.type = 'link'`. Use when you need card brand/last 4

**Funding methods**: cards, US bank accounts, Instant Bank Payments (Link-exclusive — lower cost than cards), Klarna, BNPLs.

**Immediate confirmation** regardless of funding method. Settlement same timeline as cards.

**Not supported in Payment Element** in Thailand or Brazil.

**Manual capture**: Yes. **Recurring**: Yes. **Disputes**: Yes (process varies by funding method).

**Refunds**: 5-10 business days depending on bank.

- [[source-stripe-api-checkout-sessions-create#April 2025 Basil Checkout Link wallet option]] — 2025-04-30.basil reference. Checkout Session Create wallet_options for disabling Link on one Session.

## Related Pages

- [[stripe-link]] — Link concept page

## Raw Sources

- [[raw/stripe-payments-link-2026-11-07|payments/link · 2026-11-07]]

- [[stripe-link-2025]] — verbatim webpage content (109 lines); fixed `*Link*` ×1 (line-start pattern)

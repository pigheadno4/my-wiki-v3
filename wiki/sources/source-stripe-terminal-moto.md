---
title: "Stripe Terminal: Mail Order and Telephone Order (MOTO) Payments"
type: source
date_ingested: 2026-04-24
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/features/mail-telephone-orders/overview"
raw_files:
  - "stripe-terminal-features-mail-telephone-orders-overview-2026-11-07.md"
  - "stripe-terminal-moto-2025.md"
tags: [stripe, terminal, in-person, moto, card-not-present, cnp, compliance]
date_updated: 2026-12-22
---

## November 2026 · terminal/features/mail-telephone-orders/overview

The November 7, 2026 overview described how merchants could enter card details received by phone or mail on a Terminal reader to process a payment or save a card for future payments. It covered access, transaction eligibility and merchant compliance obligations.

- The guide listed Stripe Reader S700/S710 and BBPOS WisePOS E, directed merchants to request access from Stripe support and excluded Malaysia (L11–15, L38).
- The reader prompted the merchant for the card number, CVC, expiration date and postal code, then displayed a summary before submitting the details for confirmation (L17).
- MOTO transactions were card-not-present. Card-present liability shifts and pricing did not apply to subsequent charges (L19).
- The merchant was responsible for verifying the customer’s identity. The merchant could submit a transaction as MOTO only after determining eligibility and only when the absent cardholder initiated the instruction by phone or mail (L23, L34).
- The guide required compliance with applicable regional laws and rules and directed merchants to review their obligations, including PCI requirements. Saving card details for future use required all necessary customer consents and agreements (L34).
- Separate guides covered [processing MOTO payments](https://docs.stripe.com/terminal/features/mail-telephone-orders/payments.md) and [saving a card for future payments](https://docs.stripe.com/terminal/features/mail-telephone-orders/save-directly.md) (L29–30).

> [!warning] Contradiction
> The earlier source summary and Terminal concept describe MOTO pricing as higher. The November overview excluded card-present pricing without establishing whether MOTO rates were higher (L19).

## Stripe Terminal: Mail Order and Telephone Order (MOTO) Payments

MOTO payments allow merchants to enter card details on a Terminal smart reader when the cardholder provides details over the phone or by mail.

## Key Takeaways

- **Supported readers**: S700/S710 and WisePOS E only
- **Access**: must request from Stripe support before use
- **CNP transactions**: MOTO = card-not-present — no liability shifts; different (higher) pricing than card-present
- **Reader UI**: prompts for card number, CVC, expiry, postal code → summary → confirmation
- **Two use cases**: (1) process MOTO payment immediately; (2) save card for future use
- **Not available in Malaysia**

### Compliance requirements

- Cardholder must NOT be physically present
- Transaction must be initiated by cardholder over phone or mail
- Merchant responsible for verifying cardholder identity
- Must obtain customer consent for saved cards
- PCI compliance required

## Relevant Wiki Pages

- [[stripe]] — Stripe company overview
- [[stripe-terminal]] — Stripe Terminal concept page

## Raw Sources

- [[raw/stripe-terminal-features-mail-telephone-orders-overview-2026-11-07|terminal/features/mail-telephone-orders/overview · 2026-11-07]]

- [[stripe-terminal-moto-2025]] — verbatim MOTO overview page

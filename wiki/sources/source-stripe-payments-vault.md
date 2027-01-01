---
title: "Stripe — Stripe Vault"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-vault]
canonical_url: "https://docs.stripe.com/payments/vault"
raw_files:
  - "stripe-payments-vault-2026-12-29.md"
---

## December 29, 2026 · Stripe Vault

Stripe Vault stores payment credentials so businesses can reuse saved cards without handling card numbers. The guide distinguishes Stripe Payments, forwarding to other providers, private-preview agent payments and registration of interest in independent storage.

- Obtain the customer’s consent to save their card. Checkout or the Payment Element sends the card number directly to Stripe, which saves a `PaymentMethod` associated with your `Customer`.
- Reuse the same `PaymentMethod` ID for later payments. Stripe can use network tokens for eligible payments and retrieve replacement card details from participating issuers.
- Vault and Forward requires a dedicated Stripe account team. Request access from that team to forward saved card details to a supported processor or an eligible PCI-compliant backup vault.
- In the agentic tokens private preview, an agent platform can use an eligible card saved on its Stripe account or collect a new card. After customer approval, the agent can use an agentic token and a single-use code for the approved amount.
- For storage without processing payments on Stripe, the guide offers email registration to hear about availability.

Evidence — [[raw/stripe-payments-vault-2026-12-29|Stripe Vault, December 29]] · Lines 7–11 cover credential storage and reuse. Lines 17–21 cover card security, account updates and network tokens. Lines 25–27 describe consent and `PaymentMethod` reuse. Line 31 covers forwarding access and destinations, line 35 covers agentic tokens, and lines 37–49 cover registration for independent storage.

## Related

[[stripe]] · [[stripe-vault]]

## Raw Sources

- [[raw/stripe-payments-vault-2026-12-29|December 29, 2026 · Stripe Vault]]


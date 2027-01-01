---
title: "Stripe — Adds external network token support for card payments"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-network-tokens]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/opens-external-network-token-support-for-card-payments-to-public-preview"
raw_files:
  - "stripe-changelog-endive-2026-12-16-opens-external-network-token-support-for-card-payments-to-public-preview-2026-12-29.md"
---

## December 29, 2026 · Adds external network token support for card payments

Stripe’s December 16, 2026 public preview documents how businesses that vault Visa or Mastercard network tokens themselves or through a third party can submit them directly through Stripe’s API and SDKs without private preview access.

- When creating a `PaymentMethod`, pass the token number, expiration date and payment account reference in `card.network_token`. If you omit the full card number, supply the card’s last four digits in `card.last4`. Stripe can’t derive them from the token.
- Stripe also describes `payment_method_data.card` as an undocumented way to supply credentials when creating or updating a `PaymentIntent` or `SetupIntent`. At charge time, pass the cryptogram and electronic commerce indicator in `payment_method_options.card.network_token`.
- If you supply both the full card number and the token, Stripe tries the token first and falls back to the card number only for eligible decline codes. After payment, check `PaymentMethod.card.network_token` or `Charge.payment_method_details.card.network_token` to see whether Stripe used the token.
- Use the corresponding preview SDK or send `Stripe-Version: 2026-12-16.preview` on direct API requests. Upgrade webhook endpoint versions and test the integration, including Connect if applicable. The SDK instructions specify a Workbench upgrade with a 72-hour rollback window.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-opens-external-network-token-support-for-card-payments-to-public-preview-2026-12-29|Adds external network token support for card payments, December 29]] · What’s new, lines 9–21. Impact, line 25. Changes, lines 27–91. Upgrade, lines 93–181, including REST API instructions at lines 95–104 and individual SDK versions at lines 106–179.

## Related

[[stripe]] · [[stripe-network-tokens]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-opens-external-network-token-support-for-card-payments-to-public-preview-2026-12-29|December 29, 2026 · Adds external network token support for card payments]]


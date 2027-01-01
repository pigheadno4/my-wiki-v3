---
title: "Stripe — Touch 'n Go payments"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-payment-methods]
canonical_url: "https://docs.stripe.com/payments/touch-n-go"
raw_files:
  - "stripe-payments-touch-n-go-2026-12-29.md"
---

## December 29, 2026 · Touch 'n Go payments

Stripe’s December 29, 2026 preview guide covers Touch 'n Go eWallet payments in MYR for Malaysian and US Stripe accounts, subject to eligibility review. Customers approve website payments in Touch 'n Go and return to the merchant’s site. A saved mandate authorizes future off-session charges without another redirect.

- Join the preview waitlist by email. Stripe reviews applications and contacts eligible applicants. Customers are typically in Malaysia. Manual capture is unsupported.
- For recurring payments, obtain the customer’s mandate and use `off_session` for `setup_future_usage` or SetupIntent `usage`. Using `on_session` returns an error.
- One-time and recurring payments normally range from 2 to 9,999 MYR. Custom account limits can change these bounds. For non-MYR settlement, the converted amount must also meet the settlement currency’s minimum charge.
- Customers cannot dispute payments or file chargebacks. Encourage them to contact you directly. You can issue full or partial refunds through the Dashboard or Refunds API up to 365 days after payment by default. A different refund window set by Stripe for your account takes precedence.
- Refunds start as `pending`. For accounts receiving `refund.updated` and `refund.failed`, these events indicate success and failure respectively. For legacy events, listen for `charge.refund.updated` and check the Refund’s `status` for `succeeded` or `failed`. Verify webhook signatures. Failed refunds return the amount to your Stripe balance.
- For accounts with preview access, `payment_method_details.touch_n_go` on the Charge includes the multi-use mandate ID and a wallet fingerprint. Use the fingerprint to compare wallet accounts. It does not prove customer identity.

Evidence — [[raw/stripe-payments-touch-n-go-2026-12-29|Touch 'n Go payments, December 29]] · December 29, 2026 capture, lines 7–11 for wallet and redirect, 13–69 for payment properties, account countries and products, 71–81 for the preview waitlist, 83–93 for website checkout and integration guidance, 95–101 for recurring mandates and usage settings, 103–107 for transaction limits, 109–117 for asynchronous refunds and disputes, and 119–126 for preview Charge fields.

## Related

[[stripe]] · [[stripe-payment-methods]]

## Raw Sources

- [[raw/stripe-payments-touch-n-go-2026-12-29|December 29, 2026 · Touch 'n Go payments]]


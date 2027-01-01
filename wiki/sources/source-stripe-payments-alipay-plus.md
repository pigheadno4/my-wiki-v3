---
title: "Stripe — Alipay+ payments"
type: source
date_ingested: 2026-12-31
original_format: webpage
tags: [stripe, stripe-terminal]
canonical_url: "https://docs.stripe.com/payments/alipay-plus"
raw_files:
  - "stripe-payments-alipay-plus-2026-12-29.md"
---

## December 29, 2026 · Alipay+ payments

Stripe’s December 29, 2026 guide describes a Terminal-only private preview for accepting one-time Alipay+ wallet payments by QR code with automatic capture. The `alipay_plus` payment method is separate from online `alipay`, and enabling either method does not enable the other.

- Businesses need preview approval, a supported Terminal region and country-currency combination, and completed account and location onboarding. They accept the entire supported wallet bundle. Payments are cross-border for visiting customers, with domestic payments supported only through AlipayHK in Hong Kong. The minimum is 0.50 USD or its equivalent in the payment currency.
- Use a network connection and explicitly include `alipay_plus` in the PaymentIntent’s `payment_method_types`. Do not set `setup_future_usage`. Recurring payments, saving payment methods, manual capture and offline payments are unsupported.
- The customer scans the dynamic QR code displayed by the reader or POS app and must complete payment in their wallet within three minutes. Terminal confirms the result.
- Alipay+ has no standard dispute process. Submit full or partial refunds through the Dashboard or Refunds API within 90 days of payment. Refunds are asynchronous, take up to five minutes, cannot be canceled and cannot exceed the original payment amount.

Evidence — [[raw/stripe-payments-alipay-plus-2026-12-29|Alipay+ payments, December 29]] · Request access to Alipay+ on Terminal, lines 44–63. Eligibility and availability, lines 64–85. Capabilities, Refunds and Disputes, lines 87–120. Stripe product support, lines 122–135. Customer experience, lines 137–146.

## Related

[[stripe]] · [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-payments-alipay-plus-2026-12-29|December 29, 2026 · Alipay+ payments]]


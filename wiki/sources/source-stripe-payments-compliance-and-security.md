---
title: "Stripe — Payment compliance and security"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-security]
canonical_url: "https://docs.stripe.com/payments/compliance-and-security"
raw_files:
  - "stripe-payments-compliance-and-security-2026-12-29.md"
---

## December 29, 2026 · Payment compliance and security

Stripe’s payment compliance guide helps businesses accepting online card payments check authentication requirements and choose a 3D Secure (3DS) flow based on who authenticates the cardholder and who processes the payment. It also explains how to interpret authentication results for individual payments and across transactions.

- Check whether Strong Customer Authentication (SCA) applies to European card payments. The customer’s bank can still request authentication when a payment qualifies for an exemption. In Japan, check the 3DS mandate exemptions before applying one.
- Integrate 3DS into checkout when Stripe handles both authentication and processing. Use standalone 3DS when Stripe authenticates and another provider processes the payment. For a subsequent payment without the cardholder present, consult the guidance on referencing a previous authentication. If another provider authenticates and Stripe processes the payment, check whether you can import the provider’s 3DS results.
- If you use Authorization Boost, Stripe can use Data Only to share transaction data with the issuing bank through 3DS without asking the cardholder to authenticate.
- For off-session payments using an India-issued card or UPI, check e-mandate setup even if your business is outside India.

Evidence — [[raw/stripe-payments-compliance-and-security-2026-12-29|Payment compliance and security, December 29]] · Lines 7–15 cover authentication rules and exemptions, lines 17–25 cover 3DS flow selection and Authorization Boost Data Only, lines 27–29 cover ECI and Stripe Sigma, and lines 31–33 cover India’s off-session payment requirements.

## Related

[[stripe]] · [[stripe-security]]

## Raw Sources

- [[raw/stripe-payments-compliance-and-security-2026-12-29|December 29, 2026 · Payment compliance and security]]


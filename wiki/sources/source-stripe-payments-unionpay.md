---
title: "Stripe — UnionPay card payments and Apple Pay on the web"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/unionpay"
raw_files:
  - "stripe-payments-unionpay-2026-11-07.md"
tags: [stripe, payment-methods]
---

## Overview

The November 7, 2026 guide described accepting UnionPay cards through an existing card payment integration. For eligible businesses, UnionPay through Apple Pay was limited to the web, including compatible mobile devices and browsers and desktop Safari.

## Key takeaways and detail locators

- The guide listed 37 eligible Stripe account locations for UnionPay through Apple Pay. The full country and region code list appears under Business locations (L15–55).
- Stripe automatically configured UnionPay request capabilities, including `supportsEMV`, for eligible businesses using Checkout, Payment Links, supported Elements or existing deprecated Payment Request Button integrations. This also covered custom checkout interfaces using a Stripe-managed wallet request (L61–68).
- Integrations building their own Apple Pay requests were to include `chinaUnionPay` in `supportedNetworks` for eligible payments. After applying all eligibility and flow restrictions, they were to include `supportsEMV` in `merchantCapabilities` only if `chinaUnionPay` remained in the final network list and omit it otherwise. They were to retain `supports3DS` and any existing credit or debit funding capabilities (L70–76).
- UnionPay through Apple Pay excluded setup-only flows, including collecting a payment method with a `SetupIntent` without a payment (L78–80).
- The guide linked to separate Apple Pay web instructions for prerequisites, domain registration and sandbox testing (L59, L82–84).

## Related

- [[stripe]]
- [[stripe-payment-methods]]

## Raw Sources

- [[raw/stripe-payments-unionpay-2026-11-07|payments/unionpay · 2026-11-07]]

---
title: "Stripe — UnionPay card payments and Apple Pay on the web"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/unionpay"
raw_files:
  - "stripe-payments-unionpay-2026-12-29.md"
  - "stripe-payments-unionpay-2026-11-07.md"
tags: [stripe, payment-methods]
---

## December 29, 2026 · UnionPay

Stripe’s December 29, 2026 guide describes accepting UnionPay cards through an existing card integration. Eligible businesses can also accept UnionPay through Apple Pay in compatible mobile browsers, desktop Safari and iOS apps.

UnionPay through Apple Pay requires a Stripe account in one of 37 listed locations. All integrations exclude card validation, setup-only flows, zero totals including free trial setups, saving for future off-session payments, recurring payments, off-session payments and other merchant-initiated transactions.

- Stripe automatically enables UnionPay for eligible merchants using Checkout, Payment Links, supported Elements, existing deprecated Payment Request Button integrations or a Stripe-managed wallet request in a custom web checkout. For custom web requests, include `chinaUnionPay` and set `supportsEMV` only when that network remains in the final `supportedNetworks` list.
- On iOS, enable `.chinaUnionPay` at SDK startup alongside other additional networks. After all request changes, add `.emv` if `.chinaUnionPay` remains and remove it otherwise. Apply the check to both PaymentSheet and the standalone Apple Pay button if using both. On either platform, enabling EMV without UnionPay might cause Mastercard payments to fail.

November 7, 2026 described web-only Apple Pay support and excluded setup-only flows (L13, L78–80). December 29, 2026 adds iOS instructions, lists broader exclusions for every integration and warns of possible Mastercard failures with EMV enabled without UnionPay (L13, L57–64, L86–88, L90–166). Both captures retain the same 37 account locations and custom web EMV condition (November L15–55, L72–75, December L15–55, L81–84).

Evidence — [[raw/stripe-payments-unionpay-2026-12-29|UnionPay, December 29]] · Business locations L15–55, Limitations L57–64, Integrate on the web L66–88, Integrate on iOS L90–166, Sandbox testing L168–170.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-payments-unionpay-2026-12-29|December 29, 2026 · UnionPay]]

- [[raw/stripe-payments-unionpay-2026-11-07|payments/unionpay · 2026-11-07]]

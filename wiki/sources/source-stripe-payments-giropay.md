---
title: "Stripe — giropay payments (deprecated)"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/giropay"
raw_files:
  - "stripe-payments-giropay-2026-11-07.md"
tags: [stripe, bank-redirects]
---

## Overview

> [!warning] Contradiction
> The legacy Sources guide described accepting giropay, but the giropay payments overview reported that onboarding and transactions ended June 30, 2024. See [[source-stripe-sources-giropay]] for the November 7, 2026 evidence.

The November 7, 2026 giropay overview states that new business onboarding and transactions would no longer be possible after June 30, 2024. It documents the historical payment flow, eligibility and refund rules for this German online banking method.

## Key takeaways and detail locators

- Stripe classified giropay as an authenticated bank debit. Customers followed a redirect and authenticated through online banking using a second factor or PIN, depending on their bank. Payment success or failure was reported immediately (L13–15, L27–33).
- The guide listed customers in Germany, EUR presentment and Stripe accounts in the business locations enumerated at L55–98. It listed Connect support and standard payout timing, with no recurring payments (L19–45).
- The guide marked disputes unsupported and attributed the absence of chargebacks that withdrew funds from the merchant’s Stripe account to mandatory bank authentication (L47–49, L118–120).
- Full and partial refunds were supported up to 180 days after the original payment date (L51–53, L122–124).
- The Dashboard setup instructions and links for Checkout, Elements, Invoicing, Payment Links and manual configuration are historical guidance. They do not establish availability after the stated cutoff (L9–11, L102–116).

## Related

- [[stripe]]
- [[stripe-bank-redirects]]

## Raw Sources

- [[raw/stripe-payments-giropay-2026-11-07|payments/giropay · 2026-11-07]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. They leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-payments-giropay-accept-a-payment-2026-11-07|payments/giropay/accept-a-payment · 2026-11-07]]
  - Stripe-hosted page `?web-or-mobile=web&payment-ui=stripe-hosted` (uncollected)
  - Direct API `?web-or-mobile=web&payment-ui=direct-api` (uncollected)
  - React Native `?web-or-mobile=mobile&payment-ui=react-native` (uncollected)
  - iOS `?web-or-mobile=mobile&payment-ui=ios` (uncollected)
  - Android `?web-or-mobile=mobile&payment-ui=android` (uncollected)

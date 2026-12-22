---
title: "Stripe — 3D Secure authentication"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/3d-secure"
raw_files:
  - "stripe-payments-3d-secure-2026-11-07.md"
tags: [stripe, 3d-secure]
---

## Overview

The November 7, 2026 payments overview describes 3D Secure (3DS) as a protocol that verifies cardholders to reduce fraud risk. It outlines where regulations might require 3DS and distinguishes native checkout authentication, standalone authentication on Stripe and importing external authentication results.

## Key takeaways and detail locators

- **Cardholder verification (L9–11).** When 3DS is activated, the issuing bank might ask the cardholder for a password, a one-time code sent to a mobile device or biometric verification.
- **Regional requirements (L13).** The overview says Strong Customer Authentication under PSD2 in the EEA and similar regulations in the UK, India, Japan and Australia might require 3DS for card payments. It describes 3DS as optional in other regions for reducing fraud.
- **Checkout and exemptions (L15–17).** The overview links to native checkout integration and to guidance on using SCA exemptions and Data Only to reduce friction on eligible transactions.
- **Authentication and payment processing (L19–21).** The standalone guide covers running 3DS on Stripe before processing the payment through a third-party gateway. The import guide covers processing payments on Stripe after 3DS runs elsewhere.
- **Payment analytics (L23).** The overview directs readers to Dashboard analytics to examine how 3DS affects payment success rates.

## Related

- [[stripe]]
- [[stripe-3d-secure]]

## Raw Sources

- [[raw/stripe-payments-3d-secure-2026-11-07|payments/3d-secure · 2026-11-07]]

---
title: "Stripe — d-Barai payments and early access"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/d-barai"
raw_files:
  - "stripe-payments-d-barai-2026-11-07.md"
tags: [stripe, wallets]
---

## Overview

The November 7, 2026 guide describes d-Barai as a digital wallet in Japan and explains how to request early access.

## Key takeaways and detail locators

- Interested applicants submit an email address. Stripe assesses eligibility with the applicant and adds qualifying applicants to the waitlist. The request alone does not establish waitlist enrollment, account approval or payment availability. (L7–L13)
- The registration example sends a `POST` to `https://docs.stripe.com/preview/register` with `Content-Type: application/json`, `Referer: https://docs.stripe.com/payments/d-barai` and the JSON body `{"email": "EMAIL", "preview": "dbarai"}`. (L15–L21)

## Related

- [[stripe]]
- [[stripe-wallets]]

## Raw Sources

- [[raw/stripe-payments-d-barai-2026-11-07|payments/d-barai · 2026-11-07]]

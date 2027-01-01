---
title: "Stripe — Rakuten Pay payments and early access"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/rakuten-pay"
raw_files:
  - "stripe-payments-rakuten-pay-2026-11-07.md"
tags: [stripe, wallets]
---

## Overview

The November 7, 2026 guide described Rakuten Pay as a digital wallet in Japan and explained how to request early access through Stripe’s conditional waitlist.

## Key takeaways and detail locators

- Applicants could submit an email address for more information or early access. Stripe would assess eligibility with each applicant and add qualifying applicants to the waitlist. Neither submission nor waitlist placement guaranteed access. (Lines 11–13)
- The preview registration example sent a POST request to `https://docs.stripe.com/preview/register`. The JSON body used the applicant’s email address for `email` and `rakuten_pay` for `preview`. The example documented registration only and did not establish payment integration or live availability. (Lines 15–21)

## Related

- [[stripe]]
- [[stripe-wallets]]

## Raw Sources

- [[raw/stripe-payments-rakuten-pay-2026-11-07|payments/rakuten-pay · 2026-11-07]]

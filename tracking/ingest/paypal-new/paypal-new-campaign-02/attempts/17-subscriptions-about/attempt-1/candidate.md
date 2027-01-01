---
title: "PayPal developer portal · Subscriptions overview"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/subscriptions/about"
raw_files:
  - "paypal-new/subscriptions/about-2026-12-26.md"
  - "paypal-new/subscriptions/about-2026-07-15.md"
tags: [paypal, subscriptions]
---

## Overview

PayPal Subscriptions lets merchants bill customers at regular intervals. A product represents the goods or service sold. Its plan sets the billing cycle, price and any trial terms (lines 21–28).

- **PayPal Business dashboard** (lines 32–34). Merchants create the product and plan, then copy a ready-made checkout button to their website without writing code.
- **Subscriptions API** (lines 35 and 54). Merchants can manage products, plans and billing from their backend and add a JavaScript SDK button to checkout. When the buyer selects the button and agrees to the plan, the button calls the API to create the subscription. The buyer then sees confirmation.

Lines 37–42 cover pricing, trials, subscriber-initiated plan changes and automatic recovery of failed payments.

## Changes since July 15, 2026

July presented the JavaScript SDK checkout sequence separately from its guidance on choosing an API or dashboard integration (July lines 21–26 and 28–40). December places that sequence alongside the dashboard’s ready-made button instructions and specifies how the plan defines pricing and trial terms (December lines 25–35).

## Related

- Company [[paypal]]
- Topic [[paypal-subscriptions]]

## Raw Sources

- [[raw/paypal-new/subscriptions/about-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/subscriptions/about-2026-07-15|July 15, 2026 comparison snapshot]]

---
title: "Stripe — Build a multi-page checkout"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/checkout/multi-page-checkout"
raw_files:
  - "stripe-payments-checkout-multi-page-checkout-2026-11-07.md"
tags: [stripe, checkout]
---

## Overview

The November 7, 2026 guide describes a preview for persisting Checkout Sessions in custom Elements integrations, allowing customers to enter payment details in one step and confirm payment in another.

## Key takeaways and detail locators

- With Elements and the Checkout Sessions API, `persistSession` saves collected details to the Checkout Session without charging the customer. A later page load retrieves those values, and `confirm` initiates the charge using the previously collected payment method. (L7–9)
- The guide covers both separate page loads and separate views within a single-page application. (L11)
- The preview accepts access requests by email. Submitting a request does not establish that access has been granted. (L13–23)

## Related

- [[stripe]]
- [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-payments-checkout-multi-page-checkout-2026-11-07|payments/checkout/multi-page-checkout · 2026-11-07]]

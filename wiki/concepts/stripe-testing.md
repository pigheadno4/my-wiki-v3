---
title: "Stripe integration testing"
type: concept
category: technology
tags: [stripe, testing, sandboxes]
---

## Overview

Stripe provides test data and simulated payment flows for checking how an integration handles successful payments, errors and edge cases before launch. See [[stripe-sandboxes]] for environment management and [[stripe-automated-testing]] for automated checks.

## Sources

- [[source-stripe-testing]] — General sandbox payment testing guide covering test inputs, authentication, declines, disputes, bank debit mandates and webhook-driven fulfillment.
- [[source-stripe-testing-use-cases]] — Payment QA guide covering sandbox isolation, simulated payment and dispute outcomes, duplicate prevention and server-side Postman testing.
- [[source-stripe-testing-overview]] — Pre-launch testing overview covering sandbox selection, simulated card and non-card payments, and webhook checks.

## Related

- [[stripe-sandboxes]]
- [[stripe-automated-testing]]
- [[stripe]]

## December 2026 documentation

- [[source-stripe-testing#December 29, 2026 · Testing|Testing]] — Stripe sandbox testing guide for simulating payments and disputes and using webhook results to decide when to fulfill delayed payments.

- [[source-stripe-testing-use-cases#December 29, 2026 · Testing use cases|Testing use cases]] — Stripe payment QA guide covering sandbox selection, simulated dispute outcomes and version-specific setup for PaymentIntent requests in Postman.
- [[source-stripe-testing-overview#December 29, 2026 · Test your integration|Test your integration]] — Stripe pre-launch testing overview covering general sandbox selection, legacy test mode access, simulated payments and webhook checks.

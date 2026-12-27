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

---
title: "Stripe Automated Testing Guide"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/automated-testing"
raw_files:
  - "stripe-automated-testing-2026-11-07.md"
tags: [stripe, testing, payments, sandbox, payment-intents]
---

## Overview

The [[stripe|Stripe]] guide captured November 7, 2026 describes [[stripe-automated-testing|automated application testing]] using mock responses. Stripe says security measures in Checkout and Payment Element prevent automated testing of those interfaces, and Stripe APIs are rate limited. A test suite can exercise how the application handles simulated outputs and errors.

## Client and server fixtures

- **Client decline**. Manually confirm a test PaymentIntent in a Stripe UI such as Payment Element using a test card configured to decline. Record the error from `stripe.confirmPayment`, then use that error shape in tests in place of Stripe.js and API calls. The decline details depend on the test card and configured error (raw lines 11–48).
- **Server-side off-session 3DS**. Manually generate a test API response, then mock it in backend tests. The example creates a PaymentIntent with `pm_card_authenticationRequired`, `confirm=true` and `off_session=true`. The guide illustrates `requires_confirmation` with `next_action.type=use_stripe_sdk` for this fixture. Use fixtures for different stages to test application responses such as asking the customer to return on-session to authenticate. Consult the separate lifecycle and authentication guides for the broader status contract (raw lines 50–83).

## CI and sandbox scope

Mocked application tests suit CI. When the goal is to verify Stripe's API response, the guide directs developers to real requests in a Stripe sandbox. It advises running periodic API-response checks infrequently to avoid rate limits (raw lines 85–87).

## Related Pages

- [[stripe-automated-testing]] — Application testing and separate Stripe contract checks.
- [[stripe-payment-intents]] — PaymentIntent lifecycle and status routes.
- [[stripe-3d-secure]] — 3DS authentication and test-case routes.

- [[source-stripe-automated-testing-webhooks]] — Automated testing webhooks.

## Raw Sources

- [[raw/stripe-automated-testing-2026-11-07|Stripe guide captured November 7, 2026]]

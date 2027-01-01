---
title: "Stripe Automated Testing Guide"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/automated-testing"
raw_files:
  - "stripe-automated-testing-2026-12-29.md"
  - "stripe-automated-testing-2026-11-07.md"
tags: [stripe, testing, payments, sandbox, payment-intents]
---

## December 29, 2026 · Automated testing

Developers can use mocked Stripe errors and API responses in CI to test how their application handles payment outcomes. Checkout and Payment Element security measures prevent automated testing of those interfaces, and Stripe APIs are rate limited.

- Manually confirm a test PaymentIntent with a decline test card and record the `stripe.confirmPayment` error. Mock that error in client tests. Its `code` and `decline_code` depend on the card and error type.
- For server tests, mock manually generated API responses. The off-session 3DS example uses `pm_card_authenticationRequired`, `confirm=true` and `off_session=true` and illustrates `requires_confirmation` with `next_action.type=use_stripe_sdk`. To validate Stripe’s own responses, use sandbox API requests and keep periodic checks infrequent to avoid rate limits.

On November 7, 2026, the prose named `error_code`, although the example already showed `code` and `decline_code` (lines 31–37). On December 29, 2026, the prose names both example fields and retains the same card and error dependence (lines 31–37). The mock testing and sandbox guidance stayed the same (both captures, lines 48, 52–83 and 87).

Evidence — [[raw/stripe-automated-testing-2026-12-29|Automated testing, December 29]] · Generating an error object, lines 17–48. Server side testing, lines 52–83. When to use this approach, lines 85–87.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-automated-testing-2026-12-29|December 29, 2026 · Automated testing]]

- [[raw/stripe-automated-testing-2026-11-07|Stripe guide captured November 7, 2026]]

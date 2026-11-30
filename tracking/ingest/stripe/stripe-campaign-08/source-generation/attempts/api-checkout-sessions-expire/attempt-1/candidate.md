---
title: "Stripe API: Expire a Checkout Session"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/checkout/sessions/expire"
raw_files:
  - "stripe-api-checkout-sessions-expire-2026-11-07.md"
tags: [stripe, checkout, checkout-sessions, expiration, api]
---

## Overview

The November 7, 2026 [[stripe]] API reference documents `POST /v1/checkout/sessions/{id}/expire` for manually expiring a Session. It requires the Session's string ID. Only an `open` Session can be expired. After expiration the customer can no longer complete that Session and sees an expiration message when loading it. The call returns the Session on success and an error if it is already expired or otherwise ineligible (raw lines 5–17 and 98–105).

## Example and related flows

The secret-key cURL example uses API version `2026-10-28.endive`. The response illustrates a test-mode hosted payment Session with `status: expired`, `payment_status: unpaid` and `url: null` (raw lines 11–17, 62–73 and 83–96). See [[stripe-checkout#Notable Details|Stripe Checkout]] for scheduled expiration and [[source-stripe-checkout-abandoned-carts|Abandoned cart recovery]] for the separate recovery workflow.

## Raw Sources

- [[raw/stripe-api-checkout-sessions-expire-2026-11-07|Expire a Checkout Session API, 2026-11-07]]

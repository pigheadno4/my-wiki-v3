---
title: "Stripe — Reserve Holds"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-reserves]
canonical_url: "https://docs.stripe.com/api/reserve/hold"
raw_files:
  - "stripe-api-reserve-hold-2026-12-29.md"
  - "stripe-api-reserve-hold-2026-11-07.md"
---

## December 29, 2026 · Reserve Holds

A `ReserveHold` holds part of an account’s funds until release. Stripe or the account’s platform can create a hold directly, and a `ReservePlan` creates holds automatically from incoming `Charges`.

The reference lists create, update, retrieve and list endpoints for `ReserveHold`. The `reserve.hold.created` and `reserve.hold.updated` events correspond to hold creation and updates respectively.

On November 7, 2026, line 33 described a temporary hold on a merchant’s funds without naming the creators. On December 29, 2026, line 33 describes a portion of an account’s funds held until release and distinguishes direct creation by Stripe or the account’s platform from automatic creation by a `ReservePlan` from incoming `Charges`. The endpoint and event lists remain unchanged on lines 7–31 of both captures. The edit clarifies how holds originate without establishing a change in API access.

Evidence — [[raw/stripe-api-reserve-hold-2026-12-29|Reserve Holds, December 29]] · Lines 7–23 cover endpoints, lines 25–31 cover events and line 33 defines the hold and identifies its creators.

## Related

[[stripe]] · [[stripe-reserves]]

## Raw Sources

- [[raw/stripe-api-reserve-hold-2026-12-29|December 29, 2026 · Reserve Holds]]

- [[raw/stripe-api-reserve-hold-2026-11-07|Previous November 7 capture for comparison]]


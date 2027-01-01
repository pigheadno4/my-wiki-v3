---
title: "Stripe — User affinity"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-growth-signals]
canonical_url: "https://docs.stripe.com/signals/growth-signals/user-affinity"
raw_files:
  - "stripe-signals-growth-signals-user-affinity-2026-12-29.md"
---

## December 29, 2026 · User affinity

Stripe’s `user_affinity` pilot estimates how favorably a US-based Link customer views your business’s products and services. Businesses can use the signal to target recommendations, benefits and offers, but cannot tailor prices based on individual characteristics or inferred willingness to pay.

- Request `user_affinity` in `requested_signals` when creating an Account Evaluations API evaluation. Identify the customer by account ID, customer ID or email address.
- Eligible customers receive `standard` for scores from 40 to below 60, `strong` from 60 to below 80 and `very_strong` from 80 through 100. Ineligible customers and those scoring below 40 receive `unknown` with a `null` score.
- Account signals are retrievable for up to 90 days after creation. List requests omit older signals.
- In a sandbox, insert the desired result’s suffix immediately before `@` in the email address. Without a matching suffix, the level is `unknown`.
- The pilot is a Preview Service. Scores are Stripe Output Data subject to your Stripe agreement.

Evidence — [[raw/stripe-signals-growth-signals-user-affinity-2026-12-29|User affinity, December 29]] · December 29, 2026 capture, lines 5–9 for scope, Request an evaluation lines 11–15, Affinity levels lines 17–28, Test in a sandbox lines 30–39 and Permitted uses lines 41–45.

## Related

[[stripe]] · [[stripe-growth-signals]]

## Raw Sources

- [[raw/stripe-signals-growth-signals-user-affinity-2026-12-29|December 29, 2026 · User affinity]]


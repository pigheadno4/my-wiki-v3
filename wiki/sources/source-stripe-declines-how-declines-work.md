---
title: "Stripe — How declines work"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-declines]
canonical_url: "https://docs.stripe.com/declines/how-declines-work"
raw_files:
  - "stripe-declines-how-declines-work-2026-12-29.md"
---

## December 29, 2026 · How declines work

Stripe’s Dashboard and API guide distinguishes issuer declines, Stripe blocks and invalid requests. Inspect `Charge.outcome` when a Charge exists and the API error response when validation fails before Charge creation.

- Stripe shares issuer or payment-provider decline information through Stripe decline codes. Specific issuer explanations can appear as network decline codes.
- Stripe can block later purchases with the same card on your account after an issuer decline with advice against retrying. Ask the customer to use another card or payment method. Every blocked attempt requires a new customer payment attempt.
- If your own Radar rule blocked a legitimate payment, **Add to allow list** overrides your other rules for future attempts matching the list attribute. It does not retry the payment. Contact Stripe if the option is missing.
- Stripe does not obtain issuer authorization for a blocked payment or withdraw funds. For some card types, an issuer authorization can still appear on the customer’s statement. The issuer typically removes it within a few days.
- For users with IC+ pricing, Adaptive Acceptance can block payments to avoid excessive retry penalties or network costs for payments unlikely to be authorized.
- Missing or invalid parameters and operations disallowed in an object’s current state can produce an `invalid_request_error`. Use `code`, `message` and `param` when present to identify the correction.

Evidence — [[raw/stripe-declines-how-declines-work-2026-12-29|How declines work, December 29]] · December 29, 2026 capture, lines 9–17 for Dashboard and API diagnosis and deduplicated acceptance rates, 19–44 for issuer declines, 46–62 for Radar, subsequent same-card blocks and new attempts, 64–94 for blocked outcomes and IC+ Adaptive Acceptance, and 96–122 for invalid requests with and without a Charge.

## Related

[[stripe]] · [[stripe-declines]]

## Raw Sources

- [[raw/stripe-declines-how-declines-work-2026-12-29|December 29, 2026 · How declines work]]


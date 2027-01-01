---
title: "Stripe — The Plan object"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-subscriptions]
canonical_url: "https://docs.stripe.com/api/plans/object"
raw_files:
  - "stripe-api-plans-object-2026-12-29.md"
  - "stripe-api-plans-object-2026-11-07.md"
---

## December 29, 2026 · The Plan object

A Stripe Plan has `livemode=false` in a sandbox, and metered billing uses total usage reported for the period. The December 29, 2026 Plan object reference describes subscription pricing, billing frequency and eligibility for new purchases.

- `active` indicates whether the Plan can be used for new purchases. `usage_type` defaults to `licensed`, which automatically bills the quantity set when adding the Plan to a subscription.
- `amount` and `amount_decimal` are set only for `billing_scheme=per_unit`. Both use the smallest currency unit, with up to 12 decimal places for `amount_decimal`. Currency must be a supported lowercase three-letter ISO code.
- `tiers` requires `billing_scheme=tiered` and must be requested with `expand` to appear in the response. `tiers_mode` supports `volume` and `graduated`. `transform_usage` cannot be combined with `tiers`.
- `trial_period_days` supplies the default trial length when subscribing a customer with `trial_from_plan=true`.

On November 7, 2026, `livemode` was described as true in live mode and false in test mode. On December 29, 2026, the reference explicitly assigns false to every non-live object, including sandbox objects (both captures, lines 72–73). November described metered usage as aggregated from usage records. December describes billing total reported usage for the period and gives meter events sent to the price’s attached meter as an example. Both retain `licensed` as the default (both captures, lines 102–106). The wording establishes neither a mandatory reporting migration nor removal of usage records.

Evidence — [[raw/stripe-api-plans-object-2026-12-29|The Plan object, December 29]] · December 29, 2026, The Plan object, lines 9–30 for the example and Attributes, lines 40–70 for purchase eligibility, amounts, currency and recurrence, 72–79 for environment and meter, and 84–106 for product, tiers, transformations, trial days and usage type.

## Related

[[stripe]] · [[stripe-subscriptions]]

## Raw Sources

- [[raw/stripe-api-plans-object-2026-12-29|December 29, 2026 · The Plan object]]

- [[raw/stripe-api-plans-object-2026-11-07|Previous November 7 capture for comparison]]


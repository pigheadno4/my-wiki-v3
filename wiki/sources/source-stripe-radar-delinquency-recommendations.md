---
title: "Stripe — Delinquency recommendations"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-radar]
canonical_url: "https://docs.stripe.com/radar/delinquency-recommendations"
raw_files:
  - "stripe-radar-delinquency-recommendations-2026-12-29.md"
---

## December 29, 2026 · Delinquency recommendations

Stripe’s December 29, 2026 private-preview guide explains how platforms use the Evaluation Outcomes API to retrieve reserve recommendations for connected accounts, supporting risk signals and financial forecasts when quantifiable. The platform decides whether and how to act. Recommendations never change the account automatically.

- Filter List Evaluation Outcomes by `account_details.account` and `type=delinquency`. Results include history and appear newest first. Set `limit=1` for the latest match. The examples use `2026-12-16.preview`. For the thin `v2.risk.evaluation_outcome.delinquency_ready` event, verify the webhook signature before processing and retrieve the full outcome using `related_object.id`.
- Stripe evaluates accounts daily. After the platform acts, Stripe generally recommends `maintain_current_state` during a cool-off period but may recommend action sooner. Review the latest outcome against the account’s current state. Earlier recommendations and forecasts remain unchanged.
- For controls of type `risk_reserve`, read `risk_reserve.action`. `update_reserve` can set, increase or decrease a reserve. Check the target percentage, rolling release period in days and whether to sweep available funds. `maintain_current_state` leaves any reserve unchanged and adds none if absent. `clear_reserve` releases held funds and cancels future reserves. Both have a null `target`.
- Review active plans and held funds before applying a target. A plan update affects future funds only. Existing holds may need separate adjustment or release. Even a 100% recommendation leaves the platform free to retain the account under its risk policies.
- Stripe weighs delinquency likelihood and exposure alongside account state and expected financial outcomes. Compare projected profitability with baseline profitability by subtracting the baseline from the projection. USD amounts are in cents. The forecast applies only to the recommended configuration and actual results may differ.

Evidence — [[raw/stripe-radar-delinquency-recommendations-2026-12-29|Delinquency recommendations, December 29]] · December 29, 2026, lines 7–23 for access, platform discretion and point-in-time outcomes, 25–29 for evaluation timing, 31–54 for retrieval and thin events, 56–77 for actions and targets, 79–93 for existing holds, full reserves and clearing, 95–104 for supporting signals and 106–115 for financial forecasts.

## Related

[[stripe]] · [[stripe-radar]]

## Raw Sources

- [[raw/stripe-radar-delinquency-recommendations-2026-12-29|December 29, 2026 · Delinquency recommendations]]


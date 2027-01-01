---
title: "Stripe — Free Trial Abuse Prevention"
type: source
date_ingested: 2026-05-10
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/free-trial-abuse"
raw_files:
  - "stripe-radar-free-trial-abuse-2026-12-29.md"
  - "stripe-radar-free-trial-abuse-2026-11-07.md"
  - "stripe-radar-free-trial-abuse-2026.md"
tags: [stripe, radar, free-trial, abuse, subscriptions, risk-controls, checkout, sigma]
---

## December 29, 2026 · Free trial abuse prevention

Stripe Radar blocks high-risk free trial starts before customers gain product access when it predicts they are unlikely to pay at trial end. The integration must identify which payment method collections represent free trials.

- Stripe recommends Checkout Sessions in `subscription` mode for automatic detection without code changes. Checkout Sessions can identify trials created with `subscription_data.trial_period_days`, `subscription_data.trial_end` or 100% off trial coupons.
- The `Subscriptions API` requires a one-time code change following Stripe’s separate integration guide before proceeding. With the `Setup Intents API` or `Payment Intents API`, use `radar_options.is_free_trial` to identify trial starts.
- After updating the integration, enable **Radar on payment methods saved for future use** in Radar Settings, then **Free trial abuse** in Risk controls. You can review backtesting data for recent trial starts before enabling the control.

On November 7, 2026, Stripe directed users of other integrations, including the `Setup Intents API` and `Payment Intents API`, to contact Stripe for help adding metadata (L33). On December 29, 2026, Stripe instead specified `radar_options.is_free_trial` for those two APIs (L33). Checkout Sessions detection, the `Subscriptions API` prerequisite, Dashboard activation order and monitoring queries stayed the same (both captures L23–31, L35–65).

Evidence — [[raw/stripe-radar-free-trial-abuse-2026-12-29|Free trial abuse prevention, December 29]] · December 29, 2026, L21–33 for integration choices, L35–41 for Dashboard activation and backtesting, and L43–65 for blocked trials and Stripe Sigma queries using `rule_decisions` with `block_if_high_free_trial_abuse_risk`.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · radar/free-trial-abuse

The November 7, 2026 Radar guide described how to identify subscription trial starts and block high-risk trials before customers gain product access. It distinguished integration prerequisites and documented two ordered Dashboard activation steps.

- Stripe recommended Checkout Sessions in `subscription` mode for automatic detection without code changes. The guide scoped detection using `subscription_data.trial_period_days`, `subscription_data.trial_end` or 100% off trial coupons to Checkout Sessions (L17–29).
- The Subscriptions API required a one-time code change before proceeding. The guide directed merchants to complete a separate [integration guide](https://support.stripe.com/questions/enabling-the-radar-free-trial-abuse-integration) without specifying the change. For other paths, including the Setup Intents and Payment Intents APIs, Stripe offered help adding trial detection metadata at `trial-abuse-prevention@stripe.com` (L31–33).
- After updating the integration, merchants first enabled **Radar on payment methods saved for future use** in Radar Settings, then enabled **Free trial abuse** in Risk controls. They could review backtesting results for recent trial starts before enabling the control (L35–41).
- Merchants could review blocked trials in Risk controls. The Sigma example filtered `rule_decisions` by `rule_id = 'block_if_high_free_trial_abuse_risk'`. A second query joined `rule_decisions.setup_intent_id` to `setup_intents.id` and counted distinct SetupIntent IDs and customer IDs separately (L43–65).

> [!warning] Contradiction
> The May guide described automatic detection using trial fields or coupons without Checkout Sessions and grouped the Subscriptions API with integrations needing metadata assistance. The November guide scoped those detection examples to Checkout Sessions and gave the Subscriptions API a separate code-change prerequisite (L25–33).

- [[stripe]]

## Summary

Radar risk control that blocks high-risk free trial starts before customers gain product access. Predicts whether subscription payment will fail when trial ends.

## Common Abuse Patterns

- Prepaid or virtual cards
- Same card used across multiple accounts for repeated free trials

## How It Works

Radar evaluates payment method at trial start and predicts if subscription payment will fail when trial ends. If high risk → trial blocked before access granted.

## Setup

**Recommended (zero code changes)**:
- Checkout Sessions in `subscription` mode

**Also auto-detected**:
- `subscription_data.trial_period_days` or `trial_end` on Checkout Session
- 100% off coupons for trials

**Manual setup needed** (contact Stripe):
- SetupIntents API, PaymentIntents API, Subscriptions API — requires adding metadata

**Enable**: Dashboard → Risk controls → Free trial abuse. Backtesting data available before enabling.

## Monitoring

Dashboard → Risk controls page (blocked trial starts).

Sigma query:
```sql
SELECT * FROM rule_decisions
WHERE rule_id = 'block_if_high_free_trial_abuse_risk'
```

## Related Pages

- [[stripe-radar]] — concept page (updated with free trial abuse control)
- [[source-stripe-radar-how-it-works]] — Radar overview

## Raw Sources

- [[raw/stripe-radar-free-trial-abuse-2026-12-29|December 29, 2026 · Free trial abuse prevention]]

- [[raw/stripe-radar-free-trial-abuse-2026-11-07|radar/free-trial-abuse · 2026-11-07]]

- [[stripe-radar-free-trial-abuse-2026]] — verbatim free trial abuse prevention guide

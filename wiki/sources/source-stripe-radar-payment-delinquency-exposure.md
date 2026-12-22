---
title: "Stripe — Radar payment delinquency exposure"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/payment-delinquency-exposure"
raw_files:
  - "stripe-radar-payment-delinquency-exposure-2026-11-07.md"
tags: [stripe, radar]
---

## Overview

The November 7, 2026 early-access guide described how Radar estimated the dollar amount a platform could lose through disputes and refunds if a connected account became delinquent. The estimate measured conditional loss, not the likelihood of delinquency.

## Key takeaways and detail locators

- The guide invited users to request early access by email and linked the [Account Signals API](https://docs.stripe.com/api/v2/signals/account-signals.md?api-version=2026-07-29.preview) with `api-version=2026-07-29.preview` for retrieval (lines 11–25).
- Stripe calculated `exposure_amount` by multiplying gross exposure by loss given default. The response provided the calculation components in `additional_details` (lines 27–33).
- `additional_details.gross_exposure_amount` represented trailing payment volume still at risk of dispute or refund. Stripe weighted that volume using each business’s historical distribution of times between charges and disputes. `additional_details.predicted_dispute_window_in_days` estimated the interval from a charge to a potential dispute (lines 35–47).
- `additional_details.loss_given_default_in_percentages` ranged from 0% to 100% and represented the share of gross exposure expected to become an actual dispute or refund loss in the event of delinquency (lines 49–53).
- The guide identified `v2.signals.account_signal.payment_delinquency_exposure_ready` as the webhook notification for an evaluated exposure signal and linked to separate Radar guidance on connected-account actions (lines 55–61).

## Related

- [[stripe]]
- [[stripe-radar]]

## Raw Sources

- [[raw/stripe-radar-payment-delinquency-exposure-2026-11-07|radar/payment-delinquency-exposure · 2026-11-07]]

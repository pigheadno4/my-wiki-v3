---
title: "Stripe — Radar payment delinquency exposure"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/payment-delinquency-exposure"
raw_files:
  - "stripe-radar-payment-delinquency-exposure-2026-12-29.md"
  - "stripe-radar-payment-delinquency-exposure-2026-11-07.md"
tags: [stripe, radar]
---

## December 29, 2026 · Payment delinquency exposure

Stripe Radar estimates the amount at risk from disputes and refunds if a connected account becomes delinquent. The December 29, 2026 early-access guide explains how to retrieve, interpret and test that estimate.

- Request early access by email. To get the latest signal, list signals for the connected account with `type` set to `["payment_delinquency_exposure"]`. The default is one most recent signal per requested type.
- Verify webhook signatures before processing `v2.signals.account_signal.payment_delinquency_exposure_ready`. Its `data` is always `{}`. Retrieve the signal using `related_object.id`. The retrieval and list examples use `Stripe-Version: 2026-12-16.preview`.
- In a sandbox only, append `_payment_delinquency_exposure:high` or `_payment_delinquency_exposure:low` to the connected account’s `business_profile.name` to generate a signal and webhook. Only one suffix can be active per account. `exposure_amount` returns an amount in minor units rather than a category.

November 7, 2026 linked to `api-version=2026-07-29.preview` and named the webhook without explaining how to retrieve its signal (lines 23–25, 55–57). December 29, 2026 links to `api-version=preview` and adds a response example, minor-unit guidance, thin-event retrieval, latest-signal filtering and sandbox tests (lines 23–67, 97–202). Both captures retain the early-access request, gross exposure × loss given default calculation and guidance on Radar actions (November lines 11–21, 27–53, 59–61 and December lines 11–21, 69–95, 204–206).

The earlier November 2026 wiki overview attributed the potential loss to the platform. Neither the November 7 nor the December 29, 2026 capture specifies who bears the loss (lines 7–9 in both).

Evidence — [[raw/stripe-radar-payment-delinquency-exposure-2026-12-29|Payment delinquency exposure, December 29]] · December 29, 2026 lines 58–67 cover response fields and units, 69–95 the calculation, 97–107 webhook retrieval, 136–146 listing and 181–202 sandbox triggers and limits.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-radar-payment-delinquency-exposure-2026-12-29|December 29, 2026 · Payment delinquency exposure]]

- [[raw/stripe-radar-payment-delinquency-exposure-2026-11-07|radar/payment-delinquency-exposure · 2026-11-07]]

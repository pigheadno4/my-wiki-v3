---
title: "Stripe — Radar Risk Evaluations"
type: source
date_ingested: 2026-05-10
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/transaction-risk-prevention"
raw_files:
  - "stripe-radar-transaction-risk-prevention-2026-11-07.md"
  - "stripe-radar-risk-evaluation-2026.md"
tags: [stripe, radar, risk-score, risk-level, fraud-detection, outcome, charge, paymentintent, setupintent]
date_updated: 2026-12-21
---

## November 2026 · radar/transaction-risk-prevention

The November 7, 2026 guide described how Radar evaluated payment fraud risk, reported outcomes through the Dashboard and Charge API, and used merchant feedback. Merchants remained responsible for payments they accepted, including those later disputed or found fraudulent.

- Radar’s adaptive models used transaction and network data to assess fraud in real time. Risk settings and controls for fraudulent disputes and early fraud warnings used separate specialized models to balance authorization and fraud prevention (lines 9–13).
- The rule matrix covered Charges, PaymentIntents and SetupIntents. Card users could enable SetupIntent screening in Radar settings. For recurring Stripe Billing subscriptions, the guide described model scoring only on the initial payment and rule evaluation on every payment (lines 17–36).
- Where available, scores ranged from 0–99. Default thresholds were 65 for elevated risk and 75 for high risk. The Charge examples limited `risk_score` to certain plans without identifying them or mapping them to May’s Radar for Fraud Teams label (lines 40, 69, 92, 113).
- The guide described high-risk payments as blocked by default and elevated-risk payments as allowed by default. Review depended on plan support. Adding a legitimate blocked payment to the allow list prevented future Radar blocks for that payment method or email without retrying the payment (lines 56–97).
- `not_assessed` covered non-card methods other than ACH and SEPA Direct Debit, card payments predating public risk levels, and businesses opting out of fraud risk assessment. `unknown` indicated an evaluation error. The separate API integration opt-out required contacting support (lines 119–157, 205).
- Merchants could report fraud during a Dashboard refund or create an API refund with `reason` set to `fraudulent`, which added the associated email and card fingerprint to the default block lists. For a charge already refunded without that reason, the Ruby example updated the Charge’s `fraud_details.user_report` to `fraudulent`. It cautioned against putting keys in code (lines 165–201).
- Stripe said it modified reported scores for a small subset of payments to measure model performance and gather development data, including monitoring false positives and recall (line 203).

> [!warning] Contradiction
> The earlier summary treated review and authorization examples as default outcomes. November made elevated-risk review plan-dependent and illustrated `manual_review` for one charge. Its `authorized` examples for `normal`, `not_assessed` and `unknown` did not guarantee authorization. Financial institutions could still decline payments, and normal-risk payments could still prove fraudulent (lines 54, 82–117, 129–157).

- [[stripe]]

## Summary

Complete reference for Radar risk levels, score thresholds, `Charge.outcome` API fields, Radar object support matrix, and feedback mechanism.

## Risk Score Thresholds (Radar for Fraud Teams)

Score range: 0–99. Default thresholds:
- ≥75 → high risk
- ≥65 → elevated risk
- <65 → normal risk

## Risk Levels and `Charge.outcome` Fields

| Level | `risk_level` | Default behavior | `outcome.type` | Example score |
| --- | --- | --- | --- | --- |
| High | `highest` | **Blocked** by default | `blocked` | 92 |
| Elevated | `elevated` | Allowed; auto-reviewed (Fraud Teams) | `manual_review` | 68 |
| Normal | `normal` | Allowed | `authorized` | 23 |
| Not evaluated | `not_assessed` | Allowed | `authorized` | — |
| Unknown | `unknown` | Allowed (error state) | `authorized` | — |

`risk_score` field available only with Radar for Fraud Teams.

`not_assessed` applies to: non-card/ACH/SEPA payments, pre-risk-level card payments, opted-out businesses.

## Radar API Object Support

| Object | 3DS | Allow/Block | Review |
| --- | --- | --- | --- |
| Charge | ✗ | ✓ | ✓ |
| PaymentIntent | ✓ | ✓ | ✓ |
| SetupIntent | ✓ | ✓ | ✗ |

Enable Radar for SetupIntents: Dashboard → Radar settings.

## Stripe Billing

Radar only **scores** the first payment of a recurring subscription; evaluates rules for all payments.

## Network Coverage

- 92% chance Stripe has seen the card before
- 82% chance Stripe has seen the SEPA account
- 71% chance Stripe has seen the ACH account

## Feedback to Improve Model

Report fraudulent payments: refund with `reason: 'fraudulent'` (API) or select Fraudulent in Dashboard. Adds email + card fingerprint to block lists. AI model learns from this feedback.

## Allow List

If a high-risk payment is legitimate: Dashboard → payment → **Add to allow list**. Does not retry payment. Prevents future blocks for that payment method or email.

## Related Pages

- [[stripe-radar]] — concept page (updated with risk levels + score thresholds)
- [[stripe-declines]] — `Charge.outcome` object for decline types
- [[source-stripe-radar-how-it-works]] — Radar overview

## Raw Sources

- [[raw/stripe-radar-transaction-risk-prevention-2026-11-07|radar/transaction-risk-prevention · 2026-11-07]]

- [[stripe-radar-risk-evaluation-2026]] — verbatim Radar risk evaluations reference

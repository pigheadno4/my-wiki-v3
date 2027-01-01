---
title: "Stripe Issuing — Radar controls and authorization signals"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/controls/radar"
raw_files:
  - "stripe-issuing-controls-radar-2026-12-29.md"
  - "stripe-issuing-controls-radar-2026-11-07.md"
tags: [stripe, issuing, radar, fraud-controls, authorizations]
---

## December 29, 2026 · Radar

Stripe recommends using Radar’s `risk_level` to decide which Issuing authorizations to block or challenge. For new users with little history, Stripe recommends starting with `highest`, which it recalibrates to the portfolio’s fraud rates each time it retrains the model.

- Backtest signals against transactions disputed as `fraudulent`. Stripe recommends a representative sample from the last 6 months excluding the last 60 days, since disputes can take weeks to arrive (lines 30–42).
- For custom models, Stripe recommends combining the numerical `score` with other signals. Action rates for specific traffic can shift after model upgrades, and `risk_level` reduces most of that variation (lines 104–113).

November 7, 2026 recommended starting fraud-score cutoffs above 75, 50 or 25 depending on approval and fraud priorities, and described a score of 50 as representing the same risk a year later (lines 30–42, 120–123). December 29, 2026 recommends portfolio-calibrated `risk_level` over fixed cutoffs and qualifies score stability as a best effort in aggregate (lines 30–32, 110–113). The backtest example changed from `high` to `highest`, while the sampling guidance stayed the same (November lines 46–50, December lines 36–40).

Evidence — [[raw/stripe-issuing-controls-radar-2026-12-29|Radar, December 29]] · Use signals for your authorization logic, lines 28–42, and Fraud risk assessment, lines 104–113

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] guide covers Radar controls for Issuing. It describes a fee per evaluated authorization, Dashboard enablement and disablement for US accounts, and a Stripe Support access request for other accounts (raw lines 9–26). See [[stripe-issuing#Authorizations and transactions]] for the decision and readback flow and [[source-stripe-radar-issuing#Related Pages|the separate Radar for Issuing evaluation reference]] for its IssuingAuthorizationEvaluation context.

## Evaluation, rules, and verification

- The guide recommends testing fraud signals against historical fraudulent disputes, using representative samples and allowing time for disputes to arrive. It gives illustrative trade-offs between approval and fraud prevention, and uses a sandbox to simulate signal inputs. Its suggested thresholds are portfolio starting points (raw lines 28–52).
- No-code [[source-stripe-issuing-controls-authorization-rules|Issuing authorization rules]] can block or attempt an SMS challenge before the webhook, and offer historical backtests and effectiveness metrics. Disabling Radar saves existing rules as disabled, removes access to the Rules tab, and removes fraud signals from authorizations (raw lines 73–83, 275–285).
- The [[source-stripe-issuing-controls-fraud-challenges|fraud challenge flow]] starts with a decline and an attempted SMS, followed by a separate authorization if a cardholder successfully verifies and retries. This Radar guide describes successful verification within 60 minutes as allow-listing the business on that card for seven days for fraud-related declines. That is the dated guide’s card-and-business scope. Other authorization controls retain their own rules (raw lines 58–101).

## Signals and dated schema routes

- Fraud assessment reports Stripe's estimated fraud risk. Merchant dispute risk describes historical disputes for the acquiring merchant across Stripe Issuing activity. Card testing risk assesses suspected testing and includes separate invalid-account and invalid-credential decline-rate inputs. Fraud disputability estimates whether an authorization can be disputed under network rules and has its own categorical output (raw lines 103–252).
- This product guide uses `risk_level` and `fraud_score` in its threshold and history discussion, and also labels fields `level` and `score` in the fraud-assessment section. The separate [[source-stripe-api-issuing-authorizations-object#November 2025 Clover Issuing fraud risk assessments|November 2025 Clover schema]] scopes the documented field migration to the versioned Radar context. The guide’s merchant example uses `high`, while [[source-stripe-api-issuing-authorizations-object#September 2025 Clover Issuing authorization risk levels|September 2025 Clover readback]] records different replacements for legacy `high` in merchant-dispute and card-testing fields. Treat the guide’s webhook availability and examples as product guidance, with exact availability and field names scoped to the applicable reference (guide raw lines 40–50, 114–123 and 135–229).

## Compromised card warnings

The guide describes updating the Card’s fraud warning when Stripe suspects compromise. Its `started_at` represents the risk event and a later event can update the warning. Stripe recommends contacting the cardholder, canceling and reissuing a suspected compromised card. See [[source-stripe-api-issuing-cards-object#November 2025 Clover Issuing fraud warnings|the separate Card warning reference]] for dated event and field scope (guide raw lines 254–273).

## Raw Sources

- [[raw/stripe-issuing-controls-radar-2026-12-29|December 29, 2026 · Radar]]

- [[raw/stripe-issuing-controls-radar-2026-11-07|November 7, 2026 capture]]

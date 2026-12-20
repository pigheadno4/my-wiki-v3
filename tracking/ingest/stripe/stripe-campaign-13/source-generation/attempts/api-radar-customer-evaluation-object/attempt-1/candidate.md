---
title: "Stripe — Multi-Account and Account Sharing Abuse Evaluation"
type: source
date_ingested: 2026-05-10
date_updated: 2026-12-01
original_format: webpage
raw_files:
  - "stripe-api-radar-customer-evaluation-object-2026-11-07.md"
  - "stripe-radar-customer-evaluation-2026.md"
tags: [stripe, radar, customer-evaluation, multi-accounting, account-sharing, fraud, registration, login, upfunnel]
---

## Summary

Customer Evaluation API provides upfunnel fraud signals at registration and login — before any payment is collected. Detects multi-accounting and account sharing abuse.

## Two Abuse Signals

| Signal | Event type | Detects |
| --- | --- | --- |
| `multi_accounting` | `registration` | Same actor registering multiple accounts |
| `account_sharing` | `login` | Same account used from multiple locations simultaneously |

## Score and Risk Level

Score 0–100. Risk levels same as payment evaluation:

| Risk level | Score | Action |
| --- | --- | --- |
| `highest` | 75–100 | Block or require additional verification |
| `elevated` | 65–74 | Apply friction or review |
| `normal` | 0–64 | No additional action |

## API Flow

1. Client: `stripe.createRadarSession()` → get Radar Session token
2. Server: `POST /v1/radar/customer_evaluations` with `event_type`, `customer`, `radar_session`
3. Stripe returns signal + score + risk_level
4. Report outcome: `POST .../report` with `registration_success|failed` or `login_success|failed`
5. At payment time: use **same Customer ID** (required to connect registration/login/payment history)

**Preview API**: requires `Stripe-Version: 2026-03-04.preview` header.

## Critical Constraint

The `customer` parameter at payment time must match the Customer ID used in `CustomerEvaluation`. This connects all signals across the customer lifecycle.

## November 2026 Customer Evaluation object

The [2026-11-07 object reference](https://docs.stripe.com/api/radar/customer-evaluation/object) defines `radar.customer_evaluation` with `event_type` of `login` or `registration`. The `customer` association, reported `events`, evaluated `signals`, and reported outcome `status` are nullable. The documented outcome values are `allowed`, `restricted`, and `blocked`. That reported outcome is separate from the risk signal (lines 28–61).

The object illustration shows a live-mode registration with `events: null`, a `multi_accounting` score of 50.1, and `risk_level: null`. It does not give a rule for when a risk level appears. The qualitative bands and preview request workflow above come from the separate May guide (Object raw lines 9–26, May raw lines 21–39 and 80–88).

## Related Pages

- [[stripe-radar]] — concept page (updated with Customer Evaluation API)
- [[source-stripe-radar-sessions]] — Radar Sessions (prerequisite for Customer Evaluation)

## Raw Sources

- [[raw/stripe-api-radar-customer-evaluation-object-2026-11-07|November Customer Evaluation object, 2026-11-07]]
- [[stripe-radar-customer-evaluation-2026]] — verbatim Customer Evaluation API guide

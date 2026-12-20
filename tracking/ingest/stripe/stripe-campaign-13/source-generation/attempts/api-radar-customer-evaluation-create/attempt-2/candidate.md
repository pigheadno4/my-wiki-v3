---
title: "Stripe — Multi-Account and Account Sharing Abuse Evaluation"
type: source
date_ingested: 2026-05-10
date_updated: 2026-12-01
original_format: webpage
raw_files:
  - "stripe-api-radar-customer-evaluation-create-2026-11-07.md"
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

The May guide defines the qualitative risk bands below (May lines 80–88). Both November Create examples show `risk_level: null` alongside a numerical score and leave the conditions for a populated level unresolved (November lines 38–41 and 76–79).

Score 0–100. Risk levels same as payment evaluation:

| Risk level | Score | Action |
| --- | --- | --- |
| `highest` | 75–100 | Block or require additional verification |
| `elevated` | 65–74 | Apply friction or review |
| `normal` | 0–64 | No additional action |

## API Flow

The following workflow is from the May 2026 preview guide. In its server request, `customer` and `radar_session` are nested in separate `evaluation_context` entries (May lines 45–68).

1. Client: `stripe.createRadarSession()` → get Radar Session token
2. Server: `POST /v1/radar/customer_evaluations` with `event_type`, `customer`, `radar_session`
3. Stripe returns signal + score + risk_level
4. Report outcome: `POST .../report` with `registration_success|failed` or `login_success|failed`
5. At payment time: use **same Customer ID** (required to connect registration/login/payment history)

**Preview API**: requires `Stripe-Version: 2026-03-04.preview` header.

### November 2026 Create Customer Evaluation API

The [2026-11-07 Create reference](https://docs.stripe.com/api/radar/customer-evaluation/create) documents `POST /v1/radar/customer_evaluations`. It requires `event_type` (`registration` or `login`) and an `evaluation_context` array. Success returns a `CustomerEvaluation` object (lines 85–98).

In the `2026-10-28.endive` examples, the Radar Session ID is nested under the `client_details` entry, and the Customer ID is nested under the separate `customer_details` entry. The preceding May guide’s preview requests also nest those IDs under `evaluation_context` (May lines 45–68). The November examples show `multi_accounting` on registration and `account_sharing` on login. Both responses show `livemode: true` and a null `risk_level` alongside a numerical score (lines 15–45 and 53–83).

The `2026-03-04.preview` header above describes the May guide’s examples. The November header is part of its example requests and leaves account eligibility and general availability unresolved.

## Critical Constraint

The `customer` parameter at payment time must match the Customer ID used in `CustomerEvaluation`. This connects all signals across the customer lifecycle.

## Related Pages

- [[stripe-radar]] — concept page (updated with Customer Evaluation API)
- [[source-stripe-radar-sessions]] — Radar Sessions (prerequisite for Customer Evaluation)

## Raw Sources

- [[raw/stripe-api-radar-customer-evaluation-create-2026-11-07|November Create a customer evaluation API, 2026-11-07]]
- [[stripe-radar-customer-evaluation-2026]] — verbatim Customer Evaluation API guide

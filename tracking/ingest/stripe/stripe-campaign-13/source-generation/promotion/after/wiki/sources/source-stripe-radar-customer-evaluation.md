---
title: "Stripe — Multi-Account and Account Sharing Abuse Evaluation"
type: source
date_ingested: 2026-05-10
date_updated: 2026-12-01
original_format: webpage
raw_files:
  - "stripe-api-radar-customer-evaluation-create-2026-11-07.md"
  - "stripe-api-radar-customer-evaluation-object-2026-11-07.md"
  - "stripe-api-radar-customer-evaluation-report-2026-11-07.md"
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

- [[raw/stripe-api-radar-customer-evaluation-2026-11-07]] — Customer Evaluation API family, create, report, and related object routes.

### November 2026 Create Customer Evaluation API

The [2026-11-07 Create reference](https://docs.stripe.com/api/radar/customer-evaluation/create) documents `POST /v1/radar/customer_evaluations`. It requires `event_type` (`registration` or `login`) and an `evaluation_context` array. Success returns a `CustomerEvaluation` object (lines 85–98).

In the `2026-10-28.endive` examples, the Radar Session ID is nested under the `client_details` entry, and the Customer ID is nested under the separate `customer_details` entry. The preceding May guide’s preview requests also nest those IDs under `evaluation_context` (May lines 45–68). The November examples show `multi_accounting` on registration and `account_sharing` on login. Both responses show `livemode: true` and a null `risk_level` alongside a numerical score (lines 15–45 and 53–83).

The `2026-03-04.preview` header above describes the May guide’s examples. The November header is part of its example requests and leaves account eligibility and general availability unresolved.

### November 2026 Report a Customer Evaluation event API

The [2026-11-07 Report reference](https://docs.stripe.com/api/radar/customer-evaluation/report) documents `POST /v1/radar/customer_evaluations/{id}/report` with a required evaluation ID. Optional `status` reports an outcome of `allowed`, `restricted`, or `blocked`. Optional `type` reports a `login_failed`, `login_success`, `registration_failed`, or `registration_success` event. The optional `customer` field attaches a Customer to an entity-less registration evaluation (lines 40–70).

The parameter list includes event-data objects for `login_failed`, `registration_failed`, and `registration_success`. It lists `login_success` as a `type` enum but shows no separate event-data parameter for it. The reference leaves combination requirements unstated (lines 48–70).

The `2026-10-28.endive` illustration submits `status=allowed` alone and shows a live-mode registration evaluation with `status: allowed`, `events: null`, and a separate risk signal. Successful reporting returns the evaluation object. The preceding May preview example instead sends `type=registration_success` with its `2026-03-04.preview` header (November lines 11–38 and 72–74, May lines 90–108).

## Critical Constraint

The May 2026 preview guide documents the following Customer linkage at payment time (May raw lines 110–112).

The `customer` parameter at payment time must match the Customer ID used in `CustomerEvaluation`. This connects all signals across the customer lifecycle.

## November 2026 Customer Evaluation object

The [2026-11-07 object reference](https://docs.stripe.com/api/radar/customer-evaluation/object) defines `radar.customer_evaluation` with `event_type` of `login` or `registration`. The `customer` association, reported `events`, evaluated `signals`, and reported outcome `status` are nullable. The documented outcome values are `allowed`, `restricted`, and `blocked`. That reported outcome is separate from the risk signal (lines 28–61).

The object illustration shows a live-mode registration with `events: null`, a `multi_accounting` score of 50.1, and `risk_level: null`. It does not give a rule for when a risk level appears. The qualitative bands and preview request workflow above come from the separate May guide (Object raw lines 9–26, May raw lines 21–39 and 80–88).

## Related Pages

- [[stripe-radar]] — concept page (updated with Customer Evaluation API)
- [[source-stripe-radar-sessions]] — Radar Sessions (prerequisite for Customer Evaluation)

## Raw Sources

- [[raw/stripe-api-radar-customer-evaluation-create-2026-11-07|November Create a customer evaluation API, 2026-11-07]]
- [[raw/stripe-api-radar-customer-evaluation-object-2026-11-07|November Customer Evaluation object, 2026-11-07]]
- [[raw/stripe-api-radar-customer-evaluation-report-2026-11-07|November Report a Customer Evaluation event API, 2026-11-07]]
- [[stripe-radar-customer-evaluation-2026]] — verbatim Customer Evaluation API guide

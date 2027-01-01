---
title: "Stripe — Multi-Account and Account Sharing Abuse Evaluation"
type: source
date_ingested: 2026-05-10
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/customer-account-evaluations"
raw_files:
  - "stripe-radar-customer-account-evaluations-2026-12-29.md"
  - "stripe-radar-customer-account-evaluations-2026-11-07.md"
  - "stripe-api-radar-customer-evaluation-create-2026-11-07.md"
  - "stripe-api-radar-customer-evaluation-object-2026-11-07.md"
  - "stripe-api-radar-customer-evaluation-report-2026-11-07.md"
  - "stripe-radar-customer-evaluation-2026.md"
tags: [stripe, radar, customer-evaluation, multi-accounting, account-sharing, fraud, registration, login, upfunnel]
---

## December 29, 2026 · Customer account evaluations

Stripe’s v2 Account Evaluations API returns registration and login risk estimates synchronously before payment collection. The business combines these estimates with its own rules to allow, restrict or block an attempt, then reports its decision.

- The December 29 guide documents sandbox use on any Radar plan and live use with Radar Pro or a Radar Pro trial. Create a short-lived Radar Session with Radar.js on the web or Stripe’s iOS or Android SDK in native apps. Send its ID to the server for the attempt. If creation fails or times out, `client_details.data.ip` can substitute for `client_details.radar_session` with less device information. Correct the issue and retry session creation (lines 11, 57–69, 223–255).
- In the `2026-12-16.preview` examples, the server posts to `/v2/signals/account_evaluations`. Use `account_details.customer` for a v1 Customer or `account_details.account` for a customer-configured v2 Account. Reuse the ID for subsequent activity and in a PaymentIntent’s `customer` or `customer_account`, respectively. Email-only registration requires `account_details.data.contact_email` and the current attempt with `client_details`. Login sharing evaluations require an object ID (lines 65–75, 148–150, 276–282, 380–382).
- Save the evaluation ID for the matching `registration_decision` or `login_decision` activity. With `account_details`, omitting `account_evaluation` records the decision without linking it to the evaluation. Retrieval lasts up to 180 days from evaluation creation. Separately, the guide documents Sigma tables for v2 requests referencing a v1 Customer, with about a day’s delay and 180 days of retention. The two listed v1 preview endpoints do not populate them (lines 312–368, 420–430).

November 7, 2026 documented retrieval for up to 90 days, Stripe.js session capture and an entityless request containing a registration or login attempt. Its `2026-10-28.preview` examples used a Customer ID (lines 15, 57–59, 101–157, 178–184). December 29, 2026 documents up to 180 days from evaluation creation, Radar.js and native SDKs, and `2026-12-16.preview` examples for both customer representations. It explicitly limits email-only evaluation to registration multi-accounting and requires an identified customer for login sharing (lines 57–69, 73–127, 148–202, 276–282, 366–368). Both captures return the two scores synchronously and leave access decisions to the business (November lines 48–52, 157–176 and December lines 15–17, 257–274).

Evidence — [[raw/stripe-radar-customer-account-evaluations-2026-12-29|Customer account evaluations, December 29]] · December 29, 2026 lines 57–75 and 223–282 cover session capture, fallback and signal eligibility. Lines 312–388 cover decision linkage, retrieval, testing, payments and Better Auth. Lines 390–430 cover Dashboard interpretation and Sigma scope.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · radar/customer-account-evaluations

The November 7, 2026 guide described using the v2 Signals API to assess registration and login abuse before collecting payment information. It documented sandbox access on any Radar plan, live use with Radar Pro or a Radar Pro trial, and retrieval for up to 90 days after creation (lines 7–18). Its `2026-10-28.preview` AccountEvaluation examples do not establish equivalence with or replacement of the separate `2026-10-28.endive` Customer Evaluation Create examples.

- The guide instructed the client to capture device metadata with Stripe.js and send the Radar Session token to the server shortly before evaluation. If session creation failed or timed out, the server could supply the user’s IP in `client_details.data` instead of `client_details.radar_session`, optionally adding `user_agent` and `referrer`. Stripe described IP-only scores as less accurate (lines 57–93).
- The server examples posted to `/v2/signals/account_evaluations` with `account_details.customer`, `requested_signals` and the attempt in `account_activity_details`. Registration requested `user_multi_accounting` and login requested `user_account_sharing` using the same Customer ID. These two signals returned scores synchronously in `evaluated_signals` with an empty `pending_signals` array, so the business could act without polling or waiting for a webhook (lines 95–166).
- The guide paired scores of 0–64 with `normal`, 65–74 with `elevated` and 75–100 with `highest`. The business decided whether to allow access, add friction or block. The guide listed Customer email fixtures for sandbox testing (lines 48–52, 168–176 and 246–254).
- If a Customer or Account could not be created at registration, the guide allowed `account_details.data.contact_email` in place of the object ID. An entityless request had to include the current attempt and `client_details` because Stripe could not look up prior activity. The guide required payments to reuse the Customer ID supplied for evaluation but left payment linkage after an entityless evaluation unexplained (lines 178–212 and 256–270).
- After acting, the business reported `allowed`, `restricted` or `blocked` by creating an `AccountActivity` of type `*_decision` referencing the evaluation. The preview example posted a blocked `registration_decision` to `/v2/signals/account_activities` (lines 214–244).
- Evaluations could take up to two days to appear in the Dashboard’s **Customer account fraud** overview. The guide directed readers to the individual signup and login views for recent results. Without a reported outcome filter, the abuse rate covered the entire selected period regardless of other filters. With that filter, it covered matching evaluations only. The reported outcome rate measured the share of matching evaluations with a reported decision (lines 272–285).
- The integration health indicator covered missing email, Radar Session or IP data over seven days. Abuse reasons alone did not confirm abuse. Account sharing supported only **Disposable email**, and an empty reason did not rule out risk (lines 287–300).

- [[stripe]]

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

- [[raw/stripe-radar-customer-account-evaluations-2026-12-29|December 29, 2026 · Customer account evaluations]]

- [[raw/stripe-radar-customer-account-evaluations-2026-11-07|radar/customer-account-evaluations · 2026-11-07]]

- [[raw/stripe-api-radar-customer-evaluation-create-2026-11-07|November Create a customer evaluation API, 2026-11-07]]
- [[raw/stripe-api-radar-customer-evaluation-object-2026-11-07|November Customer Evaluation object, 2026-11-07]]
- [[raw/stripe-api-radar-customer-evaluation-report-2026-11-07|November Report a Customer Evaluation event API, 2026-11-07]]
- [[stripe-radar-customer-evaluation-2026]] — verbatim Customer Evaluation API guide

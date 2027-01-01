---
title: "Stripe Issuing — Real-time authorizations"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/controls/real-time-authorizations"
raw_files:
  - "stripe-issuing-controls-real-time-authorizations-2026-12-29.md"
  - "stripe-issuing-controls-real-time-authorizations-2026-11-07.md"
tags: [stripe, issuing, authorizations, webhooks, autopilot]
---

## December 29, 2026 · Issuing real-time authorizations

Your Issuing integration can approve or decline an authorization by responding directly to `issuing_authorization.request`. When `pending_request.is_amount_controllable` is true, you can approve a lower positive amount, and Stripe caps higher submissions at the requested amount except for fuel dispenser status checks.

- Return HTTP `200` with JSON, a supported `Stripe-Version` header, `Content-Type: application/json` and boolean `approved`. If Stripe receives no decision within two seconds, timeout settings or configured public-preview Autopilot determine the outcome. Insufficient Issuing funds cause denial before webhook delivery.
- Monitor `issuing_authorization.created` and `issuing_authorization.updated` for `webhook_error` and `webhook_timeout` in `request_history.reason`. Autopilot can approve despite an integration error. Separate public-preview Stripe Autopilot covers dedicated BIN users when the card network cannot reach Stripe. A network approval after an undelivered Stripe decline can result in capture without a Stripe hold.

> [!warning] Contradiction
> The December 29, 2026 Issuing real-time authorizations response table marks `Content-Type` optional and accepts only `application/json` (line 36). The same day's Set up and manage real-time authorizations quickstart requires `Content-Type: application/json` when returning the decision in the webhook response body (line 275). Include the header for that operation.

On November 7, 2026, the guide described controlling the hold with a positive optional integer when `pending_request.is_amount_controllable` was true. On December 29, 2026, it retained those conditions and specified lower approvals and the requested-amount cap on higher submissions, except for fuel dispenser status checks (both line 43). Local testing now specifies Stripe CLI v1.51.0 or later and shows `--all-snapshot` (November lines 125–132, December lines 131–140).

Evidence — [[raw/stripe-issuing-controls-real-time-authorizations-2026-12-29|Issuing real-time authorizations, December 29]] · December 29, 2026 lines 9–45, 103–129, 131–148 and 152–185 cover endpoint routing, response fields, timeout, balance, decision readback, local testing, monitoring, fallbacks and preview SMS challenges.

Related December 29 guidance — [[source-stripe-issuing-controls-real-time-authorizations-quickstart#December 29, 2026 · Set up and manage real-time authorizations|Set up and manage real-time authorizations]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] guide covers direct responses to the synchronous `issuing_authorization.request` at a configured Issuing endpoint. Other notifications go to the regular webhook endpoint. The [[source-stripe-api-issuing-authorizations-approve#Overview|Approve]] and [[source-stripe-api-issuing-authorizations-decline#Overview|Decline]] endpoint references are deprecated and point to this response path. See [[stripe-issuing#Authorizations and transactions]] and the separate [[source-stripe-issuing-controls-real-time-authentications|synchronous Authentication guide]] for the preceding 3DS decision flow (authorization guide raw lines 5–23).

## Response, amount, and timeout

- Return HTTP 200 with JSON and boolean `approved`. The guide’s response table requires `Stripe-Version` and lists `Content-Type` as optional with `application/json` the sole accepted value. Optional `amount` must be positive and applies only when `pending_request.is_amount_controllable` is true. Metadata is optional. The guide’s Ruby example uses `2025-03-31.basil` (raw lines 25–45 and 84–95).
- The incoming requested amount is in `pending_request.amount`. The request’s top-level `amount=0` and `approved=false` are initial placeholders. After a response, the decision and final amount populate the top-level fields and `pending_request` becomes null. See [[source-stripe-api-issuing-authorizations-object#Pending request and verification history|Authorization request fields and decision history]] (guide raw lines 101–123).
- If Stripe receives no decision within two seconds, the result follows configured timeout settings or configured Autopilot. Insufficient Issuing balance causes a denial before delivery of the request event. The [[source-stripe-issuing-controls-real-time-authorizations-quickstart|quickstart]] and the CLI forwarding and trigger examples are testing references (guide raw lines 15, 97–99 and 125–142).

## Monitoring and two public-preview fallbacks

- Monitor `issuing_authorization.created` and `issuing_authorization.updated` for `request_history.reason` values `webhook_error` and `webhook_timeout`, and read `request_history.reason_message` for details. An approved response state can accompany an integration error when Autopilot approves on the platform's behalf (raw lines 144–146).
- **Autopilot** uses predefined rules when the customer integration is down, fails to answer, or provides an invalid response. The guide attributes `webhook_error` to invalid API versions or unprocessable responses, and `webhook_timeout` to its other failure modes. Configuration requires contacting Stripe Support (raw lines 148–157).
- **Stripe Autopilot** is for dedicated BIN users when the card network cannot reach Stripe. Its created event records `network_fallback`. In the illustrated failure mode, a Stripe decline that did not reach the network can be followed by a network approval, with no Stripe hold and possible later capture. Configuration also goes through Support. See [[source-stripe-api-issuing-authorizations-object#March 2025 Basil Issuing network fallback reason|the dated fallback reason update]] (guide raw lines 159–167).

## Webhook-triggered SMS challenges

The guide distinguishes generally available [[source-stripe-issuing-controls-fraud-challenges|fraud challenges]] from public-preview triggering through direct webhook responses. For participating Issuing customers the guide describes declining the authorization and including `send_fraud_challenges: ["sms"]` (raw lines 169–177).

## Raw Sources

- [[raw/stripe-issuing-controls-real-time-authorizations-2026-12-29|December 29, 2026 · Issuing real-time authorizations]]

- [[raw/stripe-issuing-controls-real-time-authorizations-2026-11-07|November 7, 2026 capture]]

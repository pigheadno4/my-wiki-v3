---
title: "Stripe Issuing — Real-time authentications"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/controls/real-time-authentications"
raw_files:
  - "stripe-issuing-controls-real-time-authentications-2026-11-07.md"
tags: [stripe, issuing, authentication, 3ds, webhooks]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes a synchronous 3DS Authentication decision webhook for eligible supported Issuing integrations. It directs readers to a Stripe account manager or Support to confirm access. Configure the Authentication endpoint in the Issuing Dashboard settings. Stripe sends `issuing_authentication.decision` there, while other notices use the regular webhook endpoint. This event is for the Authentication stage. The [[source-stripe-api-events-types#Selection and preview scope|Event Types selection section]] covers the separate `issuing_authorization.request` authorization event. See [[stripe-issuing#Authorizations and transactions]], [[stripe-3d-secure#Definition]], and the [[source-stripe-issuing-controls-issuer-app-authentications|issuer-app challenge workflow]] for related context (raw lines 9–17 and 64–78).

## Response and readback

The guide describes an HTTP 200 JSON response and lists three values for `challenge.decision`. In its outcome paragraph, `approve_without_challenge` leads to `approved`, `decline_without_challenge` leads to `failed`, and `challenge_cardholder` leads to `requires_api_approval`. It describes a discrete `issuing_authentication.updated` after processing and names `webhook_response` in `challenge.decision_reason` (raw lines 37–58, 72–78).

Keep these dated inconsistencies in view when using the capture as a reference:

- The header table marks `Stripe-Version` required and prints `YYYY-dd-mm`. The Ruby example sends `2022-08-01`. The table calls `Content-Type` optional and lists `application/json` as the sole accepted type, while the later response prose says to specify that header for the decision body (raw lines 43–50, 72–74, 119–126).
- The table labels `challenge` Boolean while describing it as containing `decision`. The Ruby example shows an object under `challenge` containing `decision`. The table separately lists optional `metadata` (raw lines 52–58, 119–126).
- The request fixture shows a null `challenge` and `pending_challenge_decision`. The update-event paragraph describes a null `challenge` and `pending_challenge_decisions`, and the next paragraph describes a populated decision and resulting terminal or challenge-required status. The guide leaves that sequence and the exact pending spelling unresolved (raw lines 21–35, 74–78).

## Timeout and error branches

- For an absent response after three seconds, the guide describes proceeding with `cardholder_challenge` and refers to `webhook_timeout` and `challenge.decision_reason` (raw lines 132–136).
- For an invalid response, the guide records `challenge.decision_reason=webhook_error` and explanatory `challenge.decision_reason_message`. That paragraph leaves the fallback action unspecified (raw lines 138–140).
- If Stripe cannot process the response successfully, the guide describes proceeding with `cardholder_challenge` and recording `stripe_error` in `challenge.decision_reason` (raw lines 142–144).

## Raw Sources

- [[raw/stripe-issuing-controls-real-time-authentications-2026-11-07|November 7, 2026 capture]]

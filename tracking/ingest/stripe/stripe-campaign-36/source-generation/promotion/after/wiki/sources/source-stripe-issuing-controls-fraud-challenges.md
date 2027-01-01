---
title: "Stripe Issuing — Fraud challenges"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/controls/fraud-challenges"
raw_files:
  - "stripe-issuing-controls-fraud-challenges-2026-11-07.md"
tags: [stripe, issuing, authorizations, fraud-challenges, sandbox]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] Issuing guide describes SMS fraud challenges for cardholders with a valid phone number on file. Automatic challenges are enabled under **Settings** > **Issuing**. For Connect, the setting covers cardholders across all connected accounts. Delivery is limited to GB or US phone numbers and cardholders physically in those countries. An unsupported country code can yield `undeliverable` (raw lines 5–28, 61–65 and 104–115).

## Live challenge and separate authorization

- The guide says the original high-risk decline is recorded as `suspected_fraud` in `request_history.reason` and suppresses the real-time authorization request. Its high-risk paragraph calls that event `issuing.authorization_request`. Its verified-retry note uses `issuing_authorization.request`, also used in the [[source-stripe-api-issuing-authorizations-object#Pending request and verification history|Authorization object reference]]. See [[stripe-issuing#Authorizations and transactions]] for the broader decision and readback model (challenge guide raw lines 22–30, 47–64).
- A challenged decline carries `fraud_challenges`. The cardholder’s genuine confirmation requires a **separate purchase attempt**, which can carry `verified_by_fraud_challenge=true` and triggers `issuing_authorization.request`. The guide describes removing the same high-risk decline on the qualifying retry and leaves other decline reasons in effect. The pending challenged decline and the verified subsequent authorization are separate objects in the examples (raw lines 30–59, 66–101, 152–167).
- A cardholder’s negative live reply causes Stripe to submit a network fraud report. The guide documents STOP to opt out and START to opt back into fraud challenges. The separate [[source-stripe-issuing-controls-contact-info-change-alerts|phone-change alerts guide]] describes the shared STOP channel. The [[source-stripe-issuing-controls-authorization-rules|authorization rules guide]] covers rule-driven challenge attempts separately (fraud challenge raw lines 72–86).

## Sandbox behavior

- The sandbox sends no challenge SMS. The high-risk test authorization helper creates a challenged decline when the Issuing setting is enabled. A separate test flow makes an authorization without a risk assessment override and returns a challenge via the `issuing_authorization.request` webhook response, without requiring the Dashboard setting (raw lines 117–136).
- The sandbox response helper takes the test Authorization ID and `confirmed`. A false response produces no network fraud report. A verified similar test retry can set `verified_by_fraud_challenge=true` without declining for `suspected_fraud`. It can still decline for other reasons such as insufficient test balance. See [[stripe-issuing#Testing and shipping]], the [[source-stripe-api-issuing-authorizations-test-mode-create|test authorization reference]], and the [[raw/stripe-api-issuing-authorizations-respond-to-fraud-challenges-2026-11-07|dated response helper capture]] (challenge guide raw lines 138–167).

## Raw Sources

- [[raw/stripe-issuing-controls-fraud-challenges-2026-11-07|November 7, 2026 capture]]

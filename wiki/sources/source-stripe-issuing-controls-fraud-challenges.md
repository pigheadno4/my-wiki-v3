---
title: "Stripe Issuing — Fraud challenges"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/controls/fraud-challenges"
raw_files:
  - "stripe-issuing-controls-fraud-challenges-2026-12-29.md"
  - "stripe-issuing-controls-fraud-challenges-2026-11-07.md"
tags: [stripe, issuing, authorizations, fraud-challenges, sandbox]
---

## December 29, 2026 · Fraud challenges

Stripe Issuing fraud challenges let cardholders verify a declined purchase and retry it. The December 29, 2026 guide covers SMS and private-preview email challenges, with different eligibility rules and consequences for unfamiliar charges.

- Enable automatic challenges under **Settings** > **Issuing**. For Connect, the setting covers all connected accounts. SMS requires a valid GB or US number and physical presence in either supported country. Other territories are excluded even with `+1` or `+44`. Email requires a valid address and is available worldwide only to Direct Treasury and Stablecoin Issuing cardholders. Stripe attempts both eligible channels when both contacts are present. One response expires the other outstanding challenges.
- An unfamiliar charge reported through email causes Stripe to deactivate Direct Treasury cards immediately and schedule cancellation. For Stablecoin Issuing, Stripe recommends cancellation. A live `NO` reply triggers a network fraud report. A genuine confirmation allows a separate retry, which can still decline for other reasons.

November 7, 2026 described phone-based challenges and GB/US delivery limits (lines 15–20, 70–86, 110–115). December 29 adds private-preview email eligibility, dual-channel handling and product-specific cancellation consequences, and explicitly excludes unsupported territories sharing calling codes (lines 17–25, 75–100, 124–135). Both retain the separate retry and sandbox challenge routes (November lines 80, 134–167, December lines 87, 154–197). December specifies the SMS helper default and `channel=email` with `2026-12-16.preview` for email simulation (line 170).

Evidence — [[raw/stripe-issuing-controls-fraud-challenges-2026-12-29|Fraud challenges, December 29]] · December 29, 2026 lines 17–35, 64–100, 118–135 and 137–197.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-issuing-controls-fraud-challenges-2026-12-29|December 29, 2026 · Fraud challenges]]

- [[raw/stripe-issuing-controls-fraud-challenges-2026-11-07|November 7, 2026 capture]]

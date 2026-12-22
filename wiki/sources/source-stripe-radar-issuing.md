---
title: "Stripe — Radar Fraud Scores for Issuing Authorizations"
type: source
date_ingested: 2026-05-10
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/issuing-authorization-risk-prevention"
raw_files:
  - "stripe-radar-issuing-authorization-risk-prevention-2026-11-07.md"
  - "stripe-radar-issuing-2026.md"
tags: [stripe, radar, issuing, authorization, fraud-scoring, issuing-authorization-evaluation]
date_updated: 2026-12-21
---

## November 2026 · radar/issuing-authorization-risk-prevention

The November 7, 2026 guide described how issuers could use the IssuingAuthorizationEvaluation API to assess fraud risk in real time before approving or declining an Issuing card authorization. It invited issuers to request preview access to the fraudulent issuing transaction signal.

- Issuers could use both risk scores and risk levels to automate approval decisions. The guide covered physical and tokenized cards and described optional fields for improving scoring precision (lines 9–13).
- The preview registration example sent an email address and the `preview` identifier `radar_issuing_authorization_evaluation_preview` in the JSON body of a POST to `https://docs.stripe.com/preview/register`. Registration requested access without guaranteeing approval (lines 15–24).

- [[stripe]]

## Summary

Real-time Radar fraud risk scoring for Stripe Issuing card authorizations via the IssuingAuthorizationEvaluation API. Issuer-side decisioning before approving or declining each authorization.

## Key Details

- **API**: IssuingAuthorizationEvaluation API
- **Timing**: real-time at authorization (pre-approval/decline decision)
- **Supports**: physical and tokenized cards; optional fields to improve precision
- **Use case**: build automated approval workflows for Issuing programs

- [[source-stripe-api-issuing-authorizations-object#November 2025 Clover Issuing fraud risk assessments]] — 2025-11-17.clover reference. Dated Issuing authorization fraud risk assessment and separate risk-level schema.

## Related Pages

- [[stripe-radar]] — concept page (updated with Issuing authorization scoring)

- [[source-stripe-api-issuing-authorizations-object]] — Issuing Authorization API object. Fraud scoring uses the separate Radar evaluation resource.

- [[stripe-issuing]] — Stripe Issuing lifecycle, resource routes and test helpers.

- [[source-stripe-issuing-controls-radar]] — November 2026 Stripe guide — Radar.

## Raw Sources

- [[raw/stripe-radar-issuing-authorization-risk-prevention-2026-11-07|radar/issuing-authorization-risk-prevention · 2026-11-07]]

- [[stripe-radar-issuing-2026]] — verbatim Radar Issuing authorization evaluation overview

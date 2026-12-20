---
title: "Stripe — Radar Fraud Scores for Issuing Authorizations"
type: source
date_ingested: 2026-05-10
original_format: webpage
raw_files:
  - "stripe-radar-issuing-2026.md"
tags: [stripe, radar, issuing, authorization, fraud-scoring, issuing-authorization-evaluation]
---

## Summary

Real-time Radar fraud risk scoring for Stripe Issuing card authorizations via the IssuingAuthorizationEvaluation API. Issuer-side decisioning before approving or declining each authorization.

## Key Details

- **API**: IssuingAuthorizationEvaluation API
- **Timing**: real-time at authorization (pre-approval/decline decision)
- **Supports**: physical and tokenized cards; optional fields to improve precision
- **Use case**: build automated approval workflows for Issuing programs

## Related Pages

- [[stripe-radar]] — concept page (updated with Issuing authorization scoring)

- [[source-stripe-api-issuing-authorizations-object]] — Issuing Authorization API object. Fraud scoring uses the separate Radar evaluation resource.

- [[stripe-issuing]] — Stripe Issuing lifecycle, resource routes and test helpers.

## Raw Sources

- [[stripe-radar-issuing-2026]] — verbatim Radar Issuing authorization evaluation overview

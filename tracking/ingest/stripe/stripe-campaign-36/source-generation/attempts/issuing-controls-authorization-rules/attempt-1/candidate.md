---
title: "Stripe Issuing — Authorization rules"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/controls/authorization-rules"
raw_files:
  - "stripe-issuing-controls-authorization-rules-2026-11-07.md"
tags: [stripe, issuing, authorizations, radar, fraud-controls]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] capture describes custom Issuing authorization rules in the Dashboard Rules tab after Radar is enabled. First login creates default rules the operator can enable. A Connect platform can specify a connected-account audience. Without an audience, the rule applies to all its connected accounts. Enabling a rule in production takes effect immediately. See [[stripe-issuing#Authorizations and transactions]] for the broader authorization lifecycle (raw lines 5–49).

## Actions and evaluation order

- **Block** declines when a rule matches and takes precedence over **Block and challenge**. **Block and challenge** declines and attempts to send the cardholder a fraud challenge. This action is available even if fraud challenges are disabled in card settings. A verified challenge can apply to a similar retry or subsequent similar authorization, including a challenge originally triggered outside rules. Ordinary Block can still decline. The guide leaves similarity criteria and challenge delivery outcomes unspecified. See [[source-stripe-issuing-controls-fraud-challenges|the separate fraud challenges guide]] (raw lines 9–13, 29–31, 128–145).
- Rules evaluate before the real-time `issuing_authorization.request` event. A rule decline suppresses that event for a subscribed endpoint. See [[source-stripe-issuing-controls-real-time-authorizations|real-time authorization response handling]] for the separate workflow (raw lines 147–149).
- Conditions can compare an attribute with a literal, another attribute, or metadata. Ordinary string comparisons are case-insensitive. String Card metadata attributes are case-sensitive, with string or numeric interpretation according to the comparison value. Conditions and groups use `NOT`, then `AND`, then `OR` precedence. A group can be negated using **Doesn’t match** (raw lines 33–49, 101–126).

## Historical testing, sandbox evaluation, and rule lifecycle

- Backtesting uses eligible historical authorizations starting from enrollment. An earlier defense-layer decline can exclude an authorization, and attribute-to-attribute or metadata comparisons yield no backtest results. The historical metrics include known fraudulent disputes, precision, recall, and legitimate and fraudulent spend that would have been blocked (raw lines 51–73).
- Enabled sandbox rules evaluate sandbox authorizations. For a rule decline the guide reports `status=closed` and `request_history.reason=rule_blocked` on the Authorization. It says the sandbox Block and challenge path populates `fraud_challenges`. The [[source-stripe-api-issuing-authorizations-object#Pending request and verification history|Authorization object reference]] separately describes field and expansion scope (rules raw lines 75–81).
- Disable turns a rule off and preserves its history. Delete removes the rule and its history permanently. To replace a rule, create a new one and disable or delete the existing rule. Challenge-rule metrics can include retries after successful verification because the metrics measure rule evaluation (raw lines 83–99).

## Attribute reference

The dated tables locate amount, currency, verification, merchant, cardholder and risk signals. For enum comparisons with string operators the guide says to use underlying enum values. Its velocity attributes exclude the authorization being evaluated, and distinguish card, cardholder, and account activity. See the full raw tables for each individual attribute and measurement window (raw lines 151–342).

## Raw Sources

- [[raw/stripe-issuing-controls-authorization-rules-2026-11-07|November 7, 2026 capture]]

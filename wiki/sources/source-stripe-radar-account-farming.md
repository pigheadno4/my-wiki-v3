---
title: "Stripe — Radar account farming prevention"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/account-farming"
raw_files:
  - "stripe-radar-account-farming-2026-12-29.md"
  - "stripe-radar-account-farming-2026-11-07.md"
tags: [stripe, radar]
---

## December 29, 2026 · Account farming prevention

Stripe Radar evaluates coordinated account abuse when a card payment is made. Merchants can use the preview’s risk attributes in custom rules to block associated payments.

- Joining requires an eligible Radar Pro account and permission to manage Radar rules. Upgrade first if necessary. In Dashboard, open Radar Overview, select **Join preview** under **Customer risk** and confirm. Joining grants access without enabling risk controls.
- `account_farming_risk_level` can be `normal`, `elevated` or `highest`. Consider account policies and legitimate sharing. `account_farming_risk_factor` identifies one primary signal from payment method, browser fingerprint or device fingerprint reuse. Shared signals can occur at normal risk, and related payments can receive different levels.
- Stripe illustrates blocking with `:account_farming_risk_level: = 'highest'` and recommends testing the rule against past payments before enabling it.

November 7, 2026 documented an email request for Radar Pro preview access (L11–23). December 29, 2026 documents Dashboard enrollment, account eligibility, rule-management permission and the distinction between joining and enabling controls (L11–20). Card-payment evaluation, risk interpretation and custom rule testing guidance stayed the same (November L9, L25–43 and December L9, L22–40).

Evidence — [[raw/stripe-radar-account-farming-2026-12-29|Account farming prevention, December 29]] · Join the preview (L13–20), How the account farming risk level works (L22–30) and Block payments using the account farming risk level (L32–40).

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described a Radar Pro preview for detecting coordinated account creation or use that violated merchant policies. Radar evaluated risk at card payment time using signals across accounts. Merchants could request preview access by email and use the resulting attributes in custom rules.

## Key takeaways and detail locators

- The preview required Radar Pro. The guide illustrated coordinated abuse with repeated claims for new-customer benefits. (L9–22)
- `account_farming_risk_level` could be `normal`, `elevated`, or `highest`. Elevated and highest indicated patterns associated with coordinated abuse. Stripe advised merchants to consider their account policies and legitimate reasons for sharing payment methods or devices. (L27–29)
- `account_farming_risk_factor` identified one primary signal even when several applied. Its possible values were `payment_method`, `browser_fingerprint`, and `device_fingerprint`. The factor reflected information available at evaluation time. A shared signal could accompany normal risk, and related payments could receive different risk levels. (L31–33)
- The guide illustrated an optional custom block rule using `:account_farming_risk_level: = 'highest'`. Stripe recommended testing the rule against past payments before enabling it to understand its impact. (L35–43)

## Related

- [[stripe]]
- [[stripe-radar]]

## Raw Sources

- [[raw/stripe-radar-account-farming-2026-12-29|December 29, 2026 · Account farming prevention]]

- [[raw/stripe-radar-account-farming-2026-11-07|radar/account-farming · 2026-11-07]]

---
title: "Stripe — Radar account farming prevention"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/account-farming"
raw_files:
  - "stripe-radar-account-farming-2026-11-07.md"
tags: [stripe, radar]
---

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

- [[raw/stripe-radar-account-farming-2026-11-07|radar/account-farming · 2026-11-07]]

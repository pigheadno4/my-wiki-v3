---
title: "Stripe: Usage-Based Billing Use Cases"
type: source
date_ingested: 2026-05-05
original_format: webpage
raw_files:
  - "stripe-usage-based-billing-use-cases-2025.md"
tags: [stripe, billing, usage-based, meters, pricing]
---

## Summary

Index page listing the three supported usage-based pricing models, each with its own implementation guide.

## Key Details

| Model | Description | API path |
| --- | --- | --- |
| Pay as you go | Pure consumption billing | `usage-based/implementation-guide` (v2 Meter API) |
| Flat fee and overages | Flat base rate + arrears usage charges | [[source-stripe-usage-based-billing-flat-fee-overages|Billing Meters implementation guide]] |
| Credit-based | Pre-purchase credits | `usage-based/use-cases/credits-based-pricing-model` (v2) |

The [[source-stripe-usage-based-billing-flat-fee-overages|captured flat fee and overages implementation]] uses `/v1/billing/meters`, Price `recurring.meter`, and `/v1/billing/meter_events` under the `usage-based-v1` documentation path.

- [[raw/stripe-billing-subscriptions-usage-based-v1-use-cases-2026-11-07]] — November usage-based pricing-model navigator for pay as you go, flat fees with overages, and credit-based pricing.

- [[source-stripe-billing-subscriptions-usage-based-legacy-pricing-models]] — Separate legacy Pricing Models guide for integrations still using Usage Records.

## Raw Sources

- [[stripe-usage-based-billing-use-cases-2025]] — verbatim webpage content (14 lines, 3-model index table)

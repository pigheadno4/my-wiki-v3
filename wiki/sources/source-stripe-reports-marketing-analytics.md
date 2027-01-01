---
title: "Stripe — Marketing analytics"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/reports/marketing-analytics"
raw_files:
  - "stripe-reports-marketing-analytics-2026-12-29.md"
  - "stripe-reports-marketing-analytics-2026-11-07.md"
tags: [stripe, payments-analytics]
---

## December 29, 2026 · Marketing analytics

Stripe Marketing analytics combines payment and ad data to attribute purchases to the last ad clicked and measure return on ad spend. The December 29, 2026 guide requires private preview access, a Google Ads or Meta Ads account and a back end that creates Checkout Sessions or Customers.

- Capture campaign parameters or use existing click tracking. The back end sends one attribution object in the `marketing_attributions` array when creating a Checkout Session if using Checkout, otherwise when creating a Customer. Without preview access, the API returns an unknown parameter error. The table marks `utm_id` as required and says omission defaults to organic. `occurred_at` must be a Unix capture timestamp no later than the present. `click_id` is optional. If supplied, it requires `utm_source`, and Stripe ignores the ID if the source fails to identify a supported platform.
- Connect the ad account in the Dashboard. For optional conversion signals, set `ad_conversion.consent_collected` to `true` only with customer consent. It defaults to `false`. Meta requires a selected Pixel, a valid HTTPS `source_url` and the browser’s `user_agent`. Missing or invalid values for either field prevent delivery to Meta. You are responsible for required notices, permissions and compliance with applicable tracking laws.

November 7, 2026 described early access, LLM-assisted analysis and optimization, and conversion signals to Google Ads only (L9–26). December 29, 2026 explicitly labels the private preview, describes LLM-assisted analysis, adds Meta Ads as a conversion destination and documents implementation and testing (L9–16, L30–46, L191–206, L348–386). Both captures describe campaign attribution, ROAS and an email waitlist (November L9–12, L16–18, December L11–14, L18–20).

Evidence — [[raw/stripe-reports-marketing-analytics-2026-12-29|Marketing analytics, December 29]] · L30–46 for access and last touch, L48–87 for tracking and cookie scope, L193–206 for attribution fields and array limits, L275–277 and L312–314 for Node TypeScript extensions and secret-key permissions, L348–386 for account connection, conversion consent, testing and privacy.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described an early-access offering that combined Stripe payment data with Google Ads and Meta Ads data to track campaign attribution and return on ad spend (ROAS).

## Key takeaways and detail locators

- Campaign reporting attributed new customers, subscriptions and net revenue to campaigns. ROAS metrics accounted for subscriptions, trial conversions, refunds and disputes (L9–12).
- The guide linked to Stripe MCP for LLM-assisted campaign analysis and optimization. It described an opt-in to send conversion signals back to Google Ads only (L13–14).
- Readers could join a waitlist by submitting an email address to request early access (L16–26).

## Related

- [[stripe]]
- [[stripe-payments-analytics]]

## Raw Sources

- [[raw/stripe-reports-marketing-analytics-2026-12-29|December 29, 2026 · Marketing analytics]]

- [[raw/stripe-reports-marketing-analytics-2026-11-07|reports/marketing-analytics · 2026-11-07]]

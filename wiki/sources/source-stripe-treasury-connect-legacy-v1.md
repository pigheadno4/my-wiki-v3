---
title: "Stripe — Treasury for platforms — legacy v1"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1"
raw_files:
  - "stripe-treasury-connect-legacy-v1-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 guide described how Connect platforms could embed financial services for connected accounts using legacy Treasury v1. Stripe warned against building new v1 integrations because v1 lacked many features introduced in Treasury for platforms v2 (L9–L15).

## Key takeaways and detail locators

- Stripe provided the infrastructure in partnership with banks. Financial accounts let connected accounts hold funds, pay bills, earn cash back and manage cash flow. Platforms could also use Stripe Issuing for card access (L13–L15).
- The guide linked to [Treasury for platforms v2](https://docs.stripe.com/treasury/connect.md) alongside its warning against new v1 integrations (L9–L11).
- Stripe described sandbox testing of Treasury and Issuing as a way to evaluate features without affecting a live integration. It linked separately to eligibility requirements, onboarding and compliance guidance (L19–L33).
- Sample integrations and Issuing guides covered financial account setup, cards and webhooks. Separate guides addressed account management, transfers between Payments and financial account balances, and movements into and out of financial accounts (L35–L71).
- The stablecoin early-access form accepted an email address to request access. The example did not establish that access was granted (L73–L85).
- Stripe described financial accounts as eligible for FDIC insurance without guaranteeing coverage. It listed ACH credits and debits as transfer examples and delaying risky transactions as a fraud prevention measure (L87–L91).
- The guide described faster payouts into financial accounts at no additional cost for customers who sold using Stripe Payments (L92).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-2026-11-07|treasury/connect/legacy/v1 · 2026-11-07]]

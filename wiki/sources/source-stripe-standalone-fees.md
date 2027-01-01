---
title: "Stripe — Standalone fees and reconciliation"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/standalone-fees"
raw_files:
  - "stripe-standalone-fees-2026-11-07.md"
tags: [stripe, standalone-fees]
---

## Overview

The November 7, 2026 guide described how moving from inline to standalone fee settlement changed account credits, balance transactions and fee reporting. Stripe credited the full transaction amount first and applied standalone fees separately, typically within 36 hours. Inline fees reduced the initial credit in real time.

## Key takeaways and detail locators

- New accounts defaulted to inline fees. Custom pricing, including tiered pricing, or Stripe fee credit awards could lead to a transition to standalone fees. (L11–16)
- Stripe reported standalone fees in aggregate by product at the end of the day. These totals did not identify individual transactions. The Fees report provided transaction-level attribution. (L18–20)
- The reporting table specified that the Balance Transactions API, Dashboard balance activity and its CSV, and balance reconciliation reports showed the full charge with zero fees, followed within 36 hours of the charge by a separate entry aggregating fees for the period. Inline settlement used one entry containing the charge, fees and net amount. (L30–32, L35–36)
- Dashboard transaction details could show `pending` for up to two hours before displaying the calculated standalone fee. The transaction details CSV showed `0.00` for standalone fees even when individual amounts were available in the Dashboard or Fees report. (L33–34)
- The balance summary placed standalone fees under ‘Additional Stripe fees’ and inline fees under ‘charges’. The guide described aggregate Dashboard and API amounts as complete and accurate once Stripe applied the fees, typically within 36 hours of the charge. (L36, L39)
- The guide offered the Fees report to all standalone fee users. Its comparison table marked inline fees ‘Not applicable’ without stating a general access restriction. The report offered summary and itemized views covering fees from Stripe, networks and external partners. For progressive-tier products, `pricing_tier` identified each charge’s tier. The guide also linked to instructions for locating and totaling fees for a transaction. (L37, L41–43)

## Related

- [[stripe]]
- [[stripe-standalone-fees]]

## Raw Sources

- [[raw/stripe-standalone-fees-2026-11-07|standalone-fees · 2026-11-07]]

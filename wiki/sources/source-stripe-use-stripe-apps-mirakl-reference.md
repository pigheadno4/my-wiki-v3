---
title: "Stripe — Mirakl connector scheduled jobs and notifications"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/mirakl/reference"
raw_files:
  - "stripe-use-stripe-apps-mirakl-reference-2026-11-07.md"
tags: [stripe, mirakl]
---

## Overview

The November 7, 2026 Mirakl plugin reference documented connector commands, default and recommended schedules, payment processing triggers, and optional failure reporting and server-to-server notifications.

## Key takeaways and detail locators

- The onboarding job `connector:sync:onboarding` fetched newly created Mirakl shops and added an onboarding link to their Mirakl back office. It ran every minute by default, with a recommendation to run it as often as possible (L11–L20).
- Payment validation, splitting and refunds each defaulted to every five minutes. The recommended interval for each was less than one hour (L22–L53).
- `connector:validate:pending-debit` fetched newly accepted orders, validated payment on Mirakl and captured it on Stripe. `connector:dispatch:process-transfer` fetched newly debited orders and created Stripe Transfers from the marketplace operator to the seller (L22–L42).
- `connector:dispatch:process-refund` fetched pending Mirakl refunds, created the refund on Stripe, validated it on Mirakl and reversed the initial transfer (L44–L53).
- `connector:dispatch:process-payout` fetched newly created Mirakl invoices and created Stripe Transfers and Payouts. The default was daily at 1 am. The reference recommended aligning the schedule with Mirakl billing cycles (L55–L64).
- When alerting was enabled, `connector:notify:failed-operation` emailed a report of all failed transfers, refunds and payouts. The default was daily at 8 am, with the schedule left to the operator’s preference (L66–L74).
- When server-to-server notifications were enabled, an unreachable endpoint or an endpoint error triggered a separate email to `TECHNICAL_ALERT_EMAIL` (L76–L80).
- The notification examples showed `account.updated` when the seller or Stripe updated a connected account (L82–L94), `transfer.failed` during payment splitting or payout (L96–L117), `refund.failed` during the refund job (L119–L138) and `payout.failed` during the payout job (L140–L157). The JSON payloads illustrated these events.

## Related

- [[stripe]]
- [[stripe-mirakl]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-mirakl-reference-2026-11-07|use-stripe-apps/mirakl/reference · 2026-11-07]]

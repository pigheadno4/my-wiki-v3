---
title: "Stripe Billing Revenue Recovery"
type: concept
category: technology
tags: [stripe, billing, revenue-recovery, dunning]
---

## Recovery tools and results

- [[source-stripe-billing-revenue-recovery-smart-retries-signal]] — November 2026 private-preview signal for merchant-managed recurring card retries.
- [[source-stripe-billing-revenue-recovery-smart-retries-pause-on-payment-failure]] — November 2026 guide to pause eligibility, first-renewal and final failure, and invoice-driven resumption.

- [[raw/stripe-billing-revenue-recovery-2026-11-07]] — Billing revenue recovery.

- [[source-stripe-billing-revenue-recovery-customer-emails]] — Billing revenue recovery customer emails.

- [[source-stripe-billing-revenue-recovery-recovery-analytics]] — Billing revenue recovery recovery analytics.

- [[source-stripe-billing-revenue-recovery-smart-retries]] — Billing revenue recovery smart retries.

## Smart Retries

Stripe Billing Smart Retries chooses times within configured attempt and duration limits. After a hard decline, scheduling and `attempt_count` can continue while execution waits for a new method. An unexecuted retry creates no Charge. Use [[source-stripe-billing-revenue-recovery-smart-retries]] for field priority, disposition settings and the separate local debit table.

## Customer emails

- [[source-stripe-billing-revenue-recovery-customer-emails]] — November 2026 guide to email settings, collection-method audiences, hosted links and testing.

## Analytics and limits

Revenue Recovery Dashboard metrics cover recurring subscription payments and exclude the first invoice payment following a trial. Recovery includes Stripe and other methods, and current or previous month rates can be temporarily low while automatic retries are still pending. See [[source-stripe-billing-revenue-recovery-recovery-analytics]].

## Sources

- [[source-stripe-billing-revenue-recovery-smart-retries]] — November 2026 Billing retry policy, funding priority, webhook counters and outcomes.

## December 2026 documentation

- [[source-stripe-billing-revenue-recovery-smart-retries#December 29, 2026 · Automate payment retries|Automate payment retries]] — December 2026 Stripe Billing guide to subscription and invoice retries, unsupported payment methods and local retry limits.
- [[source-stripe-billing-revenue-recovery-smart-retries-pause-on-payment-failure#December 29, 2026 · Pause subscriptions after payment failure|Pause subscriptions after payment failure]] — December 2026 guide to payment-failure pauses for eligible flexible-mode subscriptions, invoice-driven resumption and fixed-date cancellation.

- [[source-stripe-billing-revenue-recovery-customer-emails#December 29, 2026 · Automate customer emails|Automate customer emails]] — December 2026 Stripe Billing guide to recovery email settings, collection methods and sandbox payment confirmation testing.

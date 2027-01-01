---
title: "Stripe Billing Retention Migration from Managed Operations"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/retention/migrate-from-managed-operations"
raw_files:
  - "stripe-billing-retention-migrate-from-managed-operations-2026-11-07.md"
tags: [stripe, billing, retention, migration, cancellation]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] capture announces deprecation of Managed Operations **retention settings** on January 1, 2027. It directs affected users to migrate before that date (raw lines 5–9).

Move benefits messages to product loss messages, cancellation surveys to Customer Portal settings, and retention discount offers to [[stripe-billing-retention|Billing Retention rules]]. The guide offers an email form to request access to the Retention rules preview. It says Stripe will contact the requester. Migration mechanics and the treatment of unmigrated settings are unspecified (raw lines 7–21).

## Related Pages

- [[stripe-billing-retention]] — Retention rules and migration.
- [[source-stripe-billing-retention-rules]] — Retention rule configuration.
- [[stripe-subscriptions#Cancellation]] — Subscription cancellation routes.
- [[source-stripe-api-customer-portal-configurations-object]] — Customer Portal configuration.

## Raw Sources

- [[raw/stripe-billing-retention-migrate-from-managed-operations-2026-11-07|Stripe guide captured November 7, 2026]]

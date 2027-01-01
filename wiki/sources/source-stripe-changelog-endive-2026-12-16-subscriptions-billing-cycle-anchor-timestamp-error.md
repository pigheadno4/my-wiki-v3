---
title: "Stripe — Adds an error code for invalid billing cycle anchor timestamp"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-subscriptions]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/subscriptions-billing-cycle-anchor-timestamp-error"
raw_files:
  - "stripe-changelog-endive-2026-12-16-subscriptions-billing-cycle-anchor-timestamp-error-2026-12-29.md"
---

## December 29, 2026 · Adds an error code for invalid billing cycle anchor timestamp

Stripe API `2026-12-16.endive` adds `billing_cycle_anchor_invalid_timestamp` when a subscription update sets `billing_cycle_anchor` more than one price interval from the current time. The code can also appear when creating an invoice preview.

Check `error.code` in the subscription update response. One recovery option is to retry with a timestamp within one price interval of the current time. For the Endive upgrade, use the corresponding SDK version or send `Stripe-Version: 2026-12-16.endive` on direct API requests. Upgrade webhook endpoint versions and test the integration, including Connect if applicable.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-subscriptions-billing-cycle-anchor-timestamp-error-2026-12-29|Adds an error code for invalid billing cycle anchor timestamp, December 29]] · What’s new, lines 9–11. Impact, lines 15–17. Changes, lines 19–61. Upgrade, lines 63–151.

## Related

[[stripe]] · [[stripe-subscriptions]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-subscriptions-billing-cycle-anchor-timestamp-error-2026-12-29|December 29, 2026 · Adds an error code for invalid billing cycle anchor timestamp]]


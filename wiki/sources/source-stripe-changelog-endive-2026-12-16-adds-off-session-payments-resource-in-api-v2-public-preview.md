---
title: "Stripe — Adds the Off Session Payments v2 API"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-off-session-payments]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/adds-off-session-payments-resource-in-api-v2-public-preview"
raw_files:
  - "stripe-changelog-endive-2026-12-16-adds-off-session-payments-resource-in-api-v2-public-preview-2026-12-29.md"
---

## December 29, 2026 · Adds the Off Session Payments v2 API

Stripe’s December 16, 2026 public preview introduces the v2 `OffSessionPayment` resource for collecting recurring and unscheduled payments when the customer is absent. Integrators can manage the payment lifecycle, track it through thin events delivered to an event destination, and use automatic retries for failed payments.

- Stripe recommends `Checkout Sessions` for on-session payments. You can save a payment method there and charge it later through `Off Session Payments`. If you use `Payment Intents` with `off_session=true`, Stripe recommends migrating those payments while retaining your collection and setup flow.
- The API supports `items` for Stripe product catalog integration and features such as automatic tax.
- Check your API version in Workbench. Upgrade to the corresponding SDK or, without an SDK, send `Stripe-Version: 2026-12-16.preview`. Upgrade webhook endpoint versions and test the integration, including Connect if applicable. The SDK instructions allow 72 hours to roll back the API version after the Workbench upgrade.
- The December 29 capture documents the preview announcement. It does not establish live rollout or access for a particular account.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-adds-off-session-payments-resource-in-api-v2-public-preview-2026-12-29|Adds the Off Session Payments v2 API, December 29]] · What’s new and Impact, lines 7–21. Changes, lines 23–135, lists REST operations, events and SDK methods. Upgrade, lines 137–225, gives REST instructions and exact Ruby, Python, PHP, Java, Node.js, Go and .NET beta versions.

## Related

[[stripe]] · [[stripe-off-session-payments]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-adds-off-session-payments-resource-in-api-v2-public-preview-2026-12-29|December 29, 2026 · Adds the Off Session Payments v2 API]]


---
title: "Stripe — Adds browser binding to Customer Portal Configurations"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-subscriptions]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/add-browser-binding-to-billing-portal-configurations"
raw_files:
  - "stripe-changelog-endive-2026-12-16-add-browser-binding-to-billing-portal-configurations-2026-12-29.md"
---

## December 29, 2026 · Adds browser binding to Customer Portal Configurations

With browser binding enabled, a hosted Customer Portal session binds to the first browser that opens it. The portal shows the same session URL as expired in another browser, preventing reuse there to view or change the customer’s billing details.

Stripe’s `2026-12-16.endive` release note documents setting `features.browser_binding.enabled` to `true` when creating or updating a Customer Portal Configuration. The default is `false`. Updating the configuration leaves existing sessions unaffected. Customers who switch browsers may need a new session through an existing recovery flow or by returning to your site and signing in.

For the upgrade, use the corresponding SDK version or send `Stripe-Version: 2026-12-16.endive` on direct API requests. Upgrade webhook endpoint versions and test the integration, including Connect if applicable.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-add-browser-binding-to-billing-portal-configurations-2026-12-29|Adds browser binding to Customer Portal Configurations, December 29]] · What’s new, lines 9–13, and Impact, line 17. Changes, lines 19–67, lists REST and SDK fields. Upgrade, lines 69–157, gives API and SDK version instructions.

## Related

[[stripe]] · [[stripe-subscriptions]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-add-browser-binding-to-billing-portal-configurations-2026-12-29|December 29, 2026 · Adds browser binding to Customer Portal Configurations]]


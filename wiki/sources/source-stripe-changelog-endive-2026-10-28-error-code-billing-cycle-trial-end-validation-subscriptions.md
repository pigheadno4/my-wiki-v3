---
title: "Stripe — Adds an error code for billing cycle anchor and trial validation on subscriptions"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-subscriptions]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/error-code-billing-cycle-trial-end-validation-subscriptions"
raw_files:
  - "stripe-changelog-endive-2026-10-28-error-code-billing-cycle-trial-end-validation-subscriptions-2026-12-29.md"
---

## December 29, 2026 · Adds an error code for billing cycle anchor and trial validation on subscriptions

Stripe’s `2026-10-28.endive` release adds `subscription_update_trial_after_billing_cycle_anchor` when a subscription’s `billing_cycle_anchor` is set earlier than its `trial_end`. Integrations can detect the code in `error.code` when updating a subscription or creating an invoice preview.

- Check `error.code` when updating a subscription’s anchor. Ending the trial before updating the anchor is one possible response.
- The release lists code additions for REST, Python, PHP, Node.js and Go. It reports no SDK change for Ruby, Java or .NET.
- For the REST upgrade, check the API version in Workbench and use the corresponding SDK version or send `Stripe-Version: 2026-10-28.endive` without an SDK. Upgrade webhook endpoint versions and test the integration, including Connect if applicable.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-error-code-billing-cycle-trial-end-validation-subscriptions-2026-12-29|Adds an error code for billing cycle anchor and trial validation on subscriptions, December 29]] · What’s new, lines 7–11. Impact, lines 13–15. Changes, lines 17–59. Upgrade, REST API lines 61–72 and SDK instructions lines 74–149.

## Related

[[stripe]] · [[stripe-subscriptions]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-error-code-billing-cycle-trial-end-validation-subscriptions-2026-12-29|December 29, 2026 · Adds an error code for billing cycle anchor and trial validation on subscriptions]]


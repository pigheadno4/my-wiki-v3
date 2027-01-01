---
title: "Stripe — Makes microdeposit arrival dates nullable"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [stripe, stripe-payment-intents]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-11-18/makes-microdeposit-arrival-dates-nullable"
raw_files:
  - "stripe-changelog-endive-2026-11-18-makes-microdeposit-arrival-dates-nullable-2026-12-29.md"
---

## December 29, 2026 · Makes microdeposit arrival dates nullable

Stripe API `2026-11-18.preview` allows `next_action.verify_with_microdeposits.arrival_date` on PaymentIntents and SetupIntents to return `null`, breaking the previous non-null timestamp contract. A `null` value means the microdeposit was sent over an instant payment rail and has no scheduled arrival date to display.

- Handle `null` wherever the integration reads the arrival date. The release changes field types in Ruby, Python, PHP, Node.js and .NET. Stripe says the Java and Go SDKs are unaffected by this field change.
- Check the current API version in Workbench. Upgrade to the corresponding SDK or, without an SDK, send `Stripe-Version: 2026-11-18.preview`. Upgrade webhook endpoint API versions and test against the preview, including Connect if used.
- The SDK instructions also direct users to perform the upgrade in Workbench after testing and specify a 72-hour rollback window.

Evidence — [[raw/stripe-changelog-endive-2026-11-18-makes-microdeposit-arrival-dates-nullable-2026-12-29|Makes microdeposit arrival dates nullable, December 29]] · What’s new and Why is this a breaking change? (lines 7–13), Impact (line 17), Changes (lines 19–63), Upgrade (lines 65–153).

## Related

[[stripe]] · [[stripe-payment-intents]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-11-18-makes-microdeposit-arrival-dates-nullable-2026-12-29|December 29, 2026 · Makes microdeposit arrival dates nullable]]


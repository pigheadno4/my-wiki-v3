---
title: "Stripe — Updates the Signals API preview"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [stripe, stripe-signals]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/makes-the-signals-api-generally-available"
raw_files:
  - "stripe-changelog-endive-2026-12-16-makes-the-signals-api-generally-available-2026-12-29.md"
---

## December 29, 2026 · Updates the Signals API preview

The `2026-12-16.preview` Signals API requires an account or customer identifier when listing Account Signals and defaults to the latest signal per requested type. The release aligns the preview with `2026-12-16.endive` and introduces breaking changes to Account Signals, Account Activities and Account Evaluations.

- Supply a v2 Account ID in `account_details.account` or a Customer ID in `account_details.customer` on every list request. Previously optional `account_details` is now required. Set `latest_per_type` to `false` for history. The endpoint always excludes signals older than 180 days and also supports an optional `created` filter.
- Replace `fraudulent_website.details` with `fraudulent_website.additional_details.explanation` on Account Signals. On Account Evaluations, replace `evaluated_signals.fraudulent_website.details` with `evaluated_signals.fraudulent_website.additional_details.explanation`.
- Remove `account_details.data.identity` from Account Activity requests and response readers.
- Remove inline `login_decision` and `registration_decision` activities from `account_activity_details.data.type` when creating Account Evaluations. Creating Account Activities separately still accepts both values.
- Check the current API version in Workbench. Upgrade the corresponding SDK or send `Stripe-Version: 2026-12-16.preview` without an SDK. Upgrade webhook endpoint API versions and test the integration, including Connect if used. The language-specific instructions then direct users to perform the upgrade in Workbench and allow 72 hours to roll back the API version.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-makes-the-signals-api-generally-available-2026-12-29|Updates the Signals API preview, December 29]] · What’s new, lines 9–14. Why is this a breaking change? and Impact, lines 16–37. Changes, REST API and SDK tables, lines 39–151. Upgrade, REST API instructions and language-specific SDK versions, testing and rollback, lines 153–239.

## Related

[[stripe]] · [[stripe-signals]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-makes-the-signals-api-generally-available-2026-12-29|December 29, 2026 · Updates the Signals API preview]]


---
title: "Stripe — Makes the Signals API generally available"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-signals]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/account-signals-api"
raw_files:
  - "stripe-changelog-endive-2026-12-16-account-signals-api-2026-12-29.md"
---

## December 29, 2026 · Makes the Signals API generally available

Stripe’s `2026-12-16.endive` release note announces general availability of the Signals API for account sharing abuse, multi-account abuse, fraudulent merchant and fraudulent website signals. Businesses can assess customer registration and login risks, and platforms can assess fraud involving connected accounts.

- Use `Account Evaluations` to assess risk, `Account Activities` to record registration and login attempts and decisions, and `Account Signals` to retrieve evaluation results and signal snapshots. Event destinations can receive `v2.signals.account_evaluation.complete`, `v2.signals.account_signal.fraudulent_merchant_ready` and `v2.signals.account_signal.fraudulent_website_ready`.
- Supply `account_details` when listing Account Signals. The default returns the latest signal per requested type. Set `latest_per_type` to `false` for history and optionally filter by `created`. The endpoint excludes signals more than 180 days old.
- Before upgrading from preview, replace `fraudulent_website.details` with `fraudulent_website.additional_details.explanation` in readers. Remove `account_details.data.identity` from Account Activity requests and readers.
- Remove `login_decision` and `registration_decision` from `account_activity_details.data.type` when creating Account Evaluations or the request returns an error. Creating Account Activities separately still accepts both values. Existing preview versions remain supported alongside GA according to the release note.
- Check the current API version in Workbench. Upgrade the corresponding SDK or send `Stripe-Version: 2026-12-16.endive` without an SDK. Upgrade webhook endpoint API versions and test the integration, including Connect if used. The language-specific instructions then direct users to perform the upgrade in Workbench and allow 72 hours to roll back the API version.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-account-signals-api-2026-12-29|Makes the Signals API generally available, December 29]] · What’s new, lines 7–23. Impact, lines 25–35. Changes, REST API and SDK resource, method and event tables, lines 37–173. Upgrade, REST API and language-specific SDK versions, testing and rollback, lines 175–263.

## Related

[[stripe]] · [[stripe-signals]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-account-signals-api-2026-12-29|December 29, 2026 · Makes the Signals API generally available]]


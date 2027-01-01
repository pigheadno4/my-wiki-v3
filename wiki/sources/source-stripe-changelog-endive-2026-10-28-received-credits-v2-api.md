---
title: "Stripe — Adds the Received Credits v2 API for tracking funds received in a financial account"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-money-management-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/received-credits-v2-api"
raw_files:
  - "stripe-changelog-endive-2026-10-28-received-credits-v2-api-2026-12-29.md"
---

## December 29, 2026 · Adds the Received Credits v2 API for tracking funds received in a financial account

Stripe’s `2026-10-28.endive` release note documents how integrations can list received credits or retrieve an existing credit to track funds received in a financial account through bank transfers or balance transfers. Separate events report funds availability, failure, return and success.

- Use `v2.money_management.received_credit.available` to identify when funds become available. The `succeeded` event reports credit success, while `failed` and `returned` report failure and return respectively.
- Check the current API version in Workbench. Upgrade to the corresponding SDK version or, without an SDK, include `Stripe-Version: 2026-10-28.endive` in requests. Upgrade webhook endpoint versions and test the integration, including Connect if used.
- The language-specific SDK instructions direct readers to perform the upgrade in Workbench after testing and allow 72 hours to roll back the API version.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-received-credits-v2-api-2026-12-29|Adds the Received Credits v2 API for tracking funds received in a financial account, December 29]] · What’s new, lines 9–21. Impact, line 25. Changes, lines 29–139. Upgrade, REST API lines 143–152 and language-specific SDK instructions lines 154–229.

## Related

[[stripe]] · [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-received-credits-v2-api-2026-12-29|December 29, 2026 · Adds the Received Credits v2 API for tracking funds received in a financial account]]


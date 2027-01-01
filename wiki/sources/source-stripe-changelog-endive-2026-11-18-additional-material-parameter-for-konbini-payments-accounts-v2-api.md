---
title: "Stripe — Adds additional material parameter for Konbini payments to the Accounts v2 API"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-accounts-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-11-18/additional-material-parameter-for-konbini-payments-accounts-v2-api"
raw_files:
  - "stripe-changelog-endive-2026-11-18-additional-material-parameter-for-konbini-payments-accounts-v2-api-2026-12-29.md"
---

## December 29, 2026 · Adds additional material parameter for Konbini payments to the Accounts v2 API

Stripe’s November 18, 2026 Endive release documents how integrations can submit supplementary information for Konbini partner rejections when creating or updating an Account through Accounts v2. The optional string `configuration.merchant.konbini_payments.additional_material` also appears on the v2 Account object.

- The v1 equivalent is `settings.konbini_payments.additional_material`. Integrations using Accounts v2 for Konbini onboarding can submit the information without switching to v1.
- For `2026-11-18.endive`, upgrade to the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-11-18.endive`. Upgrade webhook endpoint API versions and test the integration, including Connect if used.
- The SDK upgrade instructions specify a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-11-18-additional-material-parameter-for-konbini-payments-accounts-v2-api-2026-12-29|Adds additional material parameter for Konbini payments to the Accounts v2 API, December 29]] · What’s new and Impact, lines 7–13. Changes, REST API and SDK mappings, lines 15–63. Upgrade, REST API and language-specific versions, lines 65–153.

## Related

[[stripe]] · [[stripe-accounts-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-11-18-additional-material-parameter-for-konbini-payments-accounts-v2-api-2026-12-29|December 29, 2026 · Adds additional material parameter for Konbini payments to the Accounts v2 API]]


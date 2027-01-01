---
title: "Stripe — Removes deposit insurance eligibility from the create parameters for Financial Accounts"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [stripe, stripe-money-management-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/deposit-insurance-eligibility-financial-accounts-create-removal"
raw_files:
  - "stripe-changelog-endive-2026-10-28-deposit-insurance-eligibility-financial-accounts-create-removal-2026-12-29.md"
---

## December 29, 2026 · Removes deposit insurance eligibility from the create parameters for Financial Accounts

Stripe API `2026-10-28.preview` removes `storage.deposit_insurance_eligibility` from v2 Financial Account create requests. The parameter previously had no effect, and the read-only property remains available when retrieving a Financial Account.

- Remove `storage.deposit_insurance_eligibility` from create requests to avoid errors.
- Check the current API version in Workbench. Upgrade to the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-10-28.preview`.
- Upgrade webhook endpoint API versions and test against the preview, including Connect if used. The language-specific instructions call for the latest SDK and a Workbench upgrade after testing, with a 72-hour rollback window.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-deposit-insurance-eligibility-financial-accounts-create-removal-2026-12-29|Removes deposit insurance eligibility from the create parameters for Financial Accounts, December 29]] · What’s new, Why is this a breaking change? and Impact (lines 7–17), Changes (lines 19–67), Upgrade (lines 69–157).

## Related

[[stripe]] · [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-deposit-insurance-eligibility-financial-accounts-create-removal-2026-12-29|December 29, 2026 · Removes deposit insurance eligibility from the create parameters for Financial Accounts]]


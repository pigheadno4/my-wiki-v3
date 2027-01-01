---
title: "Stripe — Documents the Account Session configuration for additional embedded components"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-connect-embedded-components]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-11-18/documents-account-session-parameters-and-responses-for-additional-connect-embedded-components"
raw_files:
  - "stripe-changelog-endive-2026-11-18-documents-account-session-parameters-and-responses-for-additional-connect-embedded-components-2026-12-29.md"
---

## December 29, 2026 · Documents the Account Session configuration for additional embedded components

Stripe’s November 18, 2026 release note documents seven Account Session request parameters and three `AccountSession.components` response properties for Connect embedded components in `2026-11-18.preview`. The documentation update does not establish new component availability or account eligibility.

- The request parameters are `bills`, `business_profile_management`, `financial_account_rewards`, `financial_accounts`, `financial_accounts_transactions`, `network_cost_passthrough_report` and `recipients_list`. Consult Create an Account Session for `enabled` and `features` settings.
- The response properties are `export_tax_transactions`, `product_tax_code_selector` and `tax_threshold_monitoring`.
- Check the current API version in Workbench. Upgrade to the corresponding SDK release or, without an SDK, send `Stripe-Version: 2026-11-18.preview`. Upgrade webhook endpoint API versions and test the integration, including Connect if used.
- The language-specific SDK instructions also direct developers to perform the upgrade in Workbench and allow 72 hours to roll back the API version.

Evidence — [[raw/stripe-changelog-endive-2026-11-18-documents-account-session-parameters-and-responses-for-additional-connect-embedded-components-2026-12-29|Documents the Account Session configuration for additional embedded components, December 29]] · What’s new, lines 9–14. Changes, lines 18–64, lists response properties by API and SDK. Upgrade, lines 68–77 for REST and lines 79–154 for SDK versions and Workbench rollback.

## Related

[[stripe]] · [[stripe-connect-embedded-components]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-11-18-documents-account-session-parameters-and-responses-for-additional-connect-embedded-components-2026-12-29|December 29, 2026 · Documents the Account Session configuration for additional embedded components]]


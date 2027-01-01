---
title: "Stripe — Update a Connect Account with Accounts v1"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/accounts/update"
raw_files:
  - "stripe-api-accounts-update-2026-11-07.md"
tags: [stripe, connect, accounts-v1, connected-accounts, onboarding, payouts]
---

## Summary

Stripe's November 7, 2026 Accounts v1 reference documents `POST /v1/accounts/{id}` for updating a connected Account. The ID is required. It updates provided parameters and preserves omitted ones. The metadata example uses `Stripe-Version: 2026-10-28.endive`. The guide directs users updating their own Stripe account to the Dashboard (raw lines 5–21 and 186–189).

## Onboarding and field restrictions

For `controller.requirement_collection=application`, including Custom accounts, the reference says the platform can update account information. For Stripe-collected accounts, including Standard and Express, creating an Account Link or Account Session to start onboarding restricts later changes. It documents conditional restrictions for `business_type`, `company`, `external_account` and `individual`. It describes `tos_acceptance` updates as limited to application-collected accounts. The capability parameter is labeled optional and the accompanying text says it is required for Dashboard type `none`. A requested capability remains inactive until its requirements are provided and Stripe verifies them (raw lines 7–13, 197–213, 226–235 and 243–244).

- [[source-stripe-api-capabilities-update]] — Account Capability update endpoint.

- [[source-stripe-api-persons-update]] — Update a Person on the connected account. Person and Account fields have separate scope.

- [[source-stripe-api-tokens-create-account]] — Create an Account Token with the documented key and environment scope.

- [[source-stripe-api-tokens-create-pii]] — Separate PII Token creation and Social Security number handling.

- [[raw/stripe-changelog-2015-08-07-stripe-ensures-tos-acceptance-date-valid-timestamp-2026-11-07]] — August 2015 archived `tos_acceptance[date]` timestamp validation.

- [[source-stripe-api-accounts-object#February 2019 Account field refactor]] — 2019-02-19 archived Stripe API reference. Account legal entity, requirements and settings migration.

## Payout destinations and validation

The `external_account` parameter attaches a card or bank account for payouts. It accepts a token or a dictionary. By default, supplying one sets it as the default for its currency and deletes the previous default for that currency if present. To add a destination without replacing the existing per-currency default, Stripe directs callers to the separate bank account or card creation APIs. After an Account Link or Account Session is created, the reference limits this parameter's update to application-collected accounts (raw lines 226–229).

Success returns an Account. An unknown ID or other issue can raise an API error. Some validations instead populate `requirements.errors` without raising an error. The example shows the changed metadata alongside an Account whose charges and payouts are disabled (raw lines 24–44, 88–105 and 246–248).

- [[source-stripe-api-external-account-bank-accounts-create]] — Direct Create External Bank Account API.

- [[raw/stripe-changelog-2016-02-29-creating-updating-account-validates-postal-code-2026-11-07]] — February 2016 archived postal-code validation for legal entities during Account create or update.

## Related Pages

- [[stripe]]
- [[stripe-payouts]]
- [[source-stripe-api-accounts]] — Accounts v1 overview
- [[source-stripe-api-accounts-create]] and [[source-stripe-api-accounts-object]] — creation and response fields
- [[source-stripe-api-account-links-create]] and [[source-stripe-api-account-sessions]] — onboarding start
- [[source-stripe-accounts-v2-use-accounts-as-customers]] — Accounts v2 customer configuration

## Raw Sources

- [[raw/stripe-api-accounts-update-2026-11-07|Update an account API reference, captured 2026-11-07]]

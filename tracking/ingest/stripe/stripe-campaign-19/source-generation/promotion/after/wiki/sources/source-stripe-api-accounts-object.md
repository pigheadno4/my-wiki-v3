---
title: "Stripe — The Connect Accounts v1 Account object"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/accounts/object"
raw_files:
  - "stripe-api-accounts-object-2026-11-07.md"
tags: [stripe, connect, accounts-v1, connected-accounts, onboarding, capabilities]
---

## Summary

The November 7, 2026 Stripe reference defines the Accounts v1 `account` object. `capabilities` maps requested capability names to `active`, `inactive` or `pending`. `charges_enabled` describes whether the account can process charges. `payouts_enabled` describes whether its funds can be paid out (raw lines 167–192 and 230–234).

- [[source-stripe-api-capabilities]] — Capabilities API family.

- [[source-stripe-api-capabilities-object]] — Individual Capability object.

- [[raw/stripe-changelog-2014-11-05-2026-11-07]] — Historical 2014-11-05 release navigator and linked change notes.

## Requirements and field visibility

`details_submitted` tracks whether account details were submitted. Accounts with Stripe Dashboard access, including Standard accounts, cannot receive payouts before it is true. The guide directs accounts with false to an onboarding flow. `requirements` and `future_requirements` describe current and upcoming information to collect, verify or review and when it is due. Some requirements need a form or challenge through the Stripe Interface (raw lines 209–210, 218–219 and 233–234).

For `controller.requirement_collection=stripe`, which includes Standard and Express accounts, only subsets of `company` and `individual` are returned after an Account Link or Account Session is created. `individual` is null unless the business type is `individual`. Attached `external_accounts` are returned only when `controller.is_controller` is true. Request `groups` with the v1 `expand` parameter to get it in the response (raw lines 194–198 and 215–225).

- [[source-stripe-api-persons]] — Separate Person-object visibility and operation scope during Connect onboarding.

## Controller and the returned account type

The returned `type` enum contains `standard`, `express`, `custom` and `none`. The reference describes `none` for controller settings that do not map to a classic account type. The example illustrates that `controller.stripe_dashboard.type: express` can appear with top-level `type: none`. It also shows both enablement flags false and `requirements.disabled_reason: requirements.past_due`. These fields are example values (raw lines 25–45, 72–86, 163 and 242–250). See the separate create reference for request parameters.

## Related Pages

- [[stripe]]
- [[source-stripe-api-accounts]] — Accounts v1 operation map and field visibility
- [[source-stripe-api-accounts-create]] — controller creation parameters and capability requests
- [[source-stripe-api-account-links-create]] and [[source-stripe-api-account-sessions]] — onboarding interfaces
- [[source-stripe-api-includable-response-values]] — API v2 response shaping

## Raw Sources

- [[raw/stripe-api-accounts-object-2026-11-07|Account object reference, captured 2026-11-07]]

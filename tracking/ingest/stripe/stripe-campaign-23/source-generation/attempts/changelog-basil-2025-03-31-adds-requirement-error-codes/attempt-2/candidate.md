---
title: "Stripe — The Connect Accounts v1 Account object"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/accounts/object"
raw_files:
  - "stripe-changelog-basil-2025-03-31-adds-requirement-error-codes-2026-11-07.md"
  - "stripe-changelog-2022-08-01-error-code-invalid-tos-accounts-2026-11-07.md"
  - "stripe-changelog-2022-11-15-adds-structure-error-code-accounts-2026-11-07.md"
  - "stripe-changelog-2023-08-16-adds-director-verfication-error-accounts-2026-11-07.md"
  - "stripe-changelog-acacia-2024-09-30-additional-risk-verification-details-connected-accounts-2026-11-07.md"
  - "stripe-changelog-2019-02-19-several-fields-accounts-refactored-2026-11-07.md"
  - "stripe-api-accounts-object-2026-11-07.md"
tags: [stripe, connect, accounts-v1, connected-accounts, onboarding, capabilities]
---

## Summary

The November 7, 2026 Stripe reference defines the Accounts v1 `account` object. `capabilities` maps requested capability names to `active`, `inactive` or `pending`. `charges_enabled` describes whether the account can process charges. `payouts_enabled` describes whether its funds can be paid out (raw lines 167–192 and 230–234).

- [[source-stripe-api-capabilities]] — Capabilities API family.

- [[source-stripe-api-capabilities-object]] — Individual Capability object.

- [[raw/stripe-changelog-2014-11-05-2026-11-07]] — Historical 2014-11-05 release navigator and linked change notes.

- [[raw/stripe-changelog-2014-11-05-renames-charge-account-enabled-fields-2026-11-07]] — 2014-11-05 historical Stripe API note. Account activation status terms updated for payments and transfers.

- [[raw/stripe-changelog-2014-12-17-creating-accounts-requires-2014-12-17-version-2026-11-07]] — 2014-12-17 historical Stripe API note. Creating accounts using the API requires the 2014-12-17 version or newer.

- [[raw/stripe-changelog-2015-06-15-accounts-manual-payout-schedules-throw-error-2026-11-07]] — 2015-06-15 historical Stripe API note. Accounts on manual payout schedules now throw a new error.

- [[raw/stripe-changelog-2016-02-29-creating-updating-account-validates-postal-code-2026-11-07]] — 2016-02-29 historical Stripe API note. Creating or updating an account now validates the postal code for its legal entity.

- [[raw/stripe-changelog-2016-03-07-supported-currencies-defined-country-spec-2026-11-07]] — 2016-03-07 historical Stripe API note. Supported currencies are defined on the country spec for an account's country.

- [[source-stripe-api-accounts-update#October 2023 Account statement descriptor defaults]] — 2023-10-16 reference. October 2023 Account descriptor and card prefix defaulting.

## Requirements and field visibility

`details_submitted` tracks whether account details were submitted. Accounts with Stripe Dashboard access, including Standard accounts, cannot receive payouts before it is true. The guide directs accounts with false to an onboarding flow. `requirements` and `future_requirements` describe current and upcoming information to collect, verify or review and when it is due. Some requirements need a form or challenge through the Stripe Interface (raw lines 209–210, 218–219 and 233–234).

For `controller.requirement_collection=stripe`, which includes Standard and Express accounts, only subsets of `company` and `individual` are returned after an Account Link or Account Session is created. `individual` is null unless the business type is `individual`. Attached `external_accounts` are returned only when `controller.is_controller` is true. Request `groups` with the v1 `expand` parameter to get it in the response (raw lines 194–198 and 215–225).

- [[source-stripe-api-persons]] — Separate Person-object visibility and operation scope during Connect onboarding.

- [[raw/stripe-changelog-2015-07-13-accounts-include-verification-disabled-reason-field-2026-11-07]] — 2015-07-13 historical Stripe API note. Accounts now include the verification[disabled_reason] field to describe why they can't make transfers or charges.

- [[raw/stripe-changelog-2015-08-07-stripe-ensures-tos-acceptance-date-valid-timestamp-2026-11-07]] — 2015-08-07 historical Stripe API note. Stripe now ensures the tos_acceptance[date] field on accounts is a valid timestamp.

- [[raw/stripe-changelog-2015-10-01-accounts-include-external-accounts-field-2026-11-07]] — October 2015 archived replacement of the Account object’s `bank_accounts` property with `external_accounts`.

- [[raw/stripe-changelog-2016-02-03-accounts-only-show-country-fields-legal-entity-2026-11-07]] — February 2016 archived `legal_entity` response visibility for country-applicable or previously supplied fields.

- [[raw/stripe-changelog-2017-06-05-accounts-specify-under-review-reason-2026-11-07]] — 2017-06-05 historical Stripe API note. Accounts can now specify why an account isn't enabled with the new reason under_review.

- [[raw/stripe-changelog-2019-02-19-accounts-no-longer-provide-keys-field-2026-11-07]] — February 2019 Account creation note. The heading and Impact describe removal of `keys`, while What’s new uses rename wording. The note directs platforms to use their own key with `Stripe-Account`.

- [[raw/stripe-changelog-2019-02-19-business-details-moved-business-profile-object-2026-11-07]] — 2019-02-19 archived Stripe API reference. Account business_profile migration.

- [[raw/stripe-changelog-2019-02-19-renames-business-id-number-business-registration-number-2026-11-07]] — February 2019 archived Account `legal_entity[business_id_number]` rename to `legal_entity[business_registration_number]`.

- [[raw/stripe-changelog-2020-08-27-adds-error-codes-accounts-persons-capabilities-2026-11-07]] — 2020-08-27 archived Stripe API reference. Requirements errors on accounts, persons and capabilities.

- [[raw/stripe-changelog-2020-08-27-formats-requirements-key-persons-accounts-2026-11-07]] — 2020-08-27 archived Stripe API reference. Account requirement keys for Person fields.

- [[raw/stripe-changelog-2023-10-16-adds-account-requirement-error-accounts-2026-11-07]] — 2023-10-16 reference. Historical Account requirement error.

- [[source-stripe-api-accounts-object#September 2024 Acacia risk verification details]] — 2024-09-30.acacia reference. Acacia risk verification requirements and historical Account API scope.

### August 2022 invalid terms acceptance error

The `2022-08-01` changelog added `invalid_tos_acceptance` to the Accounts v1 `requirements.errors` array for problems with terms of service acceptance. The note does not specify which conditions trigger the code or how to resolve it. The linked Account Object reference uses `2024-06-20`; the REST upgrade pin is `2022-08-01` (Changelog raw lines 5–13 and 17–24).

See [[source-stripe-api-accounts-update#Onboarding and field restrictions|Accounts v1 Update]] for the separate `tos_acceptance` input scope. The August 2015 timestamp-validation reference above covers a distinct rule.

### November 2022 legal entity structure mismatch diagnostic

The `2022-11-15` changelog added `verification_legal_entity_structure_mismatch` to the Accounts v1 `requirements.errors` array to identify a legal entity structure mismatch during verification. The linked schema uses `2024-06-20`. The changelog leaves verification criteria, remediation and effects on Account status or payout eligibility unspecified (Changelog raw lines 5–13 and 17–24).

### August 2023 Account director verification error

API version `2023-08-16` added four director verification codes to the Accounts v1 `requirements.errors` array (Changelog raw lines 5–13 and 17–24).

- `verification_missing_directors`
- `verification_directors_mismatch`
- `verification_document_directors_mismatch`
- `verification_extraneous_directors`

The changelog links to a `2024-06-20` Account Object view. It does not specify the per-code verification criteria, remediation or account-state effects.

### September 2024 Acacia risk verification details

The `2024-09-30.acacia` changelog adds `verification_supportability` to the connected Account requirements error-code enum and classifies the addition as breaking. The error's `reason` text describes the issue for `supportability_rejection_appeal`, `business_model_verification`, `restricted_or_prohibited_industry_diligence`, or `other_supportability_inquiry`. Those names describe requirements. The code value is `verification_supportability`. The example puts the code, reason and requirement path in `requirements.errors`, with separate `disabled_reason: other` and `past_due` fields. Stripe says platforms can use the details to notify connected accounts and direct them to a form (Changelog raw lines 7–49).

The REST change table lists `requirements.errors[].code` and `future_requirements.errors[].code` for Account and external BankAccount. The Python binding row also lists Capability and Person, while the Node.js and Go rows list Account and BankAccount. These are the published REST and binding scopes. The Upgrade section separately lists the packages and pins REST to `2024-09-30.acacia` (Changelog raw lines 53–99 and 106–179). See [[source-stripe-api-changelog#Named release families and preview companions|Stripe API changelog]] for release navigation.

### March 2025 Basil requirement error codes

The `2025-03-31.basil` REST change adds four values to `requirements.errors[].code` and `future_requirements.errors[].code` on Accounts v1, [[source-stripe-api-capabilities-object|Capability]], [[source-stripe-api-persons-object|Person]] and [external BankAccount](https://docs.stripe.com/api/external_account_bank_accounts/object.md?api-version=2025-03-31.basil). The impact and examples describe the Singapore Connect requirements update. The REST table lists the object schemas separately from the examples and from the SDK tables. (Changelog raw lines 5–16, 103–147 and 155–162.)

| Error code | Dated description and example scope |
| --- | --- |
| `information_missing` | Generic missing-information diagnostic. Use that error’s `requirement` and `reason` to identify the missing information. The Singapore example asks for documentation about significant holding companies under `documents.proof_of_ultimate_beneficial_ownership.files`. |
| `invalid_signator` | Stripe could not verify the professional body that notarized a Letter of Attestation submitted as proof of ultimate beneficial ownership. |
| `verification_failed_authorizer_authority` | Stripe could not verify a designated Person’s company authority. The example associates the error with the Person token’s `.relationship.authorizer` requirement. |
| `verification_rejected_ownership_exemption_reason` | Stripe rejected the submitted exemption. The sample error refers to `company.ownership_exemption_reason`, while the ultimate beneficial ownership document is `currently_due` and is listed in `alternatives.original_fields_due`. |

Each example shows how to interpret an individual error and its requirement. It gives no blanket verification rule or account-state consequence for every resource in the schema table. See the [[source-stripe-api-changelog#Named release families and preview companions|Stripe API Changelog]]. (Changelog raw lines 16–109.)

The published Go binding table lists these values only for the external BankAccount current and future requirement-error enum rows. The REST row above applies to all four named resources. (Changelog raw lines 113–117 and 143–147.)

## February 2019 Account field refactor

The [February 19, 2019 changelog note](https://docs.stripe.com/changelog/2019-02-19/several-fields-accounts-refactored), captured November 7, 2026, replaces the Account's `legal_entity` with `individual`, `company`, and `business_type`. It replaces the `verification` hash with `requirements`. The former `verification[fields_needed]` array splits into `requirements[eventually_due]`, `requirements[currently_due]`, and `requirements[past_due]`. `verification[due_by]` becomes `requirements[current_deadline]`. The old `disabled_reason` value `fields_needed` becomes the enum value `requirements.past_due`, which is separate from the `requirements[past_due]` array (raw lines 11–15).

The note also moves the Account's behavior settings into the `settings` hash (raw lines 16–21).

| Former Account field or group | Destination in the 2019 note |
| --- | --- |
| `payout_schedule`, `payout_statement_descriptor`, `debit_negative_balances` | `settings[payouts][schedule]`, `settings[payouts][statement_descriptor]`, `settings[payouts][debit_negative_balances]` |
| `statement_descriptor` | `settings[payments][statement_descriptor]` |
| `decline_charge_on` | `settings[card_payments][decline_on]` |
| `business_logo`, `business_logo_large`, `business_primary_color` | `settings[branding][icon]`, `settings[branding][logo]`, `settings[branding][primary_color]`. The uploaded `icon` image must be square. |
| `display_name`, `timezone` | `settings[dashboard][display_name]`, `settings[dashboard][timezone]` |

The generated REST and SDK change tables link to later `2024-06-20` references. The historical REST upgrade example pins `Stripe-Version: 2019-02-19` (raw lines 29–126 and 130–137). See [[source-stripe-api-accounts-update#Onboarding and field restrictions|Accounts v1 Update]], [[source-stripe-api-v2-core-accounts-object|Accounts v2 Object]], and the [[source-stripe-api-changelog#Historical release references|Stripe API Changelog archive]] for their respective scopes.

## Controller and the returned account type

The returned `type` enum contains `standard`, `express`, `custom` and `none`. The reference describes `none` for controller settings that do not map to a classic account type. The example illustrates that `controller.stripe_dashboard.type: express` can appear with top-level `type: none`. It also shows both enablement flags false and `requirements.disabled_reason: requirements.past_due`. These fields are example values (raw lines 25–45, 72–86, 163 and 242–250). See the separate create reference for request parameters.

- [[raw/stripe-changelog-2017-05-25-accounts-specify-type-standard-express-custom-2026-11-07]] — May 2017 archived Account create requirement for `standard`, `express` or `custom`.

## Related Pages

- [[stripe]]
- [[source-stripe-api-accounts]] — Accounts v1 operation map and field visibility
- [[source-stripe-api-accounts-create]] — controller creation parameters and capability requests
- [[source-stripe-api-account-links-create]] and [[source-stripe-api-account-sessions]] — onboarding interfaces
- [[source-stripe-api-includable-response-values]] — API v2 response shaping

## Raw Sources

- [[raw/stripe-changelog-basil-2025-03-31-adds-requirement-error-codes-2026-11-07|March 2025 Basil requirement error codes changelog]]
- [[raw/stripe-changelog-2022-08-01-error-code-invalid-tos-accounts-2026-11-07|Invalid terms of service acceptance diagnostic, Accounts API 2022-08-01]]
- [[raw/stripe-changelog-2022-11-15-adds-structure-error-code-accounts-2026-11-07|Account legal entity structure verification diagnostic, API 2022-11-15]]
- [[raw/stripe-changelog-2023-08-16-adds-director-verfication-error-accounts-2026-11-07|Director verification error codes, Accounts API 2023-08-16]]
- [[raw/stripe-changelog-acacia-2024-09-30-additional-risk-verification-details-connected-accounts-2026-11-07|Acacia connected Account risk verification, API 2024-09-30.acacia]]
- [[raw/stripe-changelog-2019-02-19-several-fields-accounts-refactored-2026-11-07|February 19, 2019 Account field refactor, captured November 7, 2026]]
- [[raw/stripe-api-accounts-object-2026-11-07|Account object reference, captured 2026-11-07]]

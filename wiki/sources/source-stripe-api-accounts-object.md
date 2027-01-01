---
title: "Stripe — The Connect Accounts v1 Account object"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/accounts/object"
raw_files:
  - "stripe-api-accounts-object-2026-12-29.md"
  - "stripe-changelog-endive-2026-09-30-address-validation-cmra-registered-agents-accounts-v2-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-platform-rejection-reasons-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-shows-errors-for-eventually-due-requirements-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-07-29-accounts-v1-address-fields-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-07-29-shows-errors-for-eventually-due-requirements-2026-11-07.md"
  - "stripe-changelog-clover-2025-10-29-representative-declaration-2026-11-07.md"
  - "stripe-changelog-clover-2025-09-30-business-type-error-code-2026-11-07.md"
  - "stripe-changelog-clover-2025-09-30-expanded-risk-requirement-descriptions-2026-11-07.md"
  - "stripe-changelog-clover-2025-10-29-accounts-verification-data-error-2026-11-07.md"
  - "stripe-changelog-basil-2025-04-30-add-minority-owned-business-designation-to-business-profile-2026-11-07.md"
  - "stripe-changelog-acacia-2024-10-28-pricing-groups-account-objects-2026-11-07.md"
  - "stripe-changelog-acacia-2024-11-20-account-disabled-reason-2026-11-07.md"
  - "stripe-changelog-acacia-2024-12-18-business-profile-revenue-worker-count-2026-11-07.md"
  - "stripe-changelog-acacia-2025-01-27-directorship-declaration-2026-11-07.md"
  - "stripe-changelog-acacia-2025-01-27-ownership-exemption-reason-accounts-api-2026-11-07.md"
  - "stripe-changelog-acacia-2025-01-27-proof-of-ultimate-beneficial-ownership-document-support-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-adds-requirement-error-codes-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-availability-of-additional-kyc-data-2026-11-07.md"
  - "stripe-changelog-2022-08-01-error-code-invalid-tos-accounts-2026-11-07.md"
  - "stripe-changelog-2022-11-15-adds-structure-error-code-accounts-2026-11-07.md"
  - "stripe-changelog-2023-08-16-adds-director-verfication-error-accounts-2026-11-07.md"
  - "stripe-changelog-acacia-2024-09-30-additional-risk-verification-details-connected-accounts-2026-11-07.md"
  - "stripe-changelog-2019-02-19-several-fields-accounts-refactored-2026-11-07.md"
  - "stripe-api-accounts-object-2026-11-07.md"
tags: [stripe, connect, accounts-v1, connected-accounts, onboarding, capabilities]
---

## December 29, 2026 · The Account object

Stripe returns the Accounts v1 `requirements` and `future_requirements` fields when a Connect platform retrieves a connected account. Both fields are omitted when you retrieve your own account using your own secret or restricted key.

Both fields are nullable and describe information to collect, verify or review and when it is due. Some requirements must be completed through a form or challenge in the Stripe Interface. Do not interpret omitted fields on an own-account retrieval as evidence that all requirements are resolved.

On November 7, 2026, the reference described both nullable requirement fields and their resolution process without specifying retrieval scope (lines 218–219 and 233–234). On December 29, 2026, it retained those descriptions and explicitly distinguished platform retrieval of a connected account from retrieval of your own account with your own secret or restricted key (lines 218–219 and 233–234). The captures establish a documentation clarification without dating a runtime change.

Evidence — [[raw/stripe-api-accounts-object-2026-12-29|The Account object, December 29]] · Attributes, lines 188–192, 218–219 and 230–234.

Related — [[stripe]] · [[stripe-connect-accounts]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[source-stripe-api-accounts-update#March 2025 Basil Hosted Invoice Page payment method saving]] — 2025-03-31.basil reference. Accounts v1 control for saving payment methods after one-time hosted invoice payments.

- [[source-stripe-nz-becs-debit#March 2025 Basil New Zealand BECS Debit API support]] — 2025-03-31.basil reference. New Zealand BECS Debit historical API and capability additions.

- [[source-stripe-payouts#June 2025 Basil flexible payout schedules]] — 2025-06-30.basil reference. Accounts v1 monthly and weekly multiple payout day fields.

- [[source-stripe-paypay#August 2025 Basil PayPay Accounts v1 onboarding]] — 2025-08-27.basil reference. PayPay merchant settings and capability additions for Accounts v1.

- [[source-stripe-api-capabilities#April 2026 Dahlia app distribution capability]] — 2026-04-22.dahlia reference. Dated app distribution capability and exact Account coverage.

- [[source-stripe-sepa-debit#September 2026 Endive SEPA Debit Accounts settings]] — September Endive documents shared Creditor ID readback and Accounts v1 Create settings.

## Requirements and field visibility

`details_submitted` tracks whether account details were submitted. Accounts with Stripe Dashboard access, including Standard accounts, cannot receive payouts before it is true. The guide directs accounts with false to an onboarding flow. `requirements` and `future_requirements` describe current and upcoming information to collect, verify or review and when it is due. Some requirements need a form or challenge through the Stripe Interface (raw lines 209–210, 218–219 and 233–234).

For `controller.requirement_collection=stripe`, which includes Standard and Express accounts, only subsets of `company` and `individual` are returned after an Account Link or Account Session is created. `individual` is null unless the business type is `individual`. Attached `external_accounts` are returned only when `controller.is_controller` is true. Request `groups` with the v1 `expand` parameter to get it in the response (raw lines 194–198 and 215–225).

- [[source-stripe-api-accounts-object#October 2024 Acacia Account pricing groups]] — Historical Acacia pricing group assignments and readback.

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

- [[raw/stripe-changelog-basil-2025-04-30-us-cfpb-2026-11-07]] — 2025-04-30.basil reference. Dated business registration_date in Accounts v1 and Account Token Create.

- [[source-stripe-connect-account-emails-config#November 2026 Connect account emails]] — Dated Connect platform configuration for Stripe account emails.

- [[source-stripe-api-accounts-update#November 2026 Connect W-8 and W-9 requirements guide]] — Dated Connect guide for additional US tax verification.

- [[source-stripe-connect-api-onboarding#November 2026 Connect API onboarding]] — Dated guide for API-based connected account onboarding.

- [[source-stripe-api-accounts#November 2026 legacy Custom onboarding choices]] — Dated legacy Custom hosted, embedded and API onboarding comparison.

- [[raw/stripe-connect-dashboard-filters-2026-11-07]] — Exact November Connect Dashboard filter guide.

- [[source-stripe-connect-dashboard-managing-individual-accounts#November 2026 Connect Dashboard individual account management]] — Dated individual account management, identity review and Dashboard operations.

- [[source-stripe-connect-dashboard-review-actionable-accounts#November 2026 Connect actionable account review]] — Dated Connect Dashboard account review and regional verification windows.

- [[source-stripe-connect-handle-verification-updates#November 2026 Connect verification updates]] — Dated handling of verification updates and readiness changes.

- [[source-stripe-connect-handling-api-verification#November 2026 Connect API verification handling]] — Dated Accounts API verification requirements and remediation.

- [[source-stripe-connect-identity-verification#November 2026 Connect identity verification]] — Dated Connect identity collection and verification routes.

### October 2024 Acacia Account pricing groups

The `2024-10-28.acacia` changelog adds `groups` to the connected Account object and the Accounts v1 [[source-stripe-api-accounts-create|Create]] and [[source-stripe-api-accounts-update|Update]] requests. After setting up pricing groups in Connect platform pricing tools, platforms can use the API to assign a connected account to a pricing group and read its membership. Use the separate November 2026 response guidance above for expansion. The changelog gives no nested membership schema or account-specific eligibility rules (changelog raw lines 5–21, 65–72).

SDK binding names and listed surfaces vary (changelog raw lines 23–61). See the [[source-stripe-api-changelog#Named release families and preview companions|API changelog]] for release navigation.

- [[source-stripe-connect-platform-pricing-tools-pricing-groups#November 2026 Connect platform pricing groups]] — Connect Platform Pricing Tool account grouping and pricing assignment.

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

### September 2025 Clover risk review and legal hold requirements

The September 30, 2025 Clover note describes connected-account risk requirements as `<id>.<requirement_description>.<resolution_path>`. The new descriptions are `legal_hold`, `pep_review`, and `sanctions_review`. The mapping gives PEP and sanctions reviews the `support` suffix. Their requirements appear in `pending_verification` while Stripe reviews them without requiring user action. `legal_hold` uses `notice` when the associated error gives additional information and `support` when it does not. Resolving a legal hold can involve remitting funds to a third party (changelog raw lines 9–33).

The two truncated Accounts v1 examples show `payouts_enabled=false`. The legal hold example gives `requirements.past_due` as `disabled_reason` and places a `.legal_hold.notice` requirement in the due lists. The PEP and sanctions example gives `requirements.pending_verification`, lists both `support` paths there, and shows an empty `errors` array (changelog raw lines 35–88).

> [!warning] Contradiction
> The prose and mapping name `external_hold`, but the v1 legal-hold example and REST change row list `external_request`. The example spells the error’s requirement ID `interv_def456`, while the due lists use `interv_def789`. The old requirement descriptions in prose are `other_supportability_inquiry` and `other_compliance_inquiry`, while the table’s old paths use `other_supportability_request`. The capture leaves the runtime error code and prior literal unresolved (changelog raw lines 9–33, 44–59 and 98–100).

The REST enum labels for `external_request` include Account, BankAccount, Capability, and Person current- and future-requirement errors. Their URLs all target customer BankAccount anchors. Go lists only BankAccount bindings, and Ruby, Java, and .NET are marked unaffected in Changes. These labels give no runtime behavior for the other resources. The direct API upgrade uses `Stripe-Version: 2025-09-30.clover`. See the [[source-stripe-api-changelog#Named release families and preview companions|API changelog]] for release navigation.

### November 2024 Acacia Account disabled reason types

The `2024-11-20.acacia` changelog changes the Accounts v1 response fields `requirements.disabled_reason` and `future_requirements.disabled_reason` from string to enum. Stripe describes a finite set of existing reasons and explicitly says this release adds no new reasons (changelog raw lines 5–24, 62–69).

The Python binding table gives the release's literal values. The Node.js and Go tables list enum typing for both fields. Use those SDK rows for their respective type definitions. This is separate from the `requirements.errors[].code` changes above (changelog raw lines 26–58).

### September 2026 Endive platform account rejection reasons

The September 30, 2026 Endive release changes `requirements.disabled_reason` and `future_requirements.disabled_reason` on the v1 Account object for platform-initiated rejections. Update matching logic to handle the new reasons (changelog raw lines 9–21).

| Earlier platform-rejection value | Endive platform-rejection value |
| --- | --- |
| `rejected.fraud` | `rejected.platform_fraud` |
| `rejected.terms_of_service` | `rejected.platform_terms_of_service` |
| `rejected.other` | `rejected.platform_other` |

The REST change table also lists `account.updated`. The SDK Changes sections are marked unaffected. The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive` and separately direct users to upgrade webhook endpoint versions (raw lines 25–72). This mapping is for rejections initiated by a platform. The note gives no complete Stripe-originated reason list, event payload or delivery timing, or backfill behavior. See the [separate fraud-reason changelog](https://docs.stripe.com/changelog/endive/2026-09-30/updated-reject-reason-codes.md) for navigation.

- [[source-stripe-api-account-reject#September 2026 Endive Account Reject reason migration]] — 2026-09-30.endive reference. Versioned Account Reject request reasons and their related Account object history.

### December 2024 Acacia optional business profile response fields

The `2024-12-18.acacia` REST changelog changes `business_profile.annual_revenue` and `business_profile.estimated_worker_count` from required to optional on responses that return the Accounts v1 Account object. Previously the fields could be `null` or have a value. The release's `undefined` wording describes the added possibility of omission, distinct from explicit JSON `null`. Handle absent, null and populated fields. The note gives no conditions for which callers see them and lists no Create or Update request change (changelog raw lines 5–25, 59–66).

The Node.js change table lists the same optionality. The other SDK change sections list no binding change. The package upgrade instructions are separate (changelog raw lines 27–55, 70–145).

### April 2025 Basil Account business ownership designations

The April 30 release pins `Stripe-Version: 2025-04-30.basil`. Its REST table adds list-valued `business_profile.minority_owned_business_designation` to the Accounts v1 [[source-stripe-api-accounts-create|Create]] and [[source-stripe-api-accounts-update|Update]] inputs and the Account object. It lists five values: `women_owned_business`, `lgbtqi_owned_business`, `minority_owned_business`, `none_of_these_apply` and `prefer_not_to_answer`. The connected Account example supplies the first two values together. The capture gives no general requiredness, permitted value combinations or validation error contract (changelog raw lines 9–26, 34–38 and 82–89).

Stripe describes the addition in the context of demographic information for US small-business financing and says its financial partners will report anonymized information to the CFPB. That is the release’s dated reporting description. The API rows alone do not determine an account’s eligibility or establish broader disclosure or retention rules. SDK coverage varies by binding (changelog raw lines 11, 28–30 and 40–78). See [[source-stripe-api-changelog#Named release families and preview companions|Basil release navigation]].

### January 2025 Acacia directorship declaration

The `2025-01-27.acacia` changelog describes a directorship declaration for applicable accounts in certain countries. Add all directors as Persons first. Then attest that the list is current and correct with `company.directorship_declaration.ip` and `.date`, plus optional `.user_agent`, using the values from the time of attestation. Stripe may ask for a new declaration if it detects a discrepancy, by returning the IP and date requirements in the Account's `requirements`. The note gives no country list or proof of completed verification (changelog raw lines 5–29, 79–86).

The example submits the declaration to an existing connected Account. The REST table lists Accounts v1 Create and [[source-stripe-api-accounts-update#Onboarding and field restrictions|Update]] company inputs, the Account's company response and Account Token Create `account.company` (changelog raw lines 17–22, 33–37). See [[source-stripe-api-persons-object|Person relationships]] and the [[source-stripe-api-changelog#Named release families and preview companions|API changelog]] for related routes.

### January 2025 Acacia ownership exemption reason

In `2025-01-27.acacia`, the REST change table adds `ownership_exemption_reason` to the Accounts v1 `company` inputs for Create and [[source-stripe-api-accounts-update#Onboarding and field restrictions|Update]], the Account object’s `company` field, and Account Token Create’s `account.company` input. The example sets `company[ownership_exemption_reason]` on a connected account. (Changelog raw lines 9, 22–25, 42–46 and 86–95.)

At that release, eligible accounts received the `ownership_exemption_reason` requirement in `requirements`. For eligible accounts, submitting the reason removes the standard ultimate beneficial ownership requirements and verifications from the account and starts verification of the exemption. Stripe might contact the account or the platform for additional documentation. If the exemption verification fails, the requirement receives `verification_rejected_ownership_exemption_reason` and the account must complete standard beneficial ownership verification. (Changelog raw lines 11–17, 28 and 36–38.)

The changelog lists `qualified_entity_exceeds_ownership_threshold` (one or more qualifying entities own a significant share) and `qualifies_as_financial_institution`. It limits support by country and gives Singapore as an example: government entities, public companies or financial institutions together must own at least 75% for the threshold reason. The example is country-specific. See the [[source-stripe-api-changelog#Named release families and preview companions|Stripe API Changelog]] for release navigation. (Changelog raw lines 17–20 and 28–34.)

### January 2025 Acacia beneficial ownership document

The `2025-01-27.acacia` changelog introduces the `proof_of_ultimate_beneficial_ownership` document type to identify the ultimate beneficial owners of a business for KYC. The note describes significant control or ownership and uses 25% or more ownership for most businesses. It also describes verifying the significant owners of holding companies that have significant ownership of the business. (Changelog raw lines 5–13 and 79–86.)

Support varies by country. Accounts that can use the document type receive the `proof_of_ultimate_beneficial_ownership` requirement in the Account `requirements` field. Choose a qualifying document from the [country-specific verification document list](https://docs.stripe.com/acceptable-verification-documents.md). Upload the file first, then attach its file ID in `documents[proof_of_ultimate_beneficial_ownership][files][]` as shown in the Update example. Stripe describes this as an alternative way to provide ownership evidence when the existing KYC fields may be insufficient, for example with complex or foreign holding-company structures. (Changelog raw lines 15–29.)

The REST change table lists the `documents` inputs of [[source-stripe-api-accounts-create#Controller, capabilities, and field update restrictions|Accounts v1 Create]] and [[source-stripe-api-accounts-update#Onboarding and field restrictions|Accounts v1 Update]]. The Account’s requirement is separate from those write parameters. The changelog gives no universal country list or guarantee that submitting a document completes verification. See the [[source-stripe-api-changelog#Named release families and preview companions|Stripe API Changelog]] for release navigation. (Changelog raw lines 15–17 and 31–37.)

- [[source-stripe-api-accounts-update#December 2025 Clover Accounts v1 digital attestation]] — 2025-12-15.clover reference. Dated digital attestation inputs and response scope for Accounts v1.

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

### March 2025 Basil read-only KYC fields

In `2025-03-31.basil`, Stripe says all platforms have read-only access to the listed Accounts v1 KYC fields regardless of `controller.requirement_collection`. This is an enumerated read-access change. The general Account reference above still describes subsets of `company` and `individual` for Stripe-collected requirements after onboarding starts. The Basil note gives no write access, guaranteed non-null values or visibility for unlisted data. (Changelog raw lines 5–41 and 45–52.)

| Resource or branch | Fields listed in the Basil note |
| --- | --- |
| Account | `business_type` |
| `company` | `name`, `name_kana`, `name_kanji`, `structure` |
| `individual` and the separate [[source-stripe-api-persons-object\|Person object]] | Both lists name `id`, `object`, `created`, `email`, `first_name`, `first_name_kana`, `first_name_kanji`, `last_name`, `last_name_kana`, `last_name_kanji`, `full_name`, `full_name_aliases`, and `relationship`. |

See [[source-stripe-api-accounts|Accounts v1 API]] for the operation map and the [[source-stripe-api-changelog#Named release families and preview companions|Stripe API Changelog]] for release navigation. (Changelog raw lines 9–41.)

- [[source-stripe-api-account-links-create#November 2026 legacy Standard Connect onboarding]] — Legacy Standard connected account onboarding, account access and redirect behavior.

### September 2025 Clover business type verification error

The September 30, 2025 Clover change adds `unsupported_business_type` when the merchant’s country does not support the supplied business type. The illustrated Accounts v1 GET shows `business_type` in `currently_due` and in the error’s `requirement`. Stripe directs integrations to use a valid business type and company structure on [[source-stripe-api-accounts-create#Controller, capabilities, and field update restrictions|Account Create]] or to correct an existing account through [[source-stripe-api-accounts-update#Onboarding and field restrictions|Account Update]]. In the Netherlands Custom example, the test request sets `business_type=company` and `company[structure]=sole_proprietorship`. The illustrated update clears that requirement and its error. The example supplies no country matrix, general authority to edit the fields, or onboarding or payout result.

The REST row lists `requirements.errors[].code` and `future_requirements.errors[].code` for Account, [[source-stripe-api-capabilities-object|Capability]], [[source-stripe-api-persons-object|Person]], and BankAccount. The overview links to the external BankAccount object. All eight REST enum labels link to customer BankAccount anchors instead. See [[source-stripe-api-external-account-bank-accounts-create|external BankAccount operations]] for related navigation. Go lists only BankAccount bindings, and Ruby, Java, and .NET are marked unaffected in Changes. The direct API upgrade pins `Stripe-Version: 2025-09-30.clover`. See the [[source-stripe-api-changelog#Named release families and preview companions|API changelog]] for release navigation.

- [[source-stripe-connect-identity-verification#Set business type and structure]] — The November verification guide records country-specific government-entity wording and its unresolved applicability.

### October 2025 preview Account verification data error

The October 29, 2025 preview adds `verification_data_not_found` to connected Account `requirements.errors`. It means Stripe could not look up business or person information using the submitted data. The note gives a tax ID and legal entity name as an example and says the information may be unavailable or entered incorrectly. Prompt the connected account to confirm the data before proceeding. Stripe says it always provides alternate verification methods in the described case where the data is correct but unavailable in a registry. Integrations that validate against a fixed list of codes may need to handle the new value.

The REST row labels `requirements.errors[]` and `future_requirements.errors[]` for Account, BankAccount, [[source-stripe-api-capabilities-object|Capability]], and [[source-stripe-api-persons-object|Person]], while all eight links lead to customer BankAccount anchors. The connected-account prose and the broader schema labels give separate evidence. Go lists only BankAccount enum bindings, and Ruby, Java, and .NET are marked unaffected in Changes. The direct API upgrade uses `Stripe-Version: 2025-10-29.preview`. The release gives no response fixture, registry coverage, list of alternative methods, or account status transition. See the [[source-stripe-api-changelog#Named release families and preview companions|API changelog]].

### October 2025 Clover Accounts v1 representative declaration

The October 29, 2025 Clover changelog records a company’s attestation of its authorized Accounts v1 representative, the one person designated to manage the account and identified through Person `relationship.representative`. Stripe describes collecting and verifying information against government records in certain countries. When an Account needs this attestation, its `requirements` names `company.representative_declaration.ip` and `.date`. The connected Account Update example submits both and `.user_agent`. The example does not establish that the user agent is always required, a country list, or a completed verification. (Changelog raw lines 9–29.)

The REST table adds `representative_declaration` to Account Create and [[source-stripe-api-accounts-update#Onboarding and field restrictions|Update]] company inputs, the Account object’s company response, and [[source-stripe-api-tokens-create-account#Purpose and key scope|Account Token Create]] under `account.company`. Go and .NET list object, Update-linked, and Token bindings. The field matrix does not establish which Account updates a caller is authorized to make. The direct REST upgrade pins `Stripe-Version: 2025-10-29.clover`. See [[source-stripe-api-persons-object#Identity and scoped fields|Person identity and relationships]], the separate [[source-stripe-api-persons-object#November 2024 Acacia Person authorizer relationship|Person authorizer role]] and the [[source-stripe-api-changelog#2025-10-29.clover change notes|October Clover release section]]. This declaration has its own requirements and operation scope, separate from the directorship and beneficial ownership entries above and the [[source-stripe-api-v2-core-accounts-object#October 2025 preview Accounts v2 representative attestation|Accounts v2 preview attestation]]. (Changelog raw lines 33–90.)

### July 2026 Dahlia Singapore Accounts v1 company addresses

The July 29, 2026 Dahlia changelog adds two standard address objects to Accounts v1 `company`. `principal_place_of_business` is the primary location where the company operates. `administrative_address` is its administrative or mailing address and can differ from its principal place of business. Stripe directs integrations using API-based onboarding for Singapore connected accounts to pass the fields when creating or updating an Account (changelog raw lines 9–18).

The REST table lists `company` on [[source-stripe-api-accounts-create#Controller, capabilities, and field update restrictions|Account Create]] and [[source-stripe-api-accounts-update#Onboarding and field restrictions|Update]] and on the returned Account object. It separately lists `account.company` on [[source-stripe-api-tokens-create-account#Purpose and key scope|Account Token Create]]. The Go and .NET tables lack an independently listed Update binding. Direct REST upgrade uses `Stripe-Version: 2026-07-29.dahlia` (changelog raw lines 22–76).

The note gives no address subfield schema, universal requiredness, validation errors, enforcement date or verification outcome. The linked Singapore requirements program has separate implementation guidance. See [[source-stripe-api-v2-core-accounts-object#July 2026 Dahlia Singapore Accounts v2 additional addresses|the separately documented Accounts v2 addition]] and [[source-stripe-api-changelog#Named release families and preview companions|API changelog navigation]].

### July 2026 preview eventually due requirement errors

The July 29, 2026 preview allows validation and verification errors for `eventually_due` requirements in both `requirements.errors` and `future_requirements.errors` on Account, Person and Capability. `account.updated`, `person.updated` and `capability.updated` can include these errors in their corresponding object payloads. Stripe describes this as breaking because those arrays previously reported errors only for currently or past-due requirements. Consumers should handle errors whose `requirement` also appears in `eventually_due`. The error’s presence alone does not make the requirement currently due. (Changelog raw lines 9–29.)

The SDK change sections list no binding changes. The direct REST pin is `Stripe-Version: 2026-07-29.preview`. The capture gives no new error codes, example payload, deadlines, backfill or delivery timing. See [[source-stripe-api-persons-object#Requirements and verification|Person requirements]] and [[source-stripe-api-capabilities-object#Overview|Capability object]]. (Changelog raw lines 9–70.)

### September 2026 Endive Accounts address diagnostics

The September 30, 2026 Endive release adds two requirement error codes for address validation. Stripe warns that strict enum matching may fail on the new values (changelog raw lines 9–22).

- `invalid_address_cmra_address` identifies a Commercial Mail Receiving Agency (CMRA) or virtual mailbox address. The account holder must update the address.
- `invalid_address_registered_agent_address` identifies a registered agent address. The account holder can update the address or upload proof of address.

The REST table lists both `requirements.errors[].code` and `future_requirements.errors[].code` for v1 Account, BankAccount, Capability and Person. The BankAccount links use customer bank account references. The [[source-stripe-api-v2-core-accounts-object#Requirements and examples|Accounts v2]] paths have an extra level: `requirements.entries[].errors[].code` and `future_requirements.entries[].errors[].code`. Python, PHP and Node.js list the full set, Go lists v1 BankAccount and v2 Account bindings, and Ruby, Java and .NET are marked unaffected (raw lines 22–66).

The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive` (raw lines 70–77). The release leaves address detection, applicable jurisdictions, proof-document criteria and verification outcomes unspecified. See [address validation for commercial compliance](https://docs.stripe.com/issuing/commercial-compliance/address-validation.md) for the separate integration guide.

### September 2026 Endive eventually due requirement errors

The September 30, 2026 stable Endive changelog says validation and verification errors for `eventually_due` requirements can appear in `requirements.errors` and `future_requirements.errors` on Account, [[source-stripe-api-persons-object#Requirements and verification|Person]], and [[source-stripe-api-capabilities-object#Overview|Capability]]. The arrays previously reported errors only for currently or past-due requirements. Handle an error whose `requirement` also appears in `eventually_due`. The visibility change does not set an immediate deadline. The REST table lists all six object paths and the changed `account.updated`, `capability.updated`, and `person.updated` events (Endive changelog raw lines 9–29).

All seven SDK change sections mark their binding unaffected. Direct REST uses `Stripe-Version: 2026-09-30.endive` and the upgrade separately addresses webhook endpoint versions. Keep the [[#July 2026 preview eventually due requirement errors|July preview]] scoped to its own version. The stable capture gives no new error codes, example event body, deadline or backfill rules, delivery timing, or event ordering (Endive changelog raw lines 31–68).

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

- [[raw/stripe-api-accounts-object-2026-12-29|December 29, 2026 · The Account object]]

- [[raw/stripe-changelog-endive-2026-09-30-address-validation-cmra-registered-agents-accounts-v2-2026-11-07|September 2026 Endive Accounts address diagnostics]]
- [[raw/stripe-changelog-endive-2026-09-30-platform-rejection-reasons-2026-11-07|September 2026 Endive platform account rejection reasons]]
- [[raw/stripe-changelog-endive-2026-09-30-shows-errors-for-eventually-due-requirements-2026-11-07|September 30, 2026 Endive eventually due requirement errors changelog]]
- [[raw/stripe-changelog-dahlia-2026-07-29-accounts-v1-address-fields-2026-11-07|July 2026 Dahlia Singapore Accounts v1 company addresses changelog]]
- [[raw/stripe-changelog-dahlia-2026-07-29-shows-errors-for-eventually-due-requirements-2026-11-07|July 29, 2026 preview eventually due requirement errors changelog]]
- [[raw/stripe-changelog-clover-2025-10-29-representative-declaration-2026-11-07|October 29, 2025 Clover Accounts v1 representative declaration changelog]]
- [[raw/stripe-changelog-clover-2025-09-30-business-type-error-code-2026-11-07|September 30, 2025 Clover business type verification error changelog]]
- [[raw/stripe-changelog-clover-2025-09-30-expanded-risk-requirement-descriptions-2026-11-07|September 30, 2025 Clover risk review and legal hold changelog]]
- [[raw/stripe-changelog-clover-2025-10-29-accounts-verification-data-error-2026-11-07|October 29, 2025 preview Account verification data error changelog]]
- [[raw/stripe-changelog-basil-2025-04-30-add-minority-owned-business-designation-to-business-profile-2026-11-07|April 30, 2025 Basil Account ownership designations changelog]]
- [[raw/stripe-changelog-acacia-2024-10-28-pricing-groups-account-objects-2026-11-07|Connected Account pricing groups, 2024-10-28.acacia]]
- [[raw/stripe-changelog-acacia-2024-11-20-account-disabled-reason-2026-11-07|Account disabled reason enums, 2024-11-20.acacia]]
- [[raw/stripe-changelog-acacia-2024-12-18-business-profile-revenue-worker-count-2026-11-07|Account business profile revenue and worker count, 2024-12-18.acacia]]
- [[raw/stripe-changelog-acacia-2025-01-27-directorship-declaration-2026-11-07|Connected Account directorship declaration, 2025-01-27.acacia]]
- [[raw/stripe-changelog-acacia-2025-01-27-ownership-exemption-reason-accounts-api-2026-11-07|January 2025 Acacia ownership exemption reason changelog]]
- [[raw/stripe-changelog-acacia-2025-01-27-proof-of-ultimate-beneficial-ownership-document-support-2026-11-07|January 2025 Acacia beneficial ownership document changelog]]
- [[raw/stripe-changelog-basil-2025-03-31-adds-requirement-error-codes-2026-11-07|March 2025 Basil requirement error codes changelog]]
- [[raw/stripe-changelog-basil-2025-03-31-availability-of-additional-kyc-data-2026-11-07|March 2025 Basil read-only KYC fields changelog]]
- [[raw/stripe-changelog-2022-08-01-error-code-invalid-tos-accounts-2026-11-07|Invalid terms of service acceptance diagnostic, Accounts API 2022-08-01]]
- [[raw/stripe-changelog-2022-11-15-adds-structure-error-code-accounts-2026-11-07|Account legal entity structure verification diagnostic, API 2022-11-15]]
- [[raw/stripe-changelog-2023-08-16-adds-director-verfication-error-accounts-2026-11-07|Director verification error codes, Accounts API 2023-08-16]]
- [[raw/stripe-changelog-acacia-2024-09-30-additional-risk-verification-details-connected-accounts-2026-11-07|Acacia connected Account risk verification, API 2024-09-30.acacia]]
- [[raw/stripe-changelog-2019-02-19-several-fields-accounts-refactored-2026-11-07|February 19, 2019 Account field refactor, captured November 7, 2026]]
- [[raw/stripe-api-accounts-object-2026-11-07|Account object reference, captured 2026-11-07]]

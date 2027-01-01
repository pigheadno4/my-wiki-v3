---
title: "Stripe — Update a Connect Account with Accounts v1"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/accounts/update"
raw_files:
  - "stripe-connect-additional-verifications-us-w8-w9-2026-12-29.md"
  - "stripe-connect-additional-verifications-us-w8-w9-2026-11-07.md"
  - "stripe-changelog-clover-2025-12-15-accounts-digital-attestation-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-hosted-payment-method-save-2026-11-07.md"
  - "stripe-changelog-basil-2025-06-30-accounts-proof-of-address-2026-11-07.md"
  - "stripe-changelog-2023-10-16-auto-populates-statement-descriptor-accounts-2026-11-07.md"
  - "stripe-api-accounts-update-2026-11-07.md"
tags: [stripe, connect, accounts-v1, connected-accounts, onboarding, payouts]
---

## December 29, 2026 · W-8 and W-9 additional verifications

Platforms can use Accounts v1 to require a connected account to certify tax documentation and configure when Stripe disables payouts or both payouts and payments if the requirement remains unmet. The December 29, 2026 guide limits this workflow to private preview for US businesses and excludes Accounts v2.

- Request access through the Stripe account team or Stripe Sales. Set `additional_verifications.us_w8_or_w9.requested=true` on Account Create or Update. Set it to `false` on Update to remove the requirement. The December Retrieve examples show `us_w8_or_w9_tax_form` in both account and additional-verification requirements, with `status=unverified` and `disabled_reason=requirements.past_due`.
- Non-US taxpayers use W-8. Standard W-8 supports income types and treaty claims, while substitute W-8 collects basic details and is recommended for most platforms. Stripe checks US taxpayers’ W-9 TINs against IRS records. A failed check makes `individual.id_number` or `company.tax_id` due according to business type. Monitor `account.updated` for TIN status. Repeated Account retrieval is unreliable and risks rate limiting.
- Set `upfront`, `time_limits` or `volume_limits` separately or together. A new limit replaces previous limits. Combined limits can trigger independently. In the three-trigger example, missing documentation disables payouts at 600 USD in payment volume and both payments and payouts at 3,000 USD or 60 days of account age. Stripe acts on the first trigger, and providing a form satisfies all triggers in that example.
- Connected accounts can complete forms in the Express Dashboard if they have access. Otherwise, platforms can direct users to Connect Onboarding. The guide points to separate Dashboard instructions for enabling collection and setting defaults. The W-9 test TIN `000000000` is for sandbox testing.

On November 7, 2026, the typed and typeless Retrieve examples used `tax_info.verification.document` in `currently_due`, `eventually_due` and `past_due` at both requirement levels. On December 29, 2026, they use `us_w8_or_w9_tax_form` in the same arrays. The illustrated unverified status and past-due reason remain unchanged (both captures, lines 92–139 and 151–198). Both standard W-8 Create examples replace `services_compensation` with `royalties_patents` as the second income type, retaining `royalties_copyrights` first (both captures, lines 436–438 and 456–458). These edits change the examples without establishing a runtime migration or removal of an API value. November explicitly said Stripe automatically emailed Express Dashboard accounts about requirements and showed a Dashboard setup sequence selecting **New accounts only** (lines 465–472 and 488–497). December retains Express form completion, omits the notification statement and links to separate instructions for enabling collection and setting defaults (lines 465–472 and 488–490). The omissions establish neither that emails stopped nor that automatic collection defaults changed. Both captures retain the `account.updated` advice and the warning against repeated retrieval (line 254).

Evidence — [[raw/stripe-connect-additional-verifications-us-w8-w9-2026-12-29|W-8 and W-9 additional verifications, December 29]] · December 29, 2026 lines 7–22 for preview and taxpayer scope, 32–223 for Accounts v1 requests and status examples, 225–254 for W-8 configuration and W-9 TIN checks, 256–420 for enforcement, 422–461 for standard W-8 income examples and 463–506 for collection, webhooks and sandbox testing.

Related — [[stripe]] · [[stripe-tax-reporting-forms]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[source-stripe-api-accounts-object#August 2022 invalid terms acceptance error]] — 2022-08-01 reference. Historical Account terms-acceptance error code.

- [[source-stripe-api-accounts-object#October 2024 Acacia Account pricing groups]] — 2024-10-28.acacia reference. Connected Account pricing group assignment and readback.

- [[source-stripe-api-accounts-object#January 2025 Acacia directorship declaration]] — 2025-01-27.acacia reference. Versioned directorship declaration fields in Accounts v1.

- [[source-stripe-api-accounts-object#January 2025 Acacia ownership exemption reason]] — 2025-01-27.acacia reference. Accounts v1 ownership exemption reason and verification scope.

- [[source-stripe-api-accounts-object#January 2025 Acacia beneficial ownership document]] — 2025-01-27.acacia reference. Accounts v1 proof_of_ultimate_beneficial_ownership request fields.

- [[source-stripe-api-accounts-object#April 2025 Basil Account business ownership designations]] — 2025-04-30.basil reference. Accounts v1 business-profile ownership designation fields.

- [[raw/stripe-changelog-basil-2025-05-28-adds-pix-capability-for-us-sellers-2026-11-07]] — 2025-05-28.basil reference. Historical US Connect Pix capability request for Brazilian buyer coverage.

- [[source-stripe-paypay#August 2025 Basil PayPay Accounts v1 onboarding]] — 2025-08-27.basil reference. PayPay merchant settings and capability additions for Accounts v1.

- [[source-stripe-api-accounts-object#September 2025 Clover business type verification error]] — 2025-09-30.clover reference. Dated business type verification error and REST and SDK coverage.

- [[source-stripe-api-accounts-object#October 2025 Clover Accounts v1 representative declaration]] — 2025-10-29.clover reference. Dated Accounts v1 representative declaration and exact REST scope.

- [[source-stripe-paypay#January 2026 preview PayPay Accounts v1 onboarding parameters]] — 2026-01-28.preview reference. Dated PayPay accounts onboarding fields and scope.

- [[source-stripe-api-capabilities#April 2026 Dahlia app distribution capability]] — 2026-04-22.dahlia reference. Dated app distribution capability and exact Account coverage.

- [[source-stripe-api-accounts-object#July 2026 Dahlia Singapore Accounts v1 company addresses]] — 2026-07-29.dahlia reference. Dated Singapore Accounts v1 company address fields and API scopes.

- [[source-stripe-connect-dashboard#November 2026 Connect Dashboard status badges and branding]] — Dated Dashboard badges, review status and branding controls.

- [[source-stripe-connect-setting-mcc#November 2026 Connect merchant category codes]] — Connect merchant category codes, platform updates and collection responsibility.

- [[source-stripe-connect-update-verified-information#November 2026 Connect verified information updates]] — Dated updates to verified connected account identities and associated requirements.

- [[source-stripe-connect-api-onboarding#November 2026 connected account service agreement updates]] — Platform-collected acceptance and reacceptance with v1 disclosure requirements.

- [[source-stripe-issuing-connect-inactive-accounts-management]] — November 2026 Stripe guide — Inactive connected accounts offboarding.

### October 2023 Account statement descriptor defaults

For API version `2023-10-16`, the Accounts changelog says that when the statement descriptor is unset, Stripe defaults it from the first eligible field supplied in this priority order (Changelog raw lines 9–17 and 21–28).

1. `business_profile.name`
2. `business_profile.url`
3. `company.name`, or `individual.first_name` and `individual.last_name`, depending on `business_type`

The default requires a supplied field from that list. For existing accounts, the note says the change applies only when a dependent field is updated. `settings.card_payments.statement_descriptor_prefix` defaults to a shortened `settings.payments.statement_descriptor` whenever that descriptor is explicitly updated or defaulted. See the separate [[source-stripe-api-accounts-create|Account Create]] and [[source-stripe-api-accounts-object|Account Object]] references for creation and returned fields.

- [[source-stripe-connect-charges#November 2026 Connect statement descriptor resolution]] — Connect statement descriptor account resolution and dynamic suffix fields.

- [[source-stripe-get-started-account-statement-descriptors#November 2026 Stripe account statement descriptors]] — Direct-account descriptor validation, payment and subscription precedence and Japanese script scope.

### March 2025 Basil Hosted Invoice Page payment method saving

The March 31 release pins `Stripe-Version: 2025-03-31.basil`. It adds an Accounts v1 control for whether payment methods are saved for future use after a customer makes a one-time invoice payment through the Hosted Invoice Page (changelog raw lines 5–13, 69–76).

The REST table adds the child `settings.invoices.hosted_payment_method_save` to both Account Update and the Account object. The Account Create row names only the parent `settings.invoices`. SDK binding rows differ and are separate from the REST surface. The changelog leaves the setting’s values, default, consent and eligibility rules, and successful-saving or reuse outcomes unspecified (changelog raw lines 17–65). For separate controls, see [[source-stripe-invoicing-link#Enable Link on the Hosted Invoice Page|Link display on the Hosted Invoice Page]] and [[source-stripe-invoicing-link#Invoice-Specific Payment Methods|payment method choices for an individual invoice]]. See [[source-stripe-api-accounts-object|Account object]] and [[source-stripe-api-changelog#Named release families and preview companions|Basil release navigation]].

- [[source-stripe-invoicing-hosted-invoice-page#November 2026 Stripe Hosted Invoice Page]] — Hosted Invoice Page access, status and payment options.

### June 2025 Basil Accounts v1 proof of address

The `2025-06-30.basil` changelog adds `documents.proof_of_address` to the Accounts v1 Create and Update requests. It describes platforms collecting documents from connected accounts and submitting them to Stripe to demonstrate physical presence for address validation. The REST table links to the respective Create and Update request `documents` anchors. The direct REST upgrade used `Stripe-Version: 2025-06-30.basil`. (June v1 raw lines 7–21 and 63–72.)

See [[source-stripe-api-accounts-create#Controller, capabilities, and field update restrictions|Accounts v1 Create restrictions]] for the separate creation guidance. The separately dated [[source-stripe-api-v2-core-accounts-object#June 2025 Accounts v2 proof of address preview|Accounts v2 proof of address preview]] documents `2025-06-30.preview` and places the field under business identity documents, with its own object and operation link scopes. The v1 release provides no list of accepted document types or evidence of a completed verification.

### December 2025 Clover Accounts v1 digital attestation

The December 15, 2025 Clover release documents digital attestation for proof of registration and ultimate beneficial ownership in European onboarding. In its attestation path, an authorized signer can electronically sign the agreement as an alternative to uploading physical documents. Send the signing [[source-stripe-api-persons-object#Identity and scoped fields|Person]] ID at `documents.proof_of_registration.signer.person` or `documents.proof_of_ultimate_beneficial_ownership.signer.person`, according to the document. The Person must be authorized to sign on the business's behalf and have `first_name` and `last_name` set. The release does not supply a country matrix, agreement format, signing and attachment sequence, validation errors, or evidence of successful verification. (December changelog lines 9–20.)

The REST table adds `signer` on both document branches in [[source-stripe-api-accounts-create#Controller, capabilities, and field update restrictions|Accounts v1 Create]] and Update. Ruby, Python, PHP, Java and Node.js show Create and Update bindings. Go and .NET show document parameter types linked to Update only. The direct REST upgrade uses `Stripe-Version: 2025-12-15.clover`. For the separately dated document submission path see [[source-stripe-api-accounts-object#January 2025 Acacia beneficial ownership document|January 2025 Acacia beneficial ownership document]]. (Lines 24–81.)

### November 2026 Connect W-8 and W-9 requirements guide

The November 7, 2026 Connect guide documents private-preview W-8 and W-9 collection for US businesses through Accounts v1 and explicitly excludes Accounts v2. Set `additional_verifications.us_w8_or_w9.requested=true` on Account Create or Update, or `false` to remove the requirement. The typed and controller-property examples both use Accounts v1. The illustrated Retrieve shows `status=unverified`, a `tax_info.verification.document` requirement and `disabled_reason=requirements.past_due`. Use [[source-stripe-api-accounts-object#Requirements and field visibility]] for the separate Account object field scope (guide raw lines 9–15, 32–223).

- **Forms and TIN:** Standard W-8 collects more detail and supports selecting income types, while substitute W-8 collects basic information. Stripe checks W-9 TINs against the IRS database. Failure can make `individual.id_number` or `company.tax_id` due according to the business type. The guide says to listen for `account.updated` to check verification status instead of repeatedly calling Retrieve (lines 225–254, 499–501).
- **Enforcement:** Configure `upfront`, `time_limits`, or `volume_limits` alone or together. The guide says a new limit replaces previous limits on the account. Limits in a combined configuration can trigger independently. The examples disable payouts or both payouts and payments until the requirement is satisfied. The combined example enforces at the first threshold and says submission of a form satisfies existing and future triggers in that example (lines 256–373).
- **Collection routes:** Express Dashboard accounts receive a Stripe email and can complete forms there. Users without that Dashboard can use Connect Onboarding. The Dashboard settings example chooses **New accounts only** and the Standard or Substitute W-8 type. The testing guidance and its test TIN are sandbox-only. The capture establishes no live access, successful verification, or fulfillment of a particular requirement (lines 463–513).

- [[source-stripe-connect-enable-w8-w9-tax-forms#November 2026 Connect W-8 and W-9 dashboard collection]] — Dated Connect Dashboard form collection setup and separately scoped W-8 or W-9 rules.

- [[source-stripe-connect-enable-w8-w9-tax-forms#November 2026 connected account W-8 and W-9 submission]] — Connected account W-8 and W-9 submission, evidence and review.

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

- [[raw/stripe-connect-additional-verifications-us-w8-w9-2026-12-29|December 29, 2026 · W-8 and W-9 additional verifications]]

- [[raw/stripe-connect-additional-verifications-us-w8-w9-2026-11-07|Connect W-8 and W-9 Additional Verifications guide, 2026-11-07]]
- [[raw/stripe-changelog-clover-2025-12-15-accounts-digital-attestation-2026-11-07|December 15, 2025 Clover Accounts v1 digital attestation changelog]]
- [[raw/stripe-changelog-basil-2025-03-31-hosted-payment-method-save-2026-11-07|March 31, 2025 Basil Hosted Invoice Page payment method saving changelog]]
- [[raw/stripe-changelog-basil-2025-06-30-accounts-proof-of-address-2026-11-07|June 30, 2025 Basil Accounts v1 proof of address changelog]]
- [[raw/stripe-changelog-2023-10-16-auto-populates-statement-descriptor-accounts-2026-11-07|Account statement descriptor and prefix defaults, API 2023-10-16]]
- [[raw/stripe-api-accounts-update-2026-11-07|Update an account API reference, captured 2026-11-07]]

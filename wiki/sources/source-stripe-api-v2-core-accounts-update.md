---
title: "November 2026 Update an Accounts v2 Account API"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/accounts/update"
raw_files:
  - "stripe-api-v2-core-accounts-update-2026-12-29.md"
  - "stripe-changelog-dahlia-2026-08-26-adds-default-payout-methods-to-the-accounts-v2-api-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-03-25-accounts-identity-fields-global-payouts-2026-11-07.md"
  - "stripe-changelog-clover-2025-10-29-payment-method-location-source-2026-11-07.md"
  - "stripe-changelog-clover-2025-11-17-accounts-v2-konbini-payments-2026-11-07.md"
  - "stripe-changelog-clover-2025-11-17-stablecoin-fa-tos-2026-11-07.md"
  - "stripe-changelog-basil-2025-08-27-v2-accounts-configuration-deactivation-2026-11-07.md"
  - "stripe-changelog-basil-2025-04-30-updated-address-validations-for-tax-2026-11-07.md"
  - "stripe-changelog-basil-2025-06-30-adds-unsupported-capability-status-2026-11-07.md"
  - "stripe-api-v2-core-accounts-update-2026-11-07.md"
tags: [stripe, accounts-v2, connect, api-reference]
---

## December 29, 2026 · Update an account

`POST /v2/core/accounts/{id}` updates an Accounts v2 Account and returns an Account object. Check whether the restriction applies to the whole Account, the supplied configuration or individual fields before revising a rejected request.

- Platforms in mandated countries such as France must supply an `account_token`, although the parameter list marks it optional. A deactivated configuration cannot be updated.
- Check platform authority before requesting capabilities for connected accounts. `capability_management_not_distributable` means the platform cannot request that capability. `capability_not_distributable` indicates restricted or rejected provisioning authority, while `configuration_not_distributable` indicates authority has not been requested or is pending.

On 2026-11-07, Dashboard choices already depended on enabled configurations, but `unsupported_field_for_configs` mentioned only responsibilities. On 2026-12-29, the same error explicitly names `dashboard` and `defaults.responsibilities` (November lines 101–111, 248 and December lines 101–111, 253). The December table adds five HTTP 400 errors distinguishing unsupported Account and configuration updates from platform capability and provisioning restrictions (November lines 157–196 and December lines 157–200). The example changes from `2026-10-28.endive` to `2026-12-16.endive` and shows `identity.country` as `US` instead of `us` (both captures, lines 14, 64). This does not establish a new casing rule or rollout date.

Evidence — [[raw/stripe-api-v2-core-accounts-update-2026-12-29|Update an account, December 29]] · Request and Response lines 12–64, Parameters and Returns lines 89–151, Error Codes lines 157–200, 206, 217–218, 251–260.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Update a configured Account

`POST /v2/core/accounts/{id}` returns an Account. Optional inputs include an Account Token, product configurations, contact fields, Dashboard, defaults, identity, metadata, and response `include`. The include selectors cover each configuration separately, plus identity, defaults, active requirements, and future requirements. The Endive request changes profile and identity details and requests both parent objects in its response. The response lists Customer and Merchant in `applied_configurations` and includes the identification number type without its submitted value. The request does not set configurations, and the capture gives no before/after evidence of applying either role. (Raw lines 5–85 and 87–151.)

- [[source-stripe-api-v2-core-accounts-object#November 2025 preview Accounts v2 future requirements]] — 2025-11-17.preview reference. Dated future requirements and include-dependent access.

- [[raw/stripe-changelog-clover-2026-01-28-accounts-contact-phone-2026-11-07]] — 2026-01-28.clover reference. Dated Accounts v2 contact_phone field and exact token and account scopes.

- [[source-stripe-api-v2-core-accounts-object#July 2026 Dahlia Singapore Accounts v2 additional addresses]] — 2026-07-29.dahlia reference. Dated Singapore onboarding additional address fields.

- [[source-stripe-satispay#September 2026 Endive Satispay Accounts v2 capability]] — 2026-09-30.endive reference. Dated Satispay Accounts v2 capability input, readback and events.

- [[source-stripe-connect-dashboard#November 2026 Connect Dashboard status badges and branding]] — Dated Dashboard badges, review status and branding controls.

- [[source-stripe-connect-setting-mcc#November 2026 Connect merchant category codes]] — Connect merchant category codes, platform updates and collection responsibility.

## Configuration and identity constraints

- Express Dashboard requires application fee and loss collectors. An application loss collector also requires an application fee collector. Accept terms before adding Merchant, and when Stripe collects requirements, terms acceptance on the account's behalf is disallowed. Capability availability can depend on Dashboard, entity type, country, and loss collector. Related capability and configuration dependencies can prevent deactivation, and a deactivated configuration cannot be updated. (Raw lines 157–194 and 246.)
- `defaults.currency` is immutable after activation. An identity field can become immutable based on account state. The table separately lists `identity_country_required` and says setting identity fields is unsupported when the Account is only configured as a customer. Some other error rows explicitly describe account creation or initially creating a configuration. Their wording does not establish conditions for every update. (Raw lines 164–180, 182, 199–214 and 249.)
- The table lists incompatible fields alongside `account_token`, token reuse with a different idempotency key, token expiry and invalid tokens. It rejects v1 Account IDs, v1 Customer IDs, v1 token IDs, and v1 External Account IDs supplied through `defaults.payout_methods` in v2. Other listed errors include 404 `not_found`, 409 for retry parameters that differ, and 429 for update concurrency, with no numeric limit given. (Raw lines 225–259.)

- [[source-stripe-api-v2-core-accounts-object#June 2025 Accounts v2 proof of address preview]] — 2025-06-30.preview reference. Versioned Accounts v2 proof_of_address field and qualified endpoint links.

- [[source-stripe-api-v2-core-accounts-object#September 2025 preview Accounts v2 defaults profile migration]] — 2025-09-30.preview reference. Dated move of Accounts v2 business identity fields to the defaults profile.

- [[source-stripe-api-v2-core-accounts-object#October 2025 preview Accounts v2 representative attestation]] — 2025-10-29.preview reference. Dated representative attestation and exact Accounts v2 operation coverage.

### April 2025 preview Stripe Tax identity address validation

The Accounts v2 announcement for `2025-04-30.preview` describes setting `validate_location` on the Customer configuration to validate the identity address for Stripe Tax and prevent an update to an address unusable for tax calculations. The note names the setting and its configuration. It gives no full request path, selector values, or error code, and leaves applicability to customer-only versus mixed-configuration Accounts unspecified. The direct REST upgrade used `Stripe-Version: 2025-04-30.preview`. (April raw lines 7–15 and 17–26.)

The November 2026 Accounts v2 Update reference separately lists HTTP 400 `cannot_use_validate_location_on_customer_create` for setting `automatic_indirect_tax.validate_location` when initially creating a Customer configuration, and HTTP 400 `unsupported_identity_field_for_configs` for setting identity fields when the account is configured only as a customer. Those are distinct conditions in the November Update error table (November raw lines 182 and 249). For Accounts v2 customer routing, see [[source-stripe-accounts-v2-use-accounts-as-customers#Overview|Represent Customers with Accounts v2]]. Customer v1 is a separate [[source-stripe-billing-taxes-collect#Stripe Tax — Customer v1 subscription flow in the May capture|tax collection flow]].

### October 2025 preview Stripe Tax payment method location

In `2025-10-29.preview`, Stripe Tax users can set `configuration.customer.automatic_indirect_tax.location_source=payment_method` in Accounts v2 to use the billing details of the most specific available default PaymentMethod. Stripe gives the priority as Invoice, then Subscription, then Accounts v2 Customer configuration. The change adds a value to a closed response enum and can break consumers that do not handle the new value. The preview gives no fallback if no default is present or address or tax validation result. (Changelog raw lines 9–21.)

The REST table labels Account Create, Update and the Account object, but all three hrefs target the same object anchor. The Impact prose separately points to a Create parameter. The SDK tables list their own scopes. Java lists Create and Update, PHP and Go list the object, and Ruby and .NET are marked unaffected. The direct REST upgrade uses `Stripe-Version: 2025-10-29.preview`. See [[stripe-tax#Accounts v2 vs Customers v1|Stripe Tax customer-model guidance]] for the separate identity and validation routes. (Changelog raw lines 17–29, 31–67 and 71–78.)

### June 2025 preview unsupported capability status

In `2025-06-30.preview`, Stripe says it recalculates country eligibility each time an Accounts v2 identity update is made. For a capability request ineligible because of the account’s country or entity type, the release describes reporting `unsupported_country` or `unsupported_entity_type` in capability `status_details.code` in place of an HTTP 400 for that eligibility case. It says a capability marked unsupported for either reason need not be manually withdrawn and requested again. This behavior is limited to the two capability eligibility reasons described in the preview. (June raw lines 7–18.)

The REST addition row lists only `unsupported_entity_type`, under `status_details[].code` for named Customer, Merchant and Recipient capabilities on the [[source-stripe-api-v2-core-accounts-object#Identity, configurations, and access|Account object]]. Python, Node.js and Go likewise list only `unsupported_entity_type`; the Ruby, PHP, Java and .NET sections list no SDK change. The prose gives `unsupported_country` without an equivalent addition row. The release does not provide a response fixture or a complete code-to-capability inventory. The direct REST upgrade used `Stripe-Version: 2025-06-30.preview`. (June raw lines 20–60 and 62–71.)

The separate November 2026 Update table still lists HTTP 400 errors for unsupported capabilities, including country and entity-type cases (November raw lines 157 and 184–190). The two captures leave the exact version and capability boundary unresolved.

### August 2025 preview Accounts v2 configuration deactivation

The August 27, 2025 preview lets an Accounts v2 integration deactivate a configuration when it is no longer needed and reapply it later. The release describes earlier choices of unrequesting capabilities, which can leave an unused configuration, or closing the account, which required Stripe Support to reopen it.

The REST table adds `configuration.<role>.applied` on Update and on the [[source-stripe-api-v2-core-accounts-object#Identity, configurations, and access|Account object]] for `customer`, `merchant`, `recipient`, and `storer`. The returned field on each configuration distinguishes active from deactivated state. The Update entries and SDK parameter bindings are separate from the response field and the top-level `applied_configurations` array described above. The preview note gives no sample values or request payload, eligibility and reapplication prerequisites, or deactivation failure contract. The November Update errors above have their own date and scope.

Ruby, Python, Java, Node.js, Go, and .NET list corresponding changes, and the PHP SDK is marked unaffected. The direct API upgrade specifies `Stripe-Version: 2025-08-27.preview`. The July preview overview linked in the announcement provides background navigation.

### November 2025 preview Accounts v2 Konbini and Japanese descriptors

The November 17, 2025 note says a Japanese connected account can enable Konbini by requesting `konbini_payments` in Accounts v2 and supplying the new required information. Under `configuration.merchant`, `konbini_payments` holds support information including email, phone and availability hours. The separate `script_statement_descriptor` supplies kana and kanji descriptors for Japanese customer payment statements. The note gives no full nested field contract, per-subfield requiredness, validation behavior, activation fixture or example of a descriptor on a Konbini voucher. (November changelog lines 9–20.)

The opening capability hyperlink points to Accounts v1 Update at `2025-11-17.clover`. The REST table places both fields in the Merchant configuration on Accounts v2 Create, Update, and the Account object, with `2025-11-17.preview` links. Ruby, Python, PHP, Java and Node.js list object and Create/Update bindings. Go and .NET show an object binding and a Create-linked parameter binding without a separate Update link. The direct REST upgrade uses `Stripe-Version: 2025-11-17.preview`. (Lines 9 and 24–81.)

See [[source-stripe-api-v2-core-accounts-create#Create a configured Account|Accounts v2 Create]], [[source-stripe-api-v2-core-accounts-object#Identity, configurations, and access|Accounts v2 Account Object]] and [[stripe-accounts-v2#Accounts and configurations|Accounts v2 configurations]] for the API routes. For charge routing and the separately dated acceptance guidance, see [[source-stripe-konbini#Connect paths and dated limitation|Konbini Connect paths]].

### November 2025 preview stablecoin Financial Account terms

The November 17, 2025 preview documents recording terms-of-service acceptance for Financial Accounts that store stablecoins. The prose says acceptance must be recorded when creating accounts that store cryptocurrency. The field it identifies is `identity.attestations.terms_of_service.crypto_storer` on Accounts v2. The REST row and the seven SDK change tables point to Update. The creation prerequisite in the prose supplies no Accounts v2 Create request input. The note gives no accepted attestation payload, evidence or authority requirements, error behavior, or fixture showing enabled storage. (November changelog lines 9–21 and 23–63.)

The direct REST upgrade uses `Stripe-Version: 2025-11-17.preview`. See [[stripe-accounts-v2#Accounts and configurations|Accounts v2 configuration context]] and [[stripe-index#Stripe API changelog navigation|Stripe API changelog navigation]]. (Lines 65–74.)

### March 2026 preview Global Payouts identity field restrictions

The March 25, 2026 preview limits Global Payouts users’ access to certain Accounts v2 `identity` fields. Attempts to read or write affected fields fail. The overview names accounts with no configurations or `defaults.responsibilities.requirements_collector=stripe`. The Impact list instead names accounts with no requested capabilities and separately repeats the Stripe collector condition. The release leaves the relationship between no configurations and no requested capabilities unspecified (changelog raw lines 9–21).

For an Account that requests only Global Payouts capabilities, the note specifically says callers cannot set `identity.attestations.terms_of_service` because those accounts do not sign Stripe’s Terms of Service. The changelog gives no complete list of restricted fields or exact error codes. The direct REST upgrade specifies `Stripe-Version: 2026-03-25.preview`. See the [[source-stripe-api-v2-core-accounts-object#Identity, configurations, and access|Account object’s identity and configurations]] for read-side navigation (changelog raw lines 19–32).

### August 2026 preview Accounts v2 default payout methods

The August 26, 2026 preview adds `defaults.payout_methods` to Accounts v2 Update and the Account object. The map associates ISO currency codes with v2 Payout Method IDs. Pass an empty string at one currency key to unset that currency’s default. Global Payouts uses these defaults when sending money to recipients. Direct REST uses `Stripe-Version: 2026-08-26.preview`. (Changelog raw lines 9–25 and 69–80.)

Stripe directs integrations using `configuration.recipient.default_outbound_destination` to manage defaults through `defaults.payout_methods`. Previously assigned recipient values appear in the new map on the recipient Account. For Connect integrations that use v2 Payout Methods, the map reflects the connected accounts’ configured methods. The note gives no old-field removal, Create support, Connect write permission, currency eligibility, fallback after clearing or merge rules for other currencies. See the [[source-stripe-api-v2-core-accounts-object#April 2026 preview Global Payouts recipient expansion|separately dated Accounts v2 recipient configuration]] and [[stripe-accounts-v2#Accounts and configurations|Accounts v2 configurations]]. (Changelog raw lines 9–25.)

- [[source-stripe-api-changelog#August 2026 preview Payout Method disable and re-enable]] — 2026-08-26.preview reference. Dated Payout Method status transition and filters.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Accounts and configurations|Accounts v2 account operations]]
- [[source-stripe-api-v2-core-accounts-create#Customer-only identity fields|Accounts v2 Create and the separately scoped customer-only identity discrepancy]]
- [[source-stripe-api-v2-core-accounts-object|Accounts v2 Account Object]]
- [[source-stripe-api-includable-response-values|API v2 response shaping]]
- [[source-stripe-accounts-v2-use-accounts-as-customers|Represent Customers with Accounts v2]]

## Raw Sources

- [[raw/stripe-api-v2-core-accounts-update-2026-12-29|December 29, 2026 · Update an account]]

- [[raw/stripe-changelog-dahlia-2026-08-26-adds-default-payout-methods-to-the-accounts-v2-api-2026-11-07|August 26, 2026 preview Accounts v2 default payout methods changelog]]
- [[raw/stripe-changelog-dahlia-2026-03-25-accounts-identity-fields-global-payouts-2026-11-07|March 25, 2026 preview Global Payouts identity field restrictions changelog]]
- [[raw/stripe-changelog-clover-2025-10-29-payment-method-location-source-2026-11-07|October 29, 2025 preview Accounts v2 Stripe Tax payment method location changelog]]
- [[raw/stripe-changelog-clover-2025-11-17-accounts-v2-konbini-payments-2026-11-07|November 17, 2025 preview Accounts v2 Konbini and Japanese descriptors changelog]]
- [[raw/stripe-changelog-clover-2025-11-17-stablecoin-fa-tos-2026-11-07|November 17, 2025 preview stablecoin Financial Account terms changelog]]
- [[raw/stripe-changelog-basil-2025-08-27-v2-accounts-configuration-deactivation-2026-11-07|August 27, 2025 preview Accounts v2 configuration deactivation changelog]]
- [[raw/stripe-changelog-basil-2025-04-30-updated-address-validations-for-tax-2026-11-07|April 30, 2025 preview Stripe Tax address validation changelog]]
- [[raw/stripe-changelog-basil-2025-06-30-adds-unsupported-capability-status-2026-11-07|June 30, 2025 Accounts v2 unsupported capability status preview changelog]]
- [[raw/stripe-api-v2-core-accounts-update-2026-11-07|November 2026 Accounts v2 Update Account reference]]

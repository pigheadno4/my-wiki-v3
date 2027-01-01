---
title: "November 2026 Update an Accounts v2 Account API"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/accounts/update"
raw_files:
  - "stripe-changelog-clover-2025-10-29-payment-method-location-source-2026-11-07.md"
  - "stripe-changelog-basil-2025-08-27-v2-accounts-configuration-deactivation-2026-11-07.md"
  - "stripe-changelog-basil-2025-04-30-updated-address-validations-for-tax-2026-11-07.md"
  - "stripe-changelog-basil-2025-06-30-adds-unsupported-capability-status-2026-11-07.md"
  - "stripe-api-v2-core-accounts-update-2026-11-07.md"
tags: [stripe, accounts-v2, connect, api-reference]
---

## Update a configured Account

`POST /v2/core/accounts/{id}` returns an Account. Optional inputs include an Account Token, product configurations, contact fields, Dashboard, defaults, identity, metadata, and response `include`. The include selectors cover each configuration separately, plus identity, defaults, active requirements, and future requirements. The Endive request changes profile and identity details and requests both parent objects in its response. The response lists Customer and Merchant in `applied_configurations` and includes the identification number type without its submitted value. The request does not set configurations, and the capture gives no before/after evidence of applying either role. (Raw lines 5–85 and 87–151.)

## Configuration and identity constraints

- Express Dashboard requires application fee and loss collectors. An application loss collector also requires an application fee collector. Accept terms before adding Merchant, and when Stripe collects requirements, terms acceptance on the account's behalf is disallowed. Capability availability can depend on Dashboard, entity type, country, and loss collector. Related capability and configuration dependencies can prevent deactivation, and a deactivated configuration cannot be updated. (Raw lines 157–194 and 246.)
- `defaults.currency` is immutable after activation. An identity field can become immutable based on account state. The table separately lists `identity_country_required` and says setting identity fields is unsupported when the Account is only configured as a customer. Some other error rows explicitly describe account creation or initially creating a configuration. Their wording does not establish conditions for every update. (Raw lines 164–180, 182, 199–214 and 249.)
- The table lists incompatible fields alongside `account_token`, token reuse with a different idempotency key, token expiry and invalid tokens. It rejects v1 Account IDs, v1 Customer IDs, v1 token IDs, and v1 External Account IDs supplied through `defaults.payout_methods` in v2. Other listed errors include 404 `not_found`, 409 for retry parameters that differ, and 429 for update concurrency, with no numeric limit given. (Raw lines 225–259.)

- [[source-stripe-api-v2-core-accounts-object#June 2025 Accounts v2 proof of address preview]] — 2025-06-30.preview reference. Versioned Accounts v2 proof_of_address field and qualified endpoint links.

- [[source-stripe-api-v2-core-accounts-object#September 2025 preview Accounts v2 defaults profile migration]] — 2025-09-30.preview reference. Dated move of Accounts v2 business identity fields to the defaults profile.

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

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Accounts and configurations|Accounts v2 account operations]]
- [[source-stripe-api-v2-core-accounts-create#Customer-only identity fields|Accounts v2 Create and the separately scoped customer-only identity discrepancy]]
- [[source-stripe-api-v2-core-accounts-object|Accounts v2 Account Object]]
- [[source-stripe-api-includable-response-values|API v2 response shaping]]
- [[source-stripe-accounts-v2-use-accounts-as-customers|Represent Customers with Accounts v2]]

## Raw Sources

- [[raw/stripe-changelog-clover-2025-10-29-payment-method-location-source-2026-11-07|October 29, 2025 preview Accounts v2 Stripe Tax payment method location changelog]]
- [[raw/stripe-changelog-basil-2025-08-27-v2-accounts-configuration-deactivation-2026-11-07|August 27, 2025 preview Accounts v2 configuration deactivation changelog]]
- [[raw/stripe-changelog-basil-2025-04-30-updated-address-validations-for-tax-2026-11-07|April 30, 2025 preview Stripe Tax address validation changelog]]
- [[raw/stripe-changelog-basil-2025-06-30-adds-unsupported-capability-status-2026-11-07|June 30, 2025 Accounts v2 unsupported capability status preview changelog]]
- [[raw/stripe-api-v2-core-accounts-update-2026-11-07|November 2026 Accounts v2 Update Account reference]]

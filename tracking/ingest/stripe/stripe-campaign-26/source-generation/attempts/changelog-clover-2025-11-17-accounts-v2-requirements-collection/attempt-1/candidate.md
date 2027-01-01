---
title: "November 2026 Accounts v2 Account Object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/accounts/object"
raw_files:
  - "stripe-changelog-clover-2025-11-17-accounts-v2-requirements-collection-2026-11-07.md"
  - "stripe-changelog-clover-2025-09-30-moving-identity-fields-2026-11-07.md"
  - "stripe-changelog-basil-2025-04-30-payouts-are-now-a-capability-2026-11-07.md"
  - "stripe-changelog-basil-2025-06-30-accounts-api-v2-proof-of-address-2026-11-07.md"
  - "stripe-api-v2-core-accounts-object-2026-11-07.md"
tags: [stripe, accounts-v2, connect, api-reference]
---

## Identity, configurations, and access

A `v2.core.account` represents a company, individual, or other entity. It stores identity information and one or more product configurations. The `applied_configurations` array records customer, merchant, and recipient roles that are applied at creation or added later. The nullable `configuration` object holds configuration details, while nullable `defaults` holds settings shared across configurations. Dashboard access depends on enabled configurations, with `express`, `full`, and `none` defined. The nullable `closed` flag indicates whether the account was closed. (Raw lines 106–154.)

- [[raw/stripe-changelog-basil-2025-08-27-accounts-v2-support-more-id-types-2026-11-07]] — 2025-08-27.preview reference. Dated Accounts v2 preview business and individual identity document types.

- [[source-stripe-api-v2-core-accounts-update#August 2025 preview Accounts v2 configuration deactivation]] — 2025-08-27.preview reference. Configuration deactivation conditions and operation scope.

### June 2025 Accounts v2 proof of address preview

The `2025-06-30.preview` announcement says Connect platforms collect `proof_of_address` documents from connected accounts and submit them to Stripe to demonstrate physical presence for certain product address validation requirements. The REST row adds `proof_of_address` under `identity.business_details.documents`, with labels for Accounts v2 Create, Update, and the Account object. (June raw lines 7–21.)

The literal REST links for Create and Update both use `/api/v2/core/accounts/update` and their respective `v2_create_accounts-response-identity-business_details-documents` and `v2_update_accounts-response-identity-business_details-documents` anchors. The object link points to its retrieve-response anchor. Ruby, Python, Java, and Node.js separately label Create and Update request bindings and point to request anchors. Go and .NET show the object and a Create-request anchor, and PHP lists no SDK change. The changelog gives no complete REST input contract, account eligibility rules, accepted document formats, or verification outcome. Its direct REST upgrade used `Stripe-Version: 2025-06-30.preview`. (June raw lines 21–61 and 63–72.)

Use the separate [[source-stripe-api-v2-core-accounts-create#Create a configured Account|Accounts v2 Create]] and [[source-stripe-api-v2-core-accounts-update#Update a configured Account|Accounts v2 Update]] references for operation-specific navigation.

### September 2025 preview Accounts v2 defaults profile migration

The September 30, 2025 note moves `doing_business_as`, `url`, and `product_description` from Accounts v2 `identity.business_details` to `defaults.profile`. The note treats them as platform-specific information and says requests using the old paths fail with the new version. The REST change table adds the profile and removes the old fields on [[source-stripe-api-v2-core-accounts-create#Create a configured Account|Account Create]], [[source-stripe-api-v2-core-accounts-update#Update a configured Account|Update]], and the Account object. Go and .NET show object bindings and a parameter binding linked to Create in their separate tables.

The Impact prose addresses Accounts v2 public-preview participants who want to use `2025-09-30.clover` or later. The changed schema links use `api-version=2025-09-30.preview`, and the REST upgrade specifies `Stripe-Version: 2025-09-30.preview`. The capture gives no error status or code, backfill rule, or evidence of broader availability.

## Requirements and examples

The nullable `requirements` object describes active information requirements and deadlines. The separate nullable `future_requirements` object describes requirements that will come into effect. `created` is documented as an RFC 3339 UTC timestamp with millisecond precision. The example illustrates a company account with customer and merchant configuration, selected active capabilities, full Dashboard access and Stripe as the listed fee, loss, and requirements collector. These are example values. Consult operation references for which fields a response includes. (Raw lines 9–104, 138–139 and 159–172.)

- [[source-stripe-api-v2-core-accounts-update#June 2025 preview unsupported capability status]] — 2025-06-30.preview reference. Accounts v2 unsupported capability status and configuration reasons.

### April 2025 preview Accounts v2 payouts capability

In `2025-04-30.preview`, Stripe made payouts a capability in both the `merchant` and `recipient` configurations. Stripe automatically requested the capability when it created a Stripe balance for the account. The release describes two ways to create that balance: applying Merchant configuration or requesting `stripe_balance.stripe_transfers` on Recipient configuration. The payouts capability indicates whether funds in the connected account’s Stripe balance can be paid out to its external account. (April raw line 9.)

That preview removed `requirements.entries.impact.restricts_payouts`. For a requirement that restricts payouts, look for the relevant Merchant or Recipient payouts capability in `requirements.entries.impact.restricts_capabilities.capability`. (April raw lines 13–19.) The upgrade section specifies `Stripe-Version: 2025-04-30.preview` for direct REST requests (line 181). See [[stripe-accounts-v2#Requirements and events]] for the account requirements and event routes.

### November 2025 preview Accounts v2 requirements collection

The November 17, 2025 preview replaces the deprecated `requirements.collector` with `defaults.responsibilities.requirements_collector` on Accounts v2. This field identifies whether Stripe or the platform collects requirements for a connected account. The same note describes more specific `requirements.entries[].reference.type` values, such as `payment_method` and `person`, in place of the previous generic `resource` value. It classifies the changes as breaking and warns that integrations expecting the old field or enum value may encounter validation or integration failures. The capture gives no exhaustive enum mapping, collector default, or precise error response. (November changelog lines 9–24.)

The REST table groups the addition under the Account object’s `defaults.responsibilities`, `requirements`, and `requirements.entries[].reference`, listing the reference target twice. The SDK tables similarly name object models, with reference entries listed in Python, PHP, Node.js and Go. These tables do not define Accounts v2 Create or Update write parameters. The direct REST upgrade uses `Stripe-Version: 2025-11-17.preview`. (Lines 28–85.)

See [[stripe-accounts-v2#Requirements and events|Accounts v2 requirements and events]], [[source-stripe-api-changelog#Named release families and preview companions|API changelog]] and the separate [[source-stripe-api-v2-core-accounts-object#November 2025 preview Accounts v2 future requirements|November preview future requirements]] note for navigation.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Accounts and configurations|Accounts v2 accounts and configurations]]
- [[source-stripe-api-v2-core-accounts|Accounts v2 API]]
- [[source-stripe-api-v2-core-accounts-retrieve|Retrieve an Accounts v2 Account]]
- [[source-stripe-api-includable-response-values|API v2 response shaping]]
- [[source-stripe-api-accounts-object|Connect Accounts v1 Account Object]]
- [[source-stripe-accounts-v2-use-accounts-as-customers|Represent Customers with Accounts v2]]

## Raw Sources

- [[raw/stripe-changelog-clover-2025-11-17-accounts-v2-requirements-collection-2026-11-07|November 17, 2025 preview Accounts v2 requirements collection changelog]]
- [[raw/stripe-changelog-clover-2025-09-30-moving-identity-fields-2026-11-07|September 30, 2025 preview Accounts v2 defaults profile migration changelog]]
- [[raw/stripe-changelog-basil-2025-04-30-payouts-are-now-a-capability-2026-11-07|April 30, 2025 Accounts v2 payouts capability changelog]]
- [[raw/stripe-changelog-basil-2025-06-30-accounts-api-v2-proof-of-address-2026-11-07|June 30, 2025 Accounts v2 proof of address preview changelog]]
- [[raw/stripe-api-v2-core-accounts-object-2026-11-07|November 2026 Accounts v2 Account Object reference]]

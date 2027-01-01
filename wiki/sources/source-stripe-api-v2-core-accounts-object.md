---
title: "November 2026 Accounts v2 Account Object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/accounts/object"
raw_files:
  - "stripe-api-v2-core-accounts-object-2026-12-29.md"
  - "stripe-changelog-endive-2026-09-30-rejected-accounts-v2-capabilities-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-rejected-accounts-v2-capabilities-preview-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-05-27-cross-border-payouts-20-new-bank-account-types-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-07-29-accounts-v2-address-fields-2026-11-07.md"
  - "stripe-changelog-clover-2026-02-25-cross-border-payouts-new-countries-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-03-25-cross-border-payouts-new-countries-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-04-22-cross-border-payouts-new-countries-2026-11-07.md"
  - "stripe-changelog-clover-2025-10-29-v2-representative-declaration-2026-11-07.md"
  - "stripe-changelog-clover-2025-11-17-account-v2-storer-config-eur-2026-11-07.md"
  - "stripe-changelog-clover-2025-11-17-accounts-v2-future-requirements-2026-11-07.md"
  - "stripe-changelog-clover-2025-11-17-accounts-v2-requirements-collection-2026-11-07.md"
  - "stripe-changelog-clover-2025-12-15-accounts-v2-capabilities-remove-requested-2026-11-07.md"
  - "stripe-changelog-clover-2026-01-28-cross-border-payouts-new-countries-2026-11-07.md"
  - "stripe-changelog-clover-2025-09-30-moving-identity-fields-2026-11-07.md"
  - "stripe-changelog-basil-2025-04-30-payouts-are-now-a-capability-2026-11-07.md"
  - "stripe-changelog-basil-2025-06-30-accounts-api-v2-proof-of-address-2026-11-07.md"
  - "stripe-api-v2-core-accounts-object-2026-11-07.md"
tags: [stripe, accounts-v2, connect, api-reference]
---

## December 29, 2026 · The Account object

Read `v2.core.account.rejection` for information about a platform’s rejection of an Account. The field is null if the platform has not rejected the Account.

The Account stores identity information and product configurations that can be assigned at creation or added later. Enabled configurations determine the available `dashboard` values of `express`, `full` or `none`. The example shows only Customer and Merchant configurations and omits `rejection`.

On November 7, 2026, the attributes went directly from `metadata` to `requirements` (lines 168–172). On December 29, 2026, Stripe documented nullable `rejection` between them (lines 168–175). Both captures retain the same configuration-dependent Dashboard choices (lines 141–151 in each). December clarifies the wording and adds guidance links.

Evidence — [[raw/stripe-api-v2-core-accounts-object-2026-12-29|The Account object, December 29]] · Attributes, lines 108–130, 141–151 and 168–175. Example, lines 9–104.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Identity, configurations, and access

A `v2.core.account` represents a company, individual, or other entity. It stores identity information and one or more product configurations. The `applied_configurations` array records customer, merchant, and recipient roles that are applied at creation or added later. The nullable `configuration` object holds configuration details, while nullable `defaults` holds settings shared across configurations. Dashboard access depends on enabled configurations, with `express`, `full`, and `none` defined. The nullable `closed` flag indicates whether the account was closed. (Raw lines 106–154.)

- [[raw/stripe-changelog-basil-2025-08-27-accounts-v2-support-more-id-types-2026-11-07]] — 2025-08-27.preview reference. Dated Accounts v2 preview business and individual identity document types.

- [[source-stripe-api-v2-core-accounts-update#August 2025 preview Accounts v2 configuration deactivation]] — 2025-08-27.preview reference. Configuration deactivation conditions and operation scope.

- [[raw/stripe-changelog-clover-2025-11-17-argentine-id-types-2026-11-07]] — 2025-11-17.preview reference. Dated Accounts v2 preview identifier values for Argentina.

- [[source-stripe-api-v2-core-accounts-retrieve#December 2025 preview Accounts v2 included responsibilities]] — 2025-12-15.preview reference. Dated include-dependent Accounts v2 defaults and responsibilities readback.

- [[raw/stripe-changelog-clover-2026-01-28-accounts-contact-phone-2026-11-07]] — 2026-01-28.clover reference. Dated Accounts v2 contact_phone field and exact token and account scopes.

- [[raw/stripe-changelog-clover-2026-01-28-accounts-v2-registration-date-2026-11-07]] — 2026-01-28.clover reference. Dated Account and Account Token registration date coverage.

- [[source-stripe-api-v2-core-accounts-update#March 2026 preview Global Payouts identity field restrictions]] — 2026-03-25.preview reference. Dated Accounts v2 recipient identity field restriction and readback context.

- [[raw/stripe-changelog-dahlia-2026-03-25-accounts-v2-time-zone-support-2026-11-07]] — 2026-03-25.preview reference. Dated optional Accounts v2 defaults.timezone and IANA format.

- [[source-stripe-sepa-debit#September 2026 Endive SEPA Debit Accounts settings]] — September Endive documents the separately scoped Merchant settings on Accounts v2 Create and Update.

### June 2025 Accounts v2 proof of address preview

The `2025-06-30.preview` announcement says Connect platforms collect `proof_of_address` documents from connected accounts and submit them to Stripe to demonstrate physical presence for certain product address validation requirements. The REST row adds `proof_of_address` under `identity.business_details.documents`, with labels for Accounts v2 Create, Update, and the Account object. (June raw lines 7–21.)

The literal REST links for Create and Update both use `/api/v2/core/accounts/update` and their respective `v2_create_accounts-response-identity-business_details-documents` and `v2_update_accounts-response-identity-business_details-documents` anchors. The object link points to its retrieve-response anchor. Ruby, Python, Java, and Node.js separately label Create and Update request bindings and point to request anchors. Go and .NET show the object and a Create-request anchor, and PHP lists no SDK change. The changelog gives no complete REST input contract, account eligibility rules, accepted document formats, or verification outcome. Its direct REST upgrade used `Stripe-Version: 2025-06-30.preview`. (June raw lines 21–61 and 63–72.)

Use the separate [[source-stripe-api-v2-core-accounts-create#Create a configured Account|Accounts v2 Create]] and [[source-stripe-api-v2-core-accounts-update#Update a configured Account|Accounts v2 Update]] references for operation-specific navigation.

### September 2025 preview Accounts v2 defaults profile migration

The September 30, 2025 note moves `doing_business_as`, `url`, and `product_description` from Accounts v2 `identity.business_details` to `defaults.profile`. The note treats them as platform-specific information and says requests using the old paths fail with the new version. The REST change table adds the profile and removes the old fields on [[source-stripe-api-v2-core-accounts-create#Create a configured Account|Account Create]], [[source-stripe-api-v2-core-accounts-update#Update a configured Account|Update]], and the Account object. Go and .NET show object bindings and a parameter binding linked to Create in their separate tables.

The Impact prose addresses Accounts v2 public-preview participants who want to use `2025-09-30.clover` or later. The changed schema links use `api-version=2025-09-30.preview`, and the REST upgrade specifies `Stripe-Version: 2025-09-30.preview`. The capture gives no error status or code, backfill rule, or evidence of broader availability.

### October 2025 preview Accounts v2 representative attestation

The October 29, 2025 preview describes recording the authorized company representative’s attestation in `identity.attestations.representative_declaration`, using `ip`, `date`, and `user_agent`. The business designates its account manager through `identity.individual.relationship.representative`. Stripe describes government-record checks in certain countries but does not list them. The introductory link labeled Accounts v2 points to an Accounts v1 Clover object path. The REST table places the v2 attestation on [[source-stripe-api-v2-core-accounts-create#Create a configured Account|Create]], [[source-stripe-api-v2-core-accounts-update#Configuration and identity constraints|Update]], and the Account object. Go and .NET list the object and Create-linked bindings. (Changelog raw lines 9–21, 45–49 and 81–91.)

> [!warning] Requirement and request spelling
> For accounts requiring attestation, the Impact prose lists `identity.attestations.representatives_declaration.ip` and `identity.attestations.representatives_declaration.date` in `requirements`. The REST table and the Update request example use singular `representative_declaration`. The example separately pins `Stripe-Version: 2026-10-28.preview` and requests `include: ["identity"]`. The October direct REST upgrade pins `Stripe-Version: 2025-10-29.preview`. The note gives no response fixture to resolve the requirement spelling and does not establish user-agent requiredness or completed verification. (Changelog raw lines 21–49 and 95–102.)

See the [[source-stripe-api-accounts-object#October 2025 Clover Accounts v1 representative declaration|separate Accounts v1 company declaration]] for its own field and operation scope.

### December 2025 preview Accounts v2 capability requested field removal

The December 15, 2025 preview removes the returned `requested` field from Accounts v2 capability hashes. For example, Stripe no longer returns `capabilities.card_payments.requested` in the affected response. To inspect state, use the capability's `status`, with values `active`, `pending`, `restricted` or `unsupported`, or check whether the capability itself is present and non-null. Stripe says a capability that was never requested or has been unrequested returns null. The change note describes response parsing and says capability management functionality is unaffected. It supplies no request-field removal, observed capability transition or live configuration result. (December changelog lines 9–21.)

The note identifies this as breaking for existing public-preview users. The removed-field example links to a `2025-11-17.preview` object anchor, while the replacement status and change tables use `2025-12-15.preview`. The direct REST upgrade uses `Stripe-Version: 2025-12-15.preview`, with beta SDK versions in their own upgrade sections. The prose separately dates GA-channel availability to `2025-12-15.clover`. The REST removal row spans named Account object capabilities in Customer, Merchant, Recipient and Storer, with seven SDK tables for the respective bindings. (Lines 9–13, 25–82 and 86–161.)

See [[#November 2025 preview Accounts v2 Storer euro capability|the preceding Storer capability release]] for its separately dated request path, [[source-stripe-api-v2-core-accounts#December 2025 Clover Accounts v2 Connect rollout|December Clover Connect rollout]] for its availability scope, and [[stripe-accounts-v2#Accounts and configurations|Accounts v2 configurations]].

- [[source-stripe-api-v2-core-accounts-retrieve#December 2025 preview Accounts v2 included responsibilities]] — Related preview change for defaults.responsibilities presence and nullable collector fields.

### September 2026 Endive Accounts v2 rejected capability status

The September 30, 2026 Endive changelog adds `rejected` to Accounts v2 capability `status` alongside `active`, `pending`, `restricted`, and `unsupported`. It adds eight `status_details[].code` values: `rejected_fraud`, `rejected_incomplete_verification`, `rejected_listed`, `rejected_other`, `rejected_platform_fraud`, `rejected_platform_other`, `rejected_platform_terms_of_service`, and `rejected_terms_of_service`. Parsers that use `restricted` to identify rejection need to handle the new status and reason values. The direct REST upgrade specifies `Stripe-Version: 2026-09-30.endive` (Endive raw lines 9–33 and 104–111).

> [!warning] Contradiction
> The What’s new section says older versions report `restricted` and `restricted_other`. The breaking-change section instead gives `restricted` and `requirements_past_due` as the previous values. The capture leaves the previous detail code unresolved (Endive raw lines 24–31).

The prose names Merchant, Recipient, and Storer configurations for the reason codes. The REST table enumerates 49 Account object fields per row for the status and reason additions. It includes Customer `automatic_indirect_tax`, named Merchant payment capabilities and `stripe_balance.payouts`, and Recipient `stripe_balance.payouts` and `stripe_balance.stripe_transfers`. The table omits Storer, leaving the exact Storer fields unspecified (Endive raw lines 22 and 55–60).

The separate event list says `v2.core.account[configuration.customer].capability_status_updated`, `v2.core.account[configuration.merchant].capability_status_updated`, and `v2.core.account[configuration.recipient].capability_status_updated` include the new status, as do the three corresponding configuration `.updated` events. See [[source-stripe-api-v2-core-accounts-event-types#Account events and follow-up retrieval|Accounts v2 events and follow-up retrieval]]. The changelog supplies no delivered event fixture or evidence about rejection actions, restoration, live enforcement, or payout outcomes (Endive raw lines 35–51).

### September 2026 preview Accounts v2 rejected capability status

The September 30, 2026 preview changelog adds `rejected` to the Accounts v2 Account capability `status` enum alongside `active`, `pending`, `restricted`, and `unsupported`. The eight added `status_details[].code` values are `rejected_fraud`, `rejected_incomplete_verification`, `rejected_listed`, `rejected_other`, `rejected_platform_fraud`, `rejected_platform_other`, `rejected_platform_terms_of_service`, and `rejected_terms_of_service`. Stripe directs consumers that identified rejection through `restricted` to also handle the new status and reasons. The direct REST upgrade pins `Stripe-Version: 2026-09-30.preview` and separately calls for upgrading the webhook endpoint API version and testing the integration (preview raw lines 9–21 and 72–81).

> [!warning] Contradiction
> The What’s new section says earlier versions fall back to `restricted` with `restricted_other`. The breaking-change explanation gives the previous values as `restricted` and `requirements_past_due`. The capture leaves the previous detail code unresolved (preview raw lines 13–17).

The prose names Merchant, Recipient, and Money Manager. The REST rows explicitly list 21 paths for each enum, all under Recipient or Money Manager. On Recipient, they list `bank_accounts.local`, `bank_accounts.wire`, and `cards`. On Money Manager, they list inbound and outbound `business_storage` for AUD, CAD, EUR, GBP, and USD, as well as named inbound transfers, outbound payments, outbound transfers, received credits, and received debits capabilities. The table omits Merchant, leaving its exact field-level scope unspecified (preview raw lines 9–11 and 25–30).

The impact paragraph names `v2.core.account[configuration.*.capability_status_updated]` and `v2.core.account[requirements].updated` as events that can emit the rejected status. It leaves payload shape, delivery, ordering, account eligibility, rejection actions, and restoration unspecified. See [[source-stripe-api-v2-core-accounts-event-types#Account events and follow-up retrieval|Accounts v2 events and follow-up retrieval]] and the separate [[#September 2026 Endive Accounts v2 rejected capability status|stable Endive capability status note]] (preview raw lines 19–21).

### January 2026 preview cross-border payout country expansion

The January 28, 2026 preview adds 15 Global Payouts recipient jurisdictions using Accounts v2. The release points to [Outbound Setup Intents](https://docs.stripe.com/api/v2/money-management/outbound-setup-intents.md?api-version=2026-01-28.preview) for bank-account setup and to [[source-stripe-api-v2-money-management-outbound-payments-create#Required request objects and destination defaults|Outbound Payments]] for cross-border payouts to recipients. The accounts can serve as default destinations. The REST row adds the destination types in read-only `configuration.recipient.default_outbound_destination.type` and gives no request for assigning that readback field. The release gives no sender-market extension, payout currency, bank list, required default, or payout outcome. (January changelog lines 9–37.)

| Recipient jurisdiction | Added destination type |
| --- | --- |
| United Arab Emirates | `ae_bank_account` |
| Antigua and Barbuda | `ag_bank_account` |
| Bahrain | `bh_bank_account` |
| Gambia | `gm_bank_account` |
| Hong Kong | `hk_bank_account` |
| Cambodia | `kh_bank_account` |
| Saint Lucia | `lc_bank_account` |
| Monaco | `mc_bank_account` |
| Madagascar | `mg_bank_account` |
| Malaysia | `my_bank_account` |
| Qatar | `qa_bank_account` |
| Rwanda | `rw_bank_account` |
| Thailand | `th_bank_account` |
| Trinidad and Tobago | `tt_bank_account` |
| Vietnam | `vn_bank_account` |

Python, PHP, Node.js and Go list the enum additions. Ruby, Java and .NET are marked unaffected in the change tables. The direct REST upgrade uses `Stripe-Version: 2026-01-28.preview`. See [[stripe-money-management-v2#Outbound Payments|Money Management v2 Outbound Payments]], the [[source-stripe-api-changelog#April 2025 Global Payouts preview launch|April launch]], and the separately dated [[source-stripe-api-changelog#December 2025 Money Management v2 cross-border payout preview|December recipient-market addition]]. (Lines 33–84.)

### February 2026 preview Global Payouts recipient expansion

The February 25, 2026 preview adds 12 recipient markets for Global Payouts using Accounts v2. Outbound Setup Intents set up the bank accounts, and [[source-stripe-api-v2-money-management-outbound-payments-create#Required request objects and destination defaults|Outbound Payments]] send the payouts. Those accounts can serve as recipient default destinations. REST adds the following types to the read-only `configuration.recipient.default_outbound_destination.type` field (changelog raw lines 9–34).

| Recipient jurisdiction | Added destination type |
| --- | --- |
| Bhutan | `bt_bank_account` |
| Costa Rica | `cr_bank_account` |
| Dominican Republic | `do_bank_account` |
| Guatemala | `gt_bank_account` |
| Moldova | `md_bank_account` |
| North Macedonia | `mk_bank_account` |
| Macao | `mo_bank_account` |
| Mozambique | `mz_bank_account` |
| Peru | `pe_bank_account` |
| Pakistan | `pk_bank_account` |
| Taiwan | `tw_bank_account` |
| Uzbekistan | `uz_bank_account` |

The REST upgrade specifies `Stripe-Version: 2026-02-25.preview`. Python, PHP, Node.js and Go list these additions. The Ruby, Java and .NET change tables mark their SDKs unaffected. The release leaves sender markets, supported currencies and default assignment rules unspecified. See [[stripe-money-management-v2#Outbound Payments|Money Management v2 outbound routes]] (changelog raw lines 36–81).

### March 2026 preview Global Payouts recipient expansion

The March 25, 2026 preview adds Global Payouts recipient bank accounts in three countries. These bank accounts can serve as the recipient's default outbound destination. The REST row adds the following values to the read-only Accounts v2 `configuration.recipient.default_outbound_destination.type` enum.

| Recipient country | Added destination type |
| --- | --- |
| Argentina | `ar_bank_account` |
| Colombia | `co_bank_account` |
| Egypt | `eg_bank_account` |

Stripe names Outbound Setup Intents for setting up the recipient bank accounts and [[source-stripe-api-v2-money-management-outbound-payments-create#Required request objects and destination defaults|Outbound Payments]] for sending payouts. The readback enum leaves default assignment inputs unspecified. The release also leaves sender coverage, currencies, bank eligibility, and settlement unspecified.

Python, PHP, Node.js, and Go list the enum additions. The change tables mark Ruby, Java, and .NET unaffected. The direct REST upgrade uses `Stripe-Version: 2026-03-25.preview`. See [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

### April 2026 preview Global Payouts recipient expansion

The April 22, 2026 preview adds Global Payouts recipient bank accounts in Japan and China. The REST table adds these entries to the read-only Accounts v2 `configuration.recipient.default_outbound_destination.type` enum.

| Recipient country | Added destination type |
| --- | --- |
| Japan | `jp_bank_account` |
| China | `cn_bank_account` |

Stripe names Outbound Setup Intents for preparing the bank accounts and [[source-stripe-api-v2-money-management-outbound-payments-create#Required request objects and destination defaults|Outbound Payments]] for sending the payouts. These bank accounts can serve as default destinations. The release leaves default assignment inputs, sender markets, currency support, and settlement unspecified.

The release also adds `futsu` and `toza` for Japanese bank accounts. Stripe calls this breaking for consumers expecting only `checking` or `savings` in `PayoutMethod.bank_account.bank_account_type`. The REST table names the Payout Method bank-account object branch, Outbound Setup Intent Create and Update `payout_method_data.bank_account`, and the Vault resource labeled `GbBankAccount` and its Create request. The resource name is the table’s literal label. The prose scopes the new account types to Japan and leaves broader geographical implications of that label unverified. Python, PHP, Java, Node.js, and Go list differing binding surfaces. Ruby and .NET are marked unaffected.

The direct REST upgrade uses `Stripe-Version: 2026-04-22.preview`. See the [[source-stripe-api-changelog#April 2025 Global Payouts preview launch|Global Payouts preview launch context]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

- [[source-stripe-api-v2-core-accounts-update#August 2026 preview Accounts v2 default payout methods]] — 2026-08-26.preview reference. Dated default payout method configuration and associated readback.

### May 2026 preview Global Payouts recipient expansion

The May 27, 2026 preview adds 20 Global Payouts recipient destinations. The REST table lists these values on the read-only Accounts v2 `configuration.recipient.default_outbound_destination.type` field.

| Recipient country | Added destination type |
| --- | --- |
| Angola | `ao_bank_account` |
| Azerbaijan | `az_bank_account` |
| Bangladesh | `bd_bank_account` |
| Bolivia | `bo_bank_account` |
| Brazil | `br_bank_account` |
| Chile | `cl_bank_account` |
| Gabon | `ga_bank_account` |
| Ghana | `gh_bank_account` |
| Gibraltar | `gi_bank_account` |
| Honduras | `hn_bank_account` |
| South Korea | `kr_bank_account` |
| Kazakhstan | `kz_bank_account` |
| Laos | `la_bank_account` |
| Niger | `ne_bank_account` |
| Nigeria | `ng_bank_account` |
| Nicaragua | `ni_bank_account` |
| Paraguay | `py_bank_account` |
| Saudi Arabia | `sa_bank_account` |
| San Marino | `sm_bank_account` |
| Uruguay | `uy_bank_account` |

Stripe identifies Outbound Setup Intents for setting up recipient bank accounts and [[source-stripe-api-v2-money-management-outbound-payments-create#Required request objects and destination defaults|Outbound Payments]] for sending payouts. The bank accounts can serve as default destinations. The changelog links Outbound Setup Intents at `2026-05-27.preview` and Outbound Payments at `2026-04-22.preview` (raw line 34). The enum is readback and establishes no assignment input, sender corridor, payout currency or bank settlement timing.

The direct REST upgrade uses `Stripe-Version: 2026-05-27.preview`. Python, PHP, Node.js and Go list the enum additions. Ruby, Java and .NET list no SDK changes. See [[stripe-money-management-v2#Outbound Payments|Money Management v2 outbound routes]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

### July 2026 Dahlia Singapore Accounts v2 additional addresses

The July 29, 2026 Dahlia changelog adds `identity.business_details.additional_addresses` on Accounts v2. Set each address’s `purpose` to `principal_place_of_business` for the business’s primary location or `administrative` for its administrative address. Stripe directs API-based onboarding for Singapore connected accounts to send the applicable purposes when required. In other cases the field is optional and existing requests are unaffected (changelog raw lines 9–17).

The REST table lists the field on [[source-stripe-api-v2-core-accounts-create#Create a configured Account|Accounts v2 Create]], [[source-stripe-api-v2-core-accounts-update#Update a configured Account|Update]], the Account object, and [[source-stripe-api-v2-core-account-tokens-create#Create an Account Token for Accounts v2|Account Token Create]], all under `identity.business_details`. Go and .NET list the object and both Create-linked bindings without a distinct Update link. Direct REST upgrade uses `Stripe-Version: 2026-07-29.dahlia` (changelog raw lines 21–75).

The note gives no complete address or validation schema, account-specific applicability test, or verification result. The Singapore requirements guide has separate implementation details. See [[source-stripe-api-accounts-object#July 2026 Dahlia Singapore Accounts v1 company addresses|the separately documented Accounts v1 addition]] and [[source-stripe-api-changelog#Named release families and preview companions|API changelog navigation]].

## Requirements and examples

The nullable `requirements` object describes active information requirements and deadlines. The separate nullable `future_requirements` object describes requirements that will come into effect. `created` is documented as an RFC 3339 UTC timestamp with millisecond precision. The example illustrates a company account with customer and merchant configuration, selected active capabilities, full Dashboard access and Stripe as the listed fee, loss, and requirements collector. These are example values. Consult operation references for which fields a response includes. (Raw lines 9–104, 138–139 and 159–172.)

- [[source-stripe-api-v2-core-accounts-update#June 2025 preview unsupported capability status]] — 2025-06-30.preview reference. Accounts v2 unsupported capability status and configuration reasons.

- [[source-stripe-api-accounts-object#September 2026 Endive Accounts address diagnostics]] — 2026-09-30.endive reference. Dated address validation diagnostics for Accounts v1 and v2.

### April 2025 preview Accounts v2 payouts capability

In `2025-04-30.preview`, Stripe made payouts a capability in both the `merchant` and `recipient` configurations. Stripe automatically requested the capability when it created a Stripe balance for the account. The release describes two ways to create that balance: applying Merchant configuration or requesting `stripe_balance.stripe_transfers` on Recipient configuration. The payouts capability indicates whether funds in the connected account’s Stripe balance can be paid out to its external account. (April raw line 9.)

That preview removed `requirements.entries.impact.restricts_payouts`. For a requirement that restricts payouts, look for the relevant Merchant or Recipient payouts capability in `requirements.entries.impact.restricts_capabilities.capability`. (April raw lines 13–19.) The upgrade section specifies `Stripe-Version: 2025-04-30.preview` for direct REST requests (line 181). See [[stripe-accounts-v2#Requirements and events]] for the account requirements and event routes.

- [[source-stripe-api-capabilities-object#March 2026 Dahlia Capability risk requirements]] — 2026-03-25.dahlia reference. Dated Capabilities risk requirements and separately scoped Accounts v2 payouts.

### November 2025 preview Accounts v2 Storer euro capability

The November 17, 2025 preview adds an Accounts v2 Storer capability to hold EUR funds in a Financial Account. Stripe says it can be requested in supported regions. The Impact hyperlink identifies `requested` on `configuration.storer.capabilities.holds_currencies.eur` in the [[source-stripe-api-v2-core-accounts-create#Create a configured Account|Create request]]. REST lists `eur` on Account Create, Update, and the object. Separately, `holds_currencies.eur` is a capability value under `requirements.entries[].impact.restricts_capabilities[]`, identifying a restriction. These are distinct request and response surfaces. (Changelog raw lines 9–25.)

Go and .NET list the object and Create-linked parameter types. The restriction enum is listed in the Python, PHP, Node.js, and Go tables. The direct REST upgrade pins `Stripe-Version: 2025-11-17.preview`. The change gives no region list, full request example, or approval evidence. Requesting the capability does not establish activation or funds held. (Changelog raw lines 27–94.)

### November 2025 preview Accounts v2 future requirements

The November 17, 2025 preview introduced `future_requirements` as an includable Accounts v2 property for information Stripe expects to collect later. `requirements` describes information Stripe currently needs to collect. Entries previously held in `requirements` with the requested-reason code `future_requirements` moved to the separate `future_requirements` hash. The note says that if `requirements.entries` is empty, all requested capabilities are active. It gives no equivalent rule for a null or omitted field and no evidence about overall account readiness. (November changelog lines 9–20.)

The REST table lists the Account object, the requested-reason entry and `include` on Create, Retrieve and Update. Its three operation labels all point to the same Create `include` anchor. The table does not establish that the code was removed from every schema. SDK tables list the object property under language-specific spellings, with Python, Java and Node.js also listing Create, Retrieve and Modify/Update parameter bindings. The direct REST upgrade uses `Stripe-Version: 2025-11-17.preview`. (Lines 24–78.)

For operation response fields see [[source-stripe-api-v2-core-accounts-create#Create a configured Account|Accounts v2 Create]], [[source-stripe-api-v2-core-accounts-retrieve#Retrieve an Account and select response fields|Accounts v2 Retrieve]], [[source-stripe-api-v2-core-accounts-update#Update a configured Account|Accounts v2 Update]] and [[source-stripe-api-includable-response-values#Summary|include-dependent response values]]. See [[source-stripe-api-changelog#Named release families and preview companions|API changelog]] and [[stripe-accounts-v2#Requirements and events|Accounts v2 requirements and events]] for navigation.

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

- [[raw/stripe-api-v2-core-accounts-object-2026-12-29|December 29, 2026 · The Account object]]

- [[raw/stripe-changelog-endive-2026-09-30-rejected-accounts-v2-capabilities-2026-11-07|September 30, 2026 Endive Accounts v2 rejected capability status changelog]]
- [[raw/stripe-changelog-endive-2026-09-30-rejected-accounts-v2-capabilities-preview-2026-11-07|September 30, 2026 preview Accounts v2 rejected capability status changelog]]
- [[raw/stripe-changelog-dahlia-2026-05-27-cross-border-payouts-20-new-bank-account-types-2026-11-07|May 2026 Global Payouts recipient expansion changelog]]
- [[raw/stripe-changelog-dahlia-2026-07-29-accounts-v2-address-fields-2026-11-07|July 2026 Dahlia Singapore Accounts v2 additional addresses changelog]]
- [[raw/stripe-changelog-clover-2026-02-25-cross-border-payouts-new-countries-2026-11-07|February 25, 2026 preview Global Payouts recipient expansion changelog]]
- [[raw/stripe-changelog-dahlia-2026-03-25-cross-border-payouts-new-countries-2026-11-07|March 2026 preview Global Payouts recipient expansion changelog]]
- [[raw/stripe-changelog-dahlia-2026-04-22-cross-border-payouts-new-countries-2026-11-07|April 2026 preview Global Payouts recipient expansion changelog]]
- [[raw/stripe-changelog-clover-2025-10-29-v2-representative-declaration-2026-11-07|October 29, 2025 preview Accounts v2 representative attestation changelog]]
- [[raw/stripe-changelog-clover-2025-11-17-account-v2-storer-config-eur-2026-11-07|November 17, 2025 preview Accounts v2 Storer euro capability changelog]]
- [[raw/stripe-changelog-clover-2025-11-17-accounts-v2-future-requirements-2026-11-07|November 17, 2025 preview Accounts v2 future requirements changelog]]
- [[raw/stripe-changelog-clover-2025-11-17-accounts-v2-requirements-collection-2026-11-07|November 17, 2025 preview Accounts v2 requirements collection changelog]]
- [[raw/stripe-changelog-clover-2025-12-15-accounts-v2-capabilities-remove-requested-2026-11-07|December 15, 2025 preview Accounts v2 capability requested field removal changelog]]
- [[raw/stripe-changelog-clover-2026-01-28-cross-border-payouts-new-countries-2026-11-07|January 28, 2026 preview cross-border payout country expansion changelog]]
- [[raw/stripe-changelog-clover-2025-09-30-moving-identity-fields-2026-11-07|September 30, 2025 preview Accounts v2 defaults profile migration changelog]]
- [[raw/stripe-changelog-basil-2025-04-30-payouts-are-now-a-capability-2026-11-07|April 30, 2025 Accounts v2 payouts capability changelog]]
- [[raw/stripe-changelog-basil-2025-06-30-accounts-api-v2-proof-of-address-2026-11-07|June 30, 2025 Accounts v2 proof of address preview changelog]]
- [[raw/stripe-api-v2-core-accounts-object-2026-11-07|November 2026 Accounts v2 Account Object reference]]

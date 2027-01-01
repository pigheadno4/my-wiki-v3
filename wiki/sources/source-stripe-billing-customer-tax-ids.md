---
title: "Stripe Billing — Customer Tax IDs"
type: source
date_ingested: 2026-11-08
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/customer/tax-ids"
raw_files:
  - "stripe-billing-customer-tax-ids-2026-12-29.md"
  - "stripe-changelog-dahlia-2026-07-29-canary-islands-tax-id-type-2026-11-07.md"
  - "stripe-changelog-basil-2025-04-30-add-tax-ids-2026-11-07.md"
  - "stripe-changelog-acacia-2024-12-18-tax-ids-19-new-countries-2026-11-07.md"
  - "stripe-api-tax-ids-create-2026-11-07.md"
  - "stripe-api-tax-ids-customer-delete-2026-11-07.md"
  - "stripe-api-tax-ids-object-2026-11-07.md"
  - "stripe-api-tax-ids-retrieve-2026-11-07.md"
  - "stripe-billing-customer-tax-ids-2026-11-07.md"
  - "stripe-billing-customer-tax-ids-2026.md"
tags: [stripe, billing, tax, tax-ids, vat, eu-vat, invoices, customers, validation]
---

## December 29, 2026 · Customer Tax IDs

Adding a customer tax ID displays it in invoice and credit note PDF headers, even if the ID is invalid on the invoice. The December guide marks Uzbekistan TIN (`uz_tin`) as affecting Stripe Tax calculations, subject to applicable law and the required number format.

- Manage IDs through the Dashboard, customer portal or Tax ID API. To update an ID, delete it and create another. You remain responsible for customer information accuracy. Stripe checks government records only for AU ABN, EU VAT and GB VAT and does not continuously revalidate IDs.
- When verification finishes, inspect `data.object.verification.status` in the Customer snapshot event `customer.tax_id.updated`. For a customer-configured Account, retrieve the Tax ID referenced by `related_object` in the thin event `v1.customer.tax_id.updated` and inspect `verification.status`. The Account event reference is marked preview. Handle `unverified` according to your compliance requirements and manually verify an ID when validation is `unavailable`.

On 2026-11-07, `uz_tin` had a tax calculation impact of `No`. On 2026-12-29 it read `Yes`. Uzbekistan VAT (`uz_vat`) remained `Yes` in both tables (both captures, lines 174–175). Both guides retained the applicable-law and required-format conditions and format-only validation for Uzbekistan IDs (lines 182–186, 219, 242). Only the example placeholders changed for the Accounts v2 owner and deletion target (both captures, lines 276, 293).

Evidence — [[raw/stripe-billing-customer-tax-ids-2026-12-29|Customer Tax IDs, December 29]] · Supported Tax ID types, lines 174–182. Validation, lines 184–219 and 231–247. Manage tax IDs, lines 249–295.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

Stripe Billing's customer tax ID guide covers storing, validating, and rendering customer tax IDs. The 2026-11-07 capture adds an explicit format-versus-government validation comparison and separate verification-event paths for v1 Customers and customer-configured Accounts. The 2026-05-13 capture remains below as historical evidence. Neither capture establishes account-specific availability or a tax outcome for a particular customer.

- [[raw/stripe-changelog-2018-08-23-customers-provide-tax-info-object-2026-11-07]] — 2018-08-23 archived Stripe API reference. Historical Customer tax information.

## Key takeaways

- Customer tax IDs appear in invoice and credit note PDF headers in both captures. The dated supported-type tables, enums, examples, and "Impact in Tax Calculation" column are in the raw pages; the November table adds types including `au_acn`, `au_wpn`, `cz_dic`, `fr_siren`, `fr_siret`, and `fr_spi`. The row examples do not establish account eligibility.
- The table's "Yes" flag carries a legal-condition footnote. The November guide says Stripe Tax applies reverse charge or zero rate according to applicable laws when the number has the required format, regardless of the government verification result. A "Yes" row alone is not an unconditional B2B exemption or proof of government verification.
- Stripe checks AU ABNs against the Australian Business Register, EU VAT numbers against VIES, and GB VAT numbers against HMRC. These checks establish tax ID validity, not a match of the customer's name and address; for ABNs, GST registration matching is also the user's responsibility. Other types receive format checks only, without government-database validation. The customer remains responsible for information accuracy, an invoice can show an invalid ID, and Stripe does not keep validating IDs over time.
- For a tax ID saved to a v1 Customer, the November guide says to listen for the `customer.tax_id.updated` snapshot event and inspect `data.object.verification.status`. For a customer-configured Account, it says to listen for the `v1.customer.tax_id.updated` thin event, retrieve the Tax ID through `related_object`, then inspect `verification.status`. It says an event is sent when verification finishes; it does not establish an event for every status transition. The Account event reference linked in the capture uses `api-version=preview`; availability and rollout are not established here.
- The listed verification statuses are `pending`, `verified`, `unverified`, and `unavailable`. Handle `unverified` according to your compliance requirements; if automatic validation is `unavailable`, manually verify the ID.
- IDs can be managed through the Dashboard, customer portal, or Tax ID API. Updating an ID means deleting the old ID and creating another. The captured API examples distinguish `owner[customer]={{CUSTOMER_ID}}` for Customers v1 from `owner[customer_account]={{CUSTOMERACCOUNT_ID}}` for Accounts v2; the latter concerns a customer-configured Account.

- [[source-stripe-api-tax-ids]] — Customer-nested and top-level Tax ID API routes, document display and Customer events.

- [[raw/stripe-api-tax-ids-customer-create-2026-11-07]] — Create a Tax ID using the Customer-nested v1 operation.

- [[raw/stripe-api-tax-ids-customer-list-2026-11-07]] — List Tax IDs scoped to a Customer ID.

- [[raw/stripe-api-tax-ids-list-2026-11-07]] — List Tax IDs with default self ownership or a documented explicit owner selector.

- [[raw/stripe-changelog-acacia-2024-09-30-adds-tax-id-type-hr-oib-croatian-personal-id-number-2026-11-07]] — 2024-09-30.acacia reference. Acacia Croatian OIB type.

- [[raw/stripe-changelog-acacia-2024-09-30-switzerland-tax-uid-2026-11-07]] — 2024-09-30.acacia reference. Acacia Switzerland UID.

- [[raw/stripe-changelog-clover-2026-01-28-polish-nip-tax-id-type-2026-11-07]] — 2026-01-28.clover reference. Dated Polish NIP Tax ID enum addition.

- [[source-stripe-billing-customer-tax-ids#November 2026 Create Tax ID API]] — Later Tax ID Create request and owner scopes.

- [[source-stripe-billing-customer-tax-ids#November 2026 Tax ID Object]] — Later Tax ID object type and response details.

- [[raw/stripe-changelog-clover-2026-02-25-sri-lanka-tax-id-2026-11-07]] — 2026-02-25.clover reference. Dated Sri Lanka Tax ID types.

- [[source-stripe-invoicing-australia-invoicing#November 2026 Stripe invoicing in Australia]] — Australian tax invoice presentation and Dashboard setup scope.

- [[source-stripe-invoicing-e-invoicing#Stripe and provider responsibilities]] — E-invoice generation and delivery boundary, identifiers and rejection paths.

### July 2026 Dahlia Canary Islands customer tax ID

The July 29, 2026 Dahlia changelog introduces Tax ID `type=ic_nif` for the Canary Islands Número de Identificación Fiscal under IGIC. Stripe says the identifier follows the same format as `es_cif`, has no automated verification, and always returns `unverified` as its verification status. The capture gives no exact character pattern, legacy-ID migration, verification example, or legal or tax-calculation outcome (changelog raw lines 9–15).

The REST table names returned type fields on Checkout Session, Invoice, Tax Calculation, Tax Transaction and Tax ID. Request rows cover Customer Create `tax_id_data[].type`; Invoice Create Preview and Tax Calculation Create `customer_details.tax_ids[].type`; and both Customer-nested and top-level Tax ID Create `type`. The broader prose mentions Customer Tax ID listing and Tax Settings, which have no corresponding rows in this change table. Direct REST upgrade uses `Stripe-Version: 2026-07-29.dahlia` (changelog raw lines 11–23 and 65–72). See [[source-stripe-api-tax-ids#Customer-nested and top-level routes|Tax ID operation map]] and [[source-stripe-api-changelog#Named release families and preview companions|API changelog navigation]].

## Detail locators

- Supported types and tax-impact footnote: November raw lines 13–182; May raw lines 12–162. The November examples include a changed `ng_tin` example (line 132 versus May line 117); treat examples as examples.
- Validation scope, government checks, responsibility, and noncontinuous validation: November lines 184–219; May lines 164–184.
- Sandbox magic IDs `000000000` (successful), `111111111` (unsuccessful), and `222222222` (pending indefinitely) apply to AU ABN, EU VAT, or GB VAT types: November lines 221–229; May lines 186–194. They do not demonstrate a live tax result.
- Object-specific events, statuses, unavailable handling, and conditional Stripe Tax treatment: November lines 231–242. The May page's earlier Customer webhook wording is at lines 196–205.
- Dashboard, portal, API management and the two owner-specific creation examples: November lines 249–295; May lines 207–253.
- For additional tax ID types, the May capture points to `stripe-tax@stripe.com` (line 8); the November capture points to Stripe support (line 9). The change of guide text does not establish that the old address stopped working.

- [[raw/stripe-changelog-acacia-2024-11-20-li-vat-2026-11-07]] — 2024-11-20.acacia reference. Liechtenstein VAT Tax ID type.

- [[raw/stripe-changelog-dahlia-2026-04-22-new-tax-id-types-support-2026-11-07]] — 2026-04-22.dahlia reference. Dated additional Tax ID type values.

- [[raw/stripe-invoicing-customer-tax-ids-2026-11-07]] — Dated Invoicing counterpart to the customer tax ID guide.

### December 2024 Acacia tax IDs for 19 countries

The `2024-12-18.acacia` changelog adds tax ID types for 19 countries. Its REST table lists `al_tin` separately with the same surfaces as the other 18 values: `am_tin`, `ao_tin`, `ba_tin`, `bb_tin`, `bs_tin`, `cd_nif`, `gn_nif`, `kh_tin`, `me_pib`, `mk_vat`, `mr_nif`, `np_pan`, `sn_ninea`, `sr_fin`, `tj_tin`, `ug_tin`, `zm_tin`, and `zw_tin` (changelog raw lines 5–24, 90–97).

- Request rows cover Customer Create `tax_id_data[].type`, Invoice Create Preview and the two legacy Upcoming Invoice inputs, Tax Calculation Create `customer_details.tax_ids[].type`, and top-level Tax ID Create `type`.
- Object rows cover Checkout Session `customer_details.tax_ids[].type`, Invoice `customer_tax_ids[].type`, Tax Calculation and Tax Transaction `customer_details.tax_ids[].type`, and `TaxId.type`.
- Python additionally lists Customer-nested Tax ID Create. See [[source-stripe-api-tax-ids#Customer-nested and top-level routes|the Tax ID operation map]] and the changelog's separate binding tables. The enum additions give no verification, legal-treatment or Tax Registration rules (changelog raw lines 17–24, 30–86).

### April 2025 Basil tax ID enum additions

The April 30 release pins `Stripe-Version: 2025-04-30.basil`. Its REST tables list ten new values: `aw_tin`, `az_tin`, `bd_bin`, `bf_ifu`, `bj_ifu`, `cm_niu`, `cv_nif`, `et_tin`, `kg_tin` and `la_tin` (changelog raw lines 17–22, 66–73).

> [!warning] Contradiction
> The heading says ten countries and both REST enum rows list ten additions. The body names eleven countries, including the Philippines. The enum rows supply no corresponding Philippine value, so the capture leaves any Philippine addition in this release unresolved (changelog raw lines 5–22).

- **Create inputs.** Customer Create `tax_id_data[].type`, Invoice Create Preview and Tax Calculation Create `customer_details.tax_ids[].type`, and top-level Tax ID Create `type`.
- **Object fields.** Checkout Session, Tax Calculation and Tax Transaction `customer_details.tax_ids[].type`, Invoice `customer_tax_ids[].type`, and `TaxId.type`.

The REST rows and SDK bindings have distinct scope. For example, Python, Java and Node.js also name Customer-nested Tax ID Create in their binding tables, while Ruby and .NET are marked unaffected (changelog raw lines 17–62). The enum additions give no format or verification rule and no tax outcome. The linked Tax Registration expansion covers a separate resource (changelog raw lines 154–156). See the [[source-stripe-api-tax-ids#Customer-nested and top-level routes|Tax ID API family]] and [[source-stripe-api-changelog#Named release families and preview companions|Basil release navigation]].

## November 2026 Create Tax ID API

The [November 7 Create reference](https://docs.stripe.com/api/tax_ids/create) documents `POST /v1/tax_ids` to create an account or Customer Tax ID. Supply a required `type` enum value and a required string `value`. The optional `owner` defaults to `owner[type]=self`. The endpoint returns the created `tax_id` (Create raw lines 5–17 and 39–188).

The billing guide’s explicit-owner examples send `owner[type]=customer` with `owner[customer]` for Customers v1 or `owner[customer_account]` for a customer-configured Accounts v2 Account. Both examples use the top-level API. See the [[source-stripe-api-tax-ids|Tax IDs API family]] for the separate Customer-nested path (November Billing guide raw lines 262–288).

The Create reference’s `2026-10-28.endive` example omits `owner` and illustrates a non-live, self-owned EU VAT ID with `verification=null`. Creation and verified status are separate (Create raw lines 11–37).

## November 2026 Delete Customer Tax ID API

The [November 7 Customer Delete reference](https://docs.stripe.com/api/tax_ids/customer_delete) deletes an existing `tax_id` through `DELETE /v1/customers/{customer_id}/tax_ids/{tax_id}`. Both IDs are required. Success returns an object with a deletion indicator, and a nonexistent Tax ID raises an error. This is the Customer-nested v1 route in the [[source-stripe-api-tax-ids|Tax IDs family map]] (Customer Delete raw lines 5–7, 18–24, and 26–44).

> [!warning] Customer ownership in the example
> The `2026-10-28.endive` example deletes under a Customer, but its setup separately creates the Customer and submits `POST /v1/tax_ids` with no `owner` (Customer Delete raw lines 9–24). The [[#November 2026 Create Tax ID API|top-level Create reference]] defaults omitted owner to `owner[type]=self` (Create raw lines 183–184). The shown setup leaves the Customer-to-Tax-ID association unestablished. Its `deleted=true` fixture illustrates the response shape.

## November 2026 Tax ID Object

The [November 7 object reference](https://docs.stripe.com/api/tax_ids/object) defines `tax_id` with separate `type` and `value`. The nullable `country` is a two-letter ISO code. The nullable `customer` identifies a Customer and can be expanded. Nullable `customer_account` is the ID of the Account representing the customer. The nullable `owner` object describes which account or customer owns the Tax ID (Tax ID object raw lines 27–54 and 193–197).

Some legacy Tax IDs have `type=unknown`. This is a value on the returned object. Use the [[#November 2026 Create Tax ID API|Create reference]] for the request enum (Tax ID object raw lines 53–55 and 175–184).

The non-live example shows a self-owned German EU VAT Tax ID with `customer=null` and `verification=null`. The resource’s nullable `verification` contains verification information when populated. For the guide’s separate Customer and customer-configured Account verification event routes, see [[#Key takeaways]] (Tax ID object raw lines 9–25 and 193–197).

## November 2026 Retrieve Tax ID API

The [November 7 Retrieve reference](https://docs.stripe.com/api/tax_ids/retrieve) documents `GET /v1/tax_ids/{tax_id}` for an account or Customer Tax ID. A valid Tax ID returns the `tax_id` object. The top-level path takes only the Tax ID. See the [[source-stripe-api-tax-ids|Tax IDs family map]] for the separate Customer-nested retrieval route (Retrieve raw lines 5–7, 16–22, and 44–51).

The `2026-10-28.endive` example shows a non-live, self-owned ID with null `customer` and `verification`. Customer-owned retrieval is described by the endpoint prose. The example leaves cross-account access and verification outcomes unspecified (Retrieve raw lines 18–42).

## Related

- [[stripe-tax]] — Stripe Tax concept and reciprocal source route
- [[stripe-tax-id-element]] — Tax ID Element UI component
- [[stripe-subscriptions]] — subscriptions concept
- [[stripe]] — company page

- [[raw/stripe-api-tax-ids-customer-retrieve-2026-11-07]] — Retrieve a Customer Tax ID by Customer ID and Tax ID.

- [[raw/stripe-api-tax-ids-delete-2026-11-07]] — Delete a Tax ID through the top-level API and consult its separate owner scope.

## Raw Sources

- [[raw/stripe-billing-customer-tax-ids-2026-12-29|December 29, 2026 · Customer Tax IDs]]

- [[raw/stripe-changelog-dahlia-2026-07-29-canary-islands-tax-id-type-2026-11-07|July 2026 Dahlia Canary Islands customer tax ID changelog]]
- [[raw/stripe-changelog-basil-2025-04-30-add-tax-ids-2026-11-07|April 30, 2025 Basil Tax ID enum changelog]]
- [[raw/stripe-changelog-acacia-2024-12-18-tax-ids-19-new-countries-2026-11-07|Tax ID types for 19 countries, 2024-12-18.acacia]]
- [[raw/stripe-api-tax-ids-create-2026-11-07|Create Tax ID API, captured 2026-11-07]]
- [[raw/stripe-api-tax-ids-customer-delete-2026-11-07|Delete Customer Tax ID API, captured 2026-11-07]]
- [[raw/stripe-api-tax-ids-object-2026-11-07|Tax ID object reference, captured 2026-11-07]]
- [[raw/stripe-api-tax-ids-retrieve-2026-11-07|Retrieve Tax ID API, captured 2026-11-07]]
- [[raw/stripe-billing-customer-tax-ids-2026-11-07|Stripe Billing Customer Tax IDs, captured 2026-11-07]] — full guide, 295 lines
- [[raw/stripe-billing-customer-tax-ids-2026|Stripe Billing Customer Tax IDs, captured 2026-05-13]] — prior full guide, 253 lines

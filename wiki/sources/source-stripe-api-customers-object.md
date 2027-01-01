---
title: "Stripe — Customer object"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/customers/object"
raw_files:
  - "stripe-invoicing-customer-2026-12-29.md"
  - "stripe-invoicing-customer-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-additional-shared-fields-customer-sharing-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-06-24-customer-object-redaction-details-2026-11-07.md"
  - "stripe-changelog-clover-2025-10-29-tax-provider-customer-location-2026-11-07.md"
  - "stripe-api-customers-object-2026-11-07.md"
tags: [stripe, customers, billing, invoice-balance, delinquency, api]
---

## December 29, 2026 · Customers

Stripe Invoicing users can create a `Customer` in the Dashboard or through the API for one-off invoices or subscriptions. The customer invoice balance records adjustments for future invoices, and the default currency locks once you assign a currency, invoice the customer or set a customer credit balance.

- Check for an existing customer before creating one. The Dashboard’s Customers page requires **Name** and **Account email**. Attaching a matching Stripe profile to autofill business information is optional. The API example supplies an email and a default payment method.
- For a minimal profile, set the customer’s name and email address and store your application’s internal customer ID in the Customer’s `metadata`. The Smart Retries recommendation applies to Invoicing Plus users.
- Customer-configured `Account` objects are an alternative. The guide describes Accounts v2 as generally available for Connect and Global Payouts and in public preview for other Stripe users.
- The customer invoice balance, also called the customer credit balance, can offset invoices. It is neither a payment method nor a billing credit grant and holds no bank transfer funds.
- For billing in another currency, follow the multi-currency customer guide. A customer can’t have two active subscriptions in different currencies.
- You’re responsible for correct invoice tax information. Choose **Taxable**, **Exempt** or **Reverse charge** under the customer’s **Tax status**, or set `tax_exempt` through the API.

On November 7, 2026, the payment table grouped customer credit balance with payment options and advised creating a customer per currency, although Common tasks already linked to billing the same customer in another currency (lines 107, 117, 121). On December 29, 2026, the table distinguishes invoice adjustments from payment methods and billing credit grants, directs readers to the same-customer workflow, retains the default currency lock and specifies the active-subscription restriction. Common tasks excludes bank transfer funds from the ledger (lines 107, 117, 121). December adds Global Payouts alongside Connect in the Accounts v2 general availability wording, retains public preview for other users, moves the optional profile autofill explanation and replaces the tax enum and default explanation with customer-level settings and an API update link (both captures, lines 13–15, 25–33, 109). These edits establish neither a rollout date nor a changed tax default.

Evidence — [[raw/stripe-invoicing-customer-2026-12-29|Customers, December 29]] · December 29, 2026, lines 9–35 and 57–75 for customer creation and Accounts v2, lines 77–99 for profiles and localization, Customer properties lines 101–109 and Common tasks lines 111–123 for balances, currencies and tax settings.

Related — [[stripe]] · [[stripe-invoicing]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The 2026-11-07 [[stripe|Stripe]] REST reference describes the Customers v1 `customer` object. Its nullable `customer_account` identifies an Account representing a customer and can be used with a v1 API that accepts that parameter. The legacy `default_source` is an expandable source ID. For PaymentMethods API instruments, the reference points to `invoice_settings.default_payment_method` (raw lines 40–74).

## November 2026 Invoicing customer profiles

The [November 7, 2026 Invoicing Customer guide](https://docs.stripe.com/invoicing/customer) recommends checking for an existing record in the Dashboard or by exact email using Customer List before creating one. In the Dashboard, supply at least the name and account email and optionally attach a matched [[source-stripe-get-started-account-profile#November 2026 Stripe account business profile|Stripe profile]] to autofill business information. You can also add a Customer while creating an invoice. The Customer Create example supplies `payment_method` and `invoice_settings[default_payment_method]`. The guide scopes its Smart Retries recommendation to Invoicing Plus and separately describes [[source-stripe-accounts-v2-use-accounts-as-customers#Overview|customer-configured Accounts v2]] as generally available for Connect users and in public preview for other users (Invoicing Customer raw lines 5–35 and 57–75).

- [[source-stripe-invoicing-dashboard#November 2026 Stripe Invoicing in Dashboard]] — The Create Invoice editor can add a customer by name alone, with email optional in that editor.

A minimal profile has an email, name and internal customer ID in metadata. Record the Stripe Customer ID in the application's customer model. The guide uses email for failed-payment and required-action notifications. Use billing address for invoices, credit notes and receipts, and shipping address for physical delivery. Ordered `preferred_locales` localize invoice and receipt emails and PDFs, and credit-note PDFs (Invoicing Customer raw lines 77–99).

The Customer properties table describes the default currency locking after assigning a currency, invoicing the Customer or setting a customer credit balance, and suggests separate Customers for multiple currencies. The guide also points to [[source-stripe-invoicing-multi-currency-customers#November 2026 multi-currency invoicing|the separate workflow for billing the same Customer in a non-default currency]]. That workflow has its own eligibility (Invoicing Customer raw lines 101–121).

The guide puts invoice tax information with the business and labels `tax_exempt=none` as the taxable default, `reverse` for customer-paid invoice tax, and `exempt` for an exempt customer. Multiple Customer tax IDs can appear in the header of invoice and credit-note PDFs. For the effects and balance constraints relevant to deletion, see [[source-stripe-api-customers-delete#Cash balance and historical retrieval|the separate Customer Delete reference]] (Invoicing Customer raw lines 49–55, 109 and 119).

## Invoice balance representations

| Customer field | Scope | Negative | Positive |
| --- | --- | --- | --- |
| `balance` | Scalar, default currency | Credit for the next invoice | Amount owed added to the next invoice |
| `invoice_credit_balance` | Map, requested with `expand` | Amount owed in that currency | Credit in that currency |

Both fields track amounts Stripe has not yet successfully applied to an invoice. They do not represent unpaid invoices. Application occurs after finalization, with a currency match for the map. Preserve the documented opposite sign conventions when reading these fields. The separate Customer Balance Transaction API has its own amount and ending-balance fields (raw lines 51–52, 97–98).

Separately, `cash_balance` is requested using `expand`. Its funds can be applied toward PaymentIntents when the source is `cash_balance`. `settings.reconciliation_mode` describes manual or automatic application (raw lines 59–60).

- [[raw/stripe-changelog-2019-10-17-renames-account-balance-customer-object-2026-11-07]] — 2019-10-17 archived Stripe API reference. Customer balance field rename.

## Customer delinquency and subscription status

`delinquent` tracks the latest state change on any invoice for the Customer. Automatic payment failure or passing the invoice due date sets it to true. Paying an invoice or marking it uncollectible through the API sets it to false, even if that invoice is unrelated to the subscription invoice being inspected. Dunning that makes an invoice uncollectible does not reset it to false. For the latest invoice on a subscription, the reference directs readers to `subscription.status` (raw lines 76–81).

## Response details

The object describes `sources`, `subscriptions`, `tax`, and `tax_ids` as omitted by default and requested via `expand`. The separate Customer Bank Accounts List reference gives different wording about default source visibility. See [[source-stripe-legacy-apis#List a Customer's legacy bank accounts]] for that discrepancy. Raw lines 9–38 show one test-mode Customer, and raw lines 100–150 cover invoice settings, sequencing, shipping, taxes, sources and test clock (raw lines 130–147).

- [[source-stripe-billing-subscriptions-quantities#Independent Subscriptions and Customer lookup]] — November product guide for listing a Customer’s independent subscriptions and planning reliable retrieval.

- [[raw/stripe-changelog-2012-07-09-customers-no-longer-uncaptured-field-2026-11-07]] — 2012-07-09 historical Stripe API change. Customers no longer include the uncaptured field.

- [[raw/stripe-changelog-2013-07-05-customers-include-cards-sublist-default-card-field-2026-11-07]] — 2013-07-05 historical Stripe API change. Customers now include a cards sublist and default_card field.

- [[raw/stripe-changelog-2012-07-09-2026-11-07]] — Historical 2012-07-09 release navigator and linked change notes.

- [[raw/stripe-changelog-2014-01-31-customers-support-multiple-subscriptions-2026-11-07]] — 2014-01-31 historical Stripe API change. Customers now support multiple subscriptions.

- [[raw/stripe-changelog-2015-02-18-customers-have-source-field-accepts-source-card-2026-11-07]] — February 2015 archived Customer `sources` and `default_source` fields and the `customer.source.*` event renames.

- [[raw/stripe-changelog-2018-07-27-stripe-validates-email-addresses-customers-2026-11-07]] — 2018-07-27 archived Stripe API reference. Customer email validation.

- [[raw/stripe-changelog-2018-08-23-customers-provide-tax-info-object-2026-11-07]] — 2018-08-23 archived Stripe API reference. Historical Customer tax information.

- [[raw/stripe-changelog-2018-10-31-descriptions-customers-character-limit-2026-11-07]] — October 2018 archived 350-character limit for Customer `description`.

- [[raw/stripe-changelog-2019-10-17-renames-account-balance-customer-object-2026-11-07]] — 2019-10-17 archived Stripe API reference. Customer balance field rename.

- [[raw/stripe-changelog-2019-12-03-removes-deprecated-tax-information-fields-2026-11-07]] — 2019-12-03 archived Stripe API reference. Historical removal of Customer tax information fields.

- [[raw/stripe-changelog-2020-08-27-deprecates-auto-expansion-customer-sources-2026-11-07]] — 2020-08-27 archived Stripe API reference. Explicit expansion of Customer sources.

- [[raw/stripe-changelog-2020-08-27-deprecates-auto-expansion-customer-subscriptions-2026-11-07]] — 2020-08-27 archived Stripe API reference. Explicit expansion of Customer subscriptions.

- [[raw/stripe-changelog-2020-08-27-deprecates-auto-expansion-tax-id-customer-2026-11-07]] — 2020-08-27 archived Stripe API reference. Explicit expansion of Customer tax IDs.

- [[raw/stripe-changelog-2022-08-01-removes-default-currency-customer-object-2026-11-07]] — 2022-08-01 reference. Historical removal of Customer default currency.

- [[raw/stripe-changelog-acacia-2024-09-30-invoice-rendering-template-parameter-2026-11-07]] — Acacia template field support.

- [[source-stripe-api-customers-create#September 2025 Clover Customer business and individual names]] — 2025-09-30.clover reference. Dated Customers v1 name fields and separate request and response paths.

### October 2025 preview Customer tax location provider

The October 29, 2025 preview adds `tax.provider` to the Customer v1 response object. Stripe says the field identifies whether Stripe or a third-party tax provider resolved the location when validating the customer address. The REST and SDK change tables place the field on the Customer object’s tax branch. The direct REST upgrade pins `Stripe-Version: 2025-10-29.preview`. (Changelog raw lines 9–21, 23–63 and 67–74.)

This response field describes the address resolver. The changelog gives no exact provider values, response inclusion rule, or input for choosing the provider. See [[source-stripe-api-tax-settings-object#September 2025 Clover default Tax calculation provider|Tax calculation provider settings]], [[source-stripe-billing-taxes-collect#April 2025 preview automatic tax providers|automatic tax provider fields on billing objects]], and [[stripe-tax#Accounts v2 vs Customers v1|Stripe Tax customer models]] for those separately scoped routes.

### June 2026 preview Customer redaction details

The June 24, 2026 preview changelog adds the `redaction` hash to the returned Customer object. Stripe describes it as information about data removed or hidden from the customer record, including the type of data and when the redaction occurred. Stripe advises checking the hash for data availability before processing customer information when the integration relies on specific fields. The REST change table lists Customer and the direct upgrade specifies `Stripe-Version: 2026-06-24.preview` (changelog raw lines 9–23 and 69–76).

The note leaves child field names, nullability, field coverage, access rules and any association with a particular job unspecified. See [[source-stripe-api-privacy-redaction-job#Overview|Privacy Redaction Job]] for the separately documented API and [[source-stripe-api-changelog#Named release families and preview companions|API changelog]] for version navigation.

### September 2026 Endive additional shared Customer fields

The September 30, 2026 Endive release adds eight synchronized Customer fields for [Customer and Payment Method Sharing](https://docs.stripe.com/get-started/account/orgs/sharing/customers-payment-methods.md): `description`, `tax_ids`, `preferred_locales`, `metadata`, `business_name`, `shipping`, `tax_exempt`, and `invoice_prefix`. An update to any of these fields from any account in the sharing group automatically propagates across that group (changelog raw lines 9–22).

The `tax_ids` bullet points to the `description` anchor, so the prose list is the evidence for its inclusion. The release leaves group setup, propagation timing, concurrent-update resolution and response expansion unspecified. The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive` (raw lines 26–33).

- [[source-stripe-get-started-account-orgs-sharing-customers-payment-methods#November 2026 Stripe organization customer and payment method sharing]] — Organization customer sharing configuration, eligibility and dependent payment methods.

- [[source-stripe-get-started-account-orgs-sharing-customers-payment-methods-how-sharing-works#November 2026 Stripe organization sharing behavior]] — Shared customer and payment method behavior across organization accounts.

## Related

- [[stripe-customer-balance#Invoice Balance (Credit Balance)]] — invoice and cash balance contexts
- [[source-stripe-customer-balance#Invoice Balance Transaction API object]] — separate transaction amount and ending balance
- [[stripe-subscriptions#Subscription Statuses]] — status on the subscription object
- [[source-stripe-accounts-v2-use-accounts-as-customers]] — Accounts v2 customer representation

- [[source-stripe-api-payment-methods-customer-list]] — List PaymentMethods on this Customer resource. The generic List API has its own filters.

## Raw Sources

- [[raw/stripe-invoicing-customer-2026-12-29|December 29, 2026 · Customers]]

- [[raw/stripe-invoicing-customer-2026-11-07|Invoicing Customer profiles guide, captured 2026-11-07]]
- [[raw/stripe-changelog-endive-2026-09-30-additional-shared-fields-customer-sharing-2026-11-07|September 2026 Endive additional shared Customer fields]]
- [[raw/stripe-changelog-dahlia-2026-06-24-customer-object-redaction-details-2026-11-07|June 2026 preview Customer redaction details changelog]]
- [[raw/stripe-changelog-clover-2025-10-29-tax-provider-customer-location-2026-11-07|October 29, 2025 preview Customer tax location provider changelog]]
- [[raw/stripe-api-customers-object-2026-11-07|2026-11-07 Customer object API reference]]

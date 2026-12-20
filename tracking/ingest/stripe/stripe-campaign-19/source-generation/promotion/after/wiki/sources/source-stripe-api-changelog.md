---
title: "Stripe API Changelog"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/changelog"
raw_files:
  - "stripe-changelog-2026-11-07.md"
tags: [stripe, api, changelog, versioning, migration]
---

## How to read the changelog

The November 7, 2026 capture is an index of Stripe changes by release. Each row records the change title, affected products, breaking-change label, and category. Start with the exact dated version heading, then use the category to distinguish `api` changes from `stripejs` changes. Follow a verified change note for migration steps and the relevant API reference or SDK documentation for operation or package behavior.

## Named release families and preview companions

| Release family | Selected rows in the captured index |
| --- | --- |
| Endive | `2026-10-28.endive` lists expired Customer Portal session recovery and subscription pausing as non-breaking Billing API changes. `2026-10-28.preview` separately lists breaking Treasury and v2 changes, including Financial Address and Received Credit shape updates. `2026-09-30.endive` marks Trial Offer and v1 thin-event general availability as non-breaking API changes. Its Checkout Session and Payment/Setup Intent payment method type removals are breaking API rows, while the related Elements removal is a breaking Stripe.js row. `2026-09-30.preview` separately lists Trial Offer archiving and end-behavior settings as a breaking Billing API change (lines 11–50, 116–226). |
| Dahlia | `2026-07-29.dahlia` lists adding the allowed payment method types parameter for Payment and Setup Intents as a non-breaking API change. `2026-08-26.preview` separately lists removing support for specifying payment method types for those Intents as a breaking API change. `2026-08-26.dahlia` lists the subscription item limit increase as a non-breaking API change. `2026-03-25.dahlia` lists the Checkout Session UI mode enum update as a breaking API change and the Embedded Checkout initializer rename as a breaking Stripe.js change (lines 274–369, 627–653). |
| Clover | `2025-09-30.clover` lists flexible billing by default for new subscriptions as a breaking API change. In the same release, removal of `redirectToCheckout` and the change to synchronous `initCheckout` are breaking Stripe.js rows (lines 1048–1069). |
| Basil | `2025-03-31.basil` lists the move from Upcoming Invoice methods to Create Preview Invoice and removal of legacy usage-based billing as breaking API changes. That release lists adding Checkout Session custom UI mode as a non-breaking API change and adding `initCheckout` as a non-breaking Stripe.js change (lines 1452–1493). |
| Acacia | `2024-09-30.acacia` lists Meter Event v2 endpoints as a non-breaking Billing API addition and consent modeling when saving cards with Terminal as a breaking Terminal API change (lines 1762–1813). |

The `2026-09-30.endive` Trial Offer general-availability row gives a release classification. The November [[source-stripe-subscriptions-trial-offers#November 2026 trial-offer requirements|Trial Offers guide]] supplies the integration scope. It specifies `2026-09-30.endive` or later and flexible billing for subscription use, private preview for invited accounts using flexible-billing Stripe-hosted Checkout, and separate public preview for API-only subscription schedules with timestamp offers. Its schedule examples pin `2026-03-25.preview` (November Trials guide lines 25–43 and 241–279).

## Historical release references

The archive runs from the date-only releases in 2024 back to 2011. For example, `2022-11-15` lists the end of automatic refund expansion on Charges and removal of the PaymentIntent `charges` attribute as separate breaking rows (lines 1937–1944).

> [!warning] Archive link mismatches
> The captured `2019-08-14` capability-rename row points to a person account-opener file, and the next row about account openers points to a file about specifying capabilities. The `2019-05-16` bank-pull refunds row points to a capability-rename file (lines 2049–2064). Use the visible release and row text as the index evidence and independently verify a linked note before relying on its operational details.

### 2011 and 2012

See the raw archive from lines 2717–2807. The `2012-11-07` row renames the Charge field from `disputed` to `dispute`. The `2011-06-21` row records exceptions for unrecognized API parameters.

- [[raw/stripe-changelog-2011-06-21-2026-11-07]] — Historical 2011-06-21 release navigator and linked change notes.

- [[raw/stripe-changelog-2011-06-21-exceptions-unrecognized-api-parameters-2026-11-07]] — 2011-06-21 historical Stripe API change. Errors now produce exceptions for unrecognized API parameters.

- [[raw/stripe-changelog-2011-06-28-2026-11-07]] — Historical 2011-06-28 release navigator and linked change notes.

- [[raw/stripe-changelog-2011-06-28-plans-no-longer-identifier-field-2026-11-07]] — 2011-06-28 historical Stripe API change. Plans no longer include the identifier field.

- [[raw/stripe-changelog-2011-08-01-2026-11-07]] — Historical 2011-08-01 release navigator and linked change notes.

- [[raw/stripe-changelog-2011-08-01-lists-provide-total-count-data-field-2026-11-07]] — 2011-08-01 historical Stripe API change. Lists now provide a total count of items and a data field.

- [[raw/stripe-changelog-2011-09-15-2026-11-07]] — Historical 2011-09-15 release navigator and linked change notes.

- [[raw/stripe-changelog-2011-09-15-cards-validate-differently-creating-tokens-2026-11-07]] — 2011-09-15 historical Stripe API change. Cards validate differently when creating tokens.

- [[raw/stripe-changelog-2012-02-23-2026-11-07]] — Historical 2012-02-23 release navigator and linked change notes.

- [[raw/stripe-changelog-2012-02-23-fields-null-values-included-api-responses-2026-11-07]] — 2012-02-23 historical Stripe API change. Fields with null values are now included in API responses.

- [[raw/stripe-changelog-2012-03-25-2026-11-07]] — Historical 2012-03-25 release navigator and linked change notes.

- [[raw/stripe-changelog-2012-03-25-customers-no-longer-next-recurring-charge-field-2026-11-07]] — 2012-03-25 historical Stripe API change. Customers no longer include a next_recurring_charge field.

- [[source-stripe-api-invoices-create-preview]] — Separate current invoice preview workflow for upcoming invoice information.

- [[source-stripe-api-customers-object]] — Separate current Customer object and response fields.

- [[raw/stripe-changelog-2012-06-18-2026-11-07]] — Historical 2012-06-18 release navigator and linked change notes.

- [[raw/stripe-changelog-2012-06-18-tokens-no-longer-amount-currency-fields-2026-11-07]] — 2012-06-18 historical Stripe API change. Tokens no longer include the amount and currency properties.

- [[raw/stripe-changelog-2012-07-09-2026-11-07]] — Historical 2012-07-09 release navigator and linked change notes.

- [[raw/stripe-changelog-2012-07-09-customers-no-longer-uncaptured-field-2026-11-07]] — 2012-07-09 historical Stripe API change. Customers no longer include the uncaptured field.

- [[raw/stripe-changelog-2012-09-24-2026-11-07]] — Historical 2012-09-24 release navigator and linked change notes.

- [[raw/stripe-changelog-2012-09-24-discounts-no-longer-extraneous-id-field-2026-11-07]] — 2012-09-24 historical Stripe API change. Discounts no longer include an extraneous id field.

- [[raw/stripe-changelog-2012-10-26-2026-11-07]] — Historical 2012-10-26 release navigator and linked change notes.

- [[raw/stripe-changelog-2012-10-26-invoices-include-invoice-line-items-sublist-2026-11-07]] — 2012-10-26 historical Stripe API change. Invoices now include a sublist of invoice line items.

- [[raw/stripe-changelog-2012-11-07-2026-11-07]] — Historical 2012-11-07 release navigator and linked change notes.

- [[raw/stripe-changelog-2012-11-07-renames-disputed-field-charges-dispute-2026-11-07]] — 2012-11-07 historical Stripe API change. Renames the disputed field for Charges to dispute.

### 2013

See the raw archive from lines 2657–2715. The `2013-12-03` rows describe an expandable `account` on application fees and proportional application fee refunds.

- [[raw/stripe-changelog-2013-02-11-2026-11-07]] — Historical 2013-02-11 release navigator and linked change notes.

- [[raw/stripe-changelog-2013-02-11-failed-invoice-payments-return-http-error-2026-11-07]] — 2013-02-11 historical Stripe API change. Failed invoice payments now return an HTTP error.

- [[raw/stripe-changelog-2013-02-13-2026-11-07]] — Historical 2013-02-13 release navigator and linked change notes.

- [[raw/stripe-changelog-2013-02-13-disputes-tracked-stripe-fee-field-fee-total-2026-11-07]] — 2013-02-13 historical Stripe API change. Disputes on charges are now tracked through the stripe_fee field and included in the fee total.

- [[raw/stripe-changelog-2013-07-05-2026-11-07]] — Historical 2013-07-05 release navigator and linked change notes.

- [[raw/stripe-changelog-2013-07-05-customers-include-cards-sublist-default-card-field-2026-11-07]] — 2013-07-05 historical Stripe API change. Customers now include a cards sublist and default_card field.

- [[raw/stripe-changelog-2013-08-12-2026-11-07]] — Historical 2013-08-12 release navigator and linked change notes.

- [[raw/stripe-changelog-2013-08-12-allows-description-email-fields-null-2026-11-07]] — 2013-08-12 historical Stripe API change. Lets the description and email fields be null on several objects.

- [[raw/stripe-changelog-2013-08-13-2026-11-07]] — Historical 2013-08-13 release navigator and linked change notes.

- [[raw/stripe-changelog-2013-08-13-fee-details-moved-balance-transactions-2026-11-07]] — 2013-08-13 historical Stripe API change. Fee details have moved from charges to their corresponding balance transactions.

- [[raw/stripe-changelog-2013-08-13-fee-details-moved-balance-transactions-transfers-2026-11-07]] — 2013-08-13 historical Stripe API change. Fee details have moved from transfers to their corresponding balance transactions.

- [[raw/stripe-changelog-2013-10-29-2026-11-07]] — Historical 2013-10-29 release navigator and linked change notes.

- [[raw/stripe-changelog-2013-10-29-coupons-apply-invoice-total-balance-2026-11-07]] — 2013-10-29 historical Stripe API change. Coupons only apply to an invoice's total balance, no longer applying to zero-cost invoices.

- [[raw/stripe-changelog-2013-12-03-2026-11-07]] — Historical 2013-12-03 release navigator and linked change notes.

- [[raw/stripe-changelog-2013-12-03-application-fee-refunds-proportional-charged-amount-2026-11-07]] — 2013-12-03 historical Stripe API change. Application fee refunds are now proportional to the charged amount.

- [[raw/stripe-changelog-2013-12-03-application-fees-provide-expandable-account-field-2026-11-07]] — 2013-12-03 historical Stripe API change. Application fees now provide an expandable account field to obtain user details.

### 2014

See the raw archive from lines 2513–2655. Among the historical Connect rows, `2014-08-04` indexes balance-history retrieval in place of relying on Transfer fields (line 2590).

- [[raw/stripe-changelog-2014-01-31-2026-11-07]] — Historical 2014-01-31 release navigator and linked change notes.

- [[raw/stripe-changelog-2014-01-31-customers-support-multiple-subscriptions-2026-11-07]] — 2014-01-31 historical Stripe API change. Customers now support multiple subscriptions.

- [[raw/stripe-changelog-2014-01-31-trial-end-dates-canceled-subscriptions-2026-11-07]] — 2014-01-31 historical Stripe API change. Trial end dates are no longer computed for canceled subscriptions.

- [[raw/stripe-changelog-2014-03-13-2026-11-07]] — Historical 2014-03-13 release navigator and linked change notes.

- [[raw/stripe-changelog-2014-03-13-renames-statement-descriptor-field-transfers-2026-11-07]] — 2014-03-13 historical Stripe API change. Renames the statement descriptor field.

- [[raw/stripe-changelog-2014-03-28-2026-11-07]] — Historical 2014-03-28 release navigator and linked change notes.

- [[raw/stripe-changelog-2014-03-28-lists-no-longer-include-count-field-2026-11-07]] — 2014-03-28 historical Stripe API change. Lists no longer include the count field.

- [[raw/stripe-changelog-2014-05-19-2026-11-07]] — Historical 2014-05-19 release navigator and linked change notes.

- [[raw/stripe-changelog-2014-05-19-renames-account-field-transfers-bank-account-2026-11-07]] — 2014-05-19 historical Stripe API change. Replaces the account field on transfers.

- [[raw/stripe-changelog-2014-06-13-2026-11-07]] — Historical 2014-06-13 release navigator and linked change notes.

- [[raw/stripe-changelog-2014-06-13-renames-type-field-cards-brand-2026-11-07]] — 2014-06-13 historical Stripe API change. Renames the type field on cards to brand.

- [[raw/stripe-changelog-2014-06-17-2026-11-07]] — Historical 2014-06-17 release navigator and linked change notes.

- [[raw/stripe-changelog-2014-06-17-invoices-include-refunds-sublist-refunds-field-2026-11-07]] — 2014-06-17 historical Stripe API change. Charges now include a sublist of refunds through the refunds field.

- [[raw/stripe-changelog-2014-07-22-2026-11-07]] — Historical 2014-07-22 release navigator and linked change notes.

- [[raw/stripe-changelog-2014-07-22-invoice-line-items-include-subscription-plans-quantities-2026-11-07]] — 2014-07-22 historical Stripe API change. Invoice line items now include subscription plans and quantities.

- [[raw/stripe-changelog-2014-07-26-2026-11-07]] — Historical 2014-07-26 release navigator and linked change notes.

- [[raw/stripe-changelog-2014-07-26-application-fees-include-refunds-sublist-refunds-field-2026-11-07]] — 2014-07-26 historical Stripe API change. Application fees now include a sublist of refunds through the refunds field.

- [[raw/stripe-changelog-2014-08-04-2026-11-07]] — Historical 2014-08-04 release navigator and linked change notes.

- [[source-stripe-api-transfers#August 2014 transfer balance-history change]] — 2014-08-04 historical Stripe API change. You can now retrieve balance histories rather than relying on Transfer fields.

- [[raw/stripe-changelog-2014-08-20-2026-11-07]] — Historical 2014-08-20 release navigator and linked change notes.

- [[raw/stripe-changelog-2014-08-20-disputes-include-multiple-balance-transactions-2026-11-07]] — 2014-08-20 historical Stripe API change. Disputes now include multiple balance transactions.

- [[raw/stripe-changelog-2014-08-20-disputes-provide-several-new-statuses-2026-11-07]] — 2014-08-20 historical Stripe API change. Disputes now provide several new statuses.

- [[raw/stripe-changelog-2014-09-08-2026-11-07]] — Historical 2014-09-08 release navigator and linked change notes.

- [[raw/stripe-changelog-2014-09-08-bank-accounts-include-status-enum-2026-11-07]] — 2014-09-08 historical Stripe API change. Bank Accounts now include a status enum that replace multiple fields.

- [[raw/stripe-changelog-2014-10-07-2026-11-07]] — Historical 2014-10-07 release navigator and linked change notes.

- [[raw/stripe-changelog-2014-10-07-create-card-bank-account-omit-fingerprints-2026-11-07]] — 2014-10-07 historical Stripe API change. Creating a Card or Bank Account with a publishable key omits fingerprints in API responses.

- [[raw/stripe-changelog-2014-10-07-no-longer-retrieve-tokens-publishable-keys-2026-11-07]] — 2014-10-07 historical Stripe API change. You can no longer retrieve tokens with publishable keys.

- [[raw/stripe-changelog-2014-11-05-2026-11-07]] — Historical 2014-11-05 release navigator and linked change notes.

## Related Pages

- [[stripe|Stripe]]
- [[source-stripe-api-versions|How API versioning works]]
- [[source-stripe-api-versioning|November 2026 Stripe API Versioning by Client]]
- [[source-stripe-api-tour|Stripe API Tour for operation evidence]]
- [[source-stripe-payment-element|Stripe Payment Element for browser Stripe.js integration]]
- [[stripe-node-sdk|Stripe Node SDK package history]]
- [[stripe-subscriptions-trial-offers|Stripe Trial Offers]]

## Raw Sources

- [[raw/stripe-changelog-2026-11-07|Stripe API Changelog, captured November 7, 2026]]

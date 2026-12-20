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

- [[source-stripe-refunds#May 2019 internal refunds on failed bank-pull payments]] — Body-verified historical refund note behind the May 2019 capability-themed URL.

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

- [[raw/stripe-changelog-2014-11-05-renames-charge-account-enabled-fields-2026-11-07]] — 2014-11-05 historical Stripe API note. Account activation status terms updated for payments and transfers.

- [[raw/stripe-changelog-2014-11-20-2026-11-07]] — Historical 2014-11-20 release navigator.

- [[raw/stripe-changelog-2014-11-20-disputes-reported-won-refunded-charge-2026-11-07]] — November 2014 archived rule that a dispute already won retains `won` when the charge is refunded.

- [[raw/stripe-changelog-2014-11-20-invoice-items-reflect-subscription-metadata-2026-11-07]] — November 2014 archived Subscription metadata on an Invoice Item of `type=subscription`.

- [[raw/stripe-changelog-2014-12-08-2026-11-07]] — Historical 2014-12-08 release navigator.

- [[raw/stripe-changelog-2014-12-08-disputes-include-evidence-details-object-2026-11-07]] — 2014-12-08 historical Stripe API note. Disputes now include an evidence_details object for evidence documentation.

- [[raw/stripe-changelog-2014-12-17-2026-11-07]] — Historical 2014-12-17 release navigator.

- [[raw/stripe-changelog-2014-12-17-creating-accounts-requires-2014-12-17-version-2026-11-07]] — 2014-12-17 historical Stripe API note. Creating accounts using the API requires the 2014-12-17 version or newer.

- [[raw/stripe-changelog-2014-12-17-introduces-statement-description-field-logic-2026-11-07]] — December 2014 statement descriptor history. The capture’s heading and body describe the change differently. The body describes the move from `statement_description` to `statement_descriptor` and separate legacy behavior.

- [[raw/stripe-changelog-2014-12-22-2026-11-07]] — Historical 2014-12-22 release navigator.

- [[raw/stripe-changelog-2014-12-22-cards-use-unchecked-unavailable-address-cvc-checks-2026-11-07]] — 2014-12-22 historical Stripe API note. Cards now use both the unchecked and unavailable values to describe address and CVC checks by issuing banks.

- [[raw/stripe-changelog-2014-12-22-tokens-cards-no-longer-include-customer-field-2026-11-07]] — December 2014 archived removal of the `customer` property from the Card nested in a Token response.

### 2015

- [[raw/stripe-changelog-2015-01-11-2026-11-07]] — Historical 2015-01-11 release navigator.

- [[raw/stripe-changelog-2015-01-11-file-uploads-describe-type-format-2026-11-07]] — 2015-01-11 historical Stripe API note. File uploads describe their file type with the simpler type field and format.

- [[raw/stripe-changelog-2015-01-26-2026-11-07]] — Historical 2015-01-26 release navigator.

- [[raw/stripe-changelog-2015-01-26-events-previous-attributes-render-differences-2026-11-07]] — 2015-01-26 historical Stripe API note. Events with the previous_attributes field now only render the differences to objects across updates.

- [[raw/stripe-changelog-2015-01-26-subscriptions-report-api-invoice-failures-2026-11-07]] — January 2015 archived Subscription change to `canceled_at` for the API call or invoice-payment failure that canceled it. The `ended_at` field still recorded the actual stop.

- [[raw/stripe-changelog-2015-02-10-2026-11-07]] — Historical 2015-02-10 release navigator.

- [[raw/stripe-changelog-2015-02-10-dispute-statuses-include-warning-closed-2026-11-07]] — 2015-02-10 historical Stripe API note. Dispute statuses now include the warning_closed value.

- [[raw/stripe-changelog-2015-02-10-transfers-require-sufficient-balance-test-mode-2026-11-07]] — 2015-02-10 historical Stripe API note. Transfers now require a sufficient account balance in test mode to better simulate live mode.

- [[raw/stripe-changelog-2015-02-16-2026-11-07]] — Historical 2015-02-16 release navigator.

- [[raw/stripe-changelog-2015-02-16-renames-transfer-canceled-event-transfer-reversed-2026-11-07]] — 2015-02-16 historical Stripe API note. Renames the transfer.canceled event type to transfer.reversed.

- [[raw/stripe-changelog-2015-02-18-2026-11-07]] — Historical 2015-02-18 release navigator.

- [[raw/stripe-changelog-2015-02-18-charges-have-source-field-accepts-source-card-2026-11-07]] — 2015-02-18 historical Stripe API note. Charges now have a source field that accepts a source or card.

- [[raw/stripe-changelog-2015-02-18-charges-succeed-have-succeeded-status-2026-11-07]] — 2015-02-18 historical Stripe API note. Charges that succeed now have a succeeded status.

- [[raw/stripe-changelog-2015-02-18-customers-have-source-field-accepts-source-card-2026-11-07]] — February 2015 archived Customer `sources` and `default_source` fields and the `customer.source.*` event renames.

- [[raw/stripe-changelog-2015-03-24-2026-11-07]] — Historical 2015-03-24 release navigator.

- [[raw/stripe-changelog-2015-03-24-coupons-no-longer-apply-negative-invoice-items-2026-11-07]] — 2015-03-24 historical Stripe API note. By default, coupons no longer apply to invoice items with negative amounts.

- [[raw/stripe-changelog-2015-04-07-2026-11-07]] — Historical 2015-04-07 release navigator.

- [[raw/stripe-changelog-2015-04-07-changes-sorting-order-lines-invoices-2026-11-07]] — 2015-04-07 historical Stripe API note. Changes the sorting order of lines for invoices.

- [[raw/stripe-changelog-2015-04-07-updates-ending-periods-prorated-invoice-line-items-2026-11-07]] — 2015-04-07 historical Stripe API note. Updates how ending periods are calculated on prorated invoice line items.

- [[raw/stripe-changelog-2015-06-15-2026-11-07]] — Historical 2015-06-15 release navigator.

- [[raw/stripe-changelog-2015-06-15-accounts-manual-payout-schedules-throw-error-2026-11-07]] — 2015-06-15 historical Stripe API note. Accounts on manual payout schedules now throw a new error.

- [[raw/stripe-changelog-2015-07-07-2026-11-07]] — Historical 2015-07-07 release navigator.

- [[raw/stripe-changelog-2015-07-07-transfers-in-transit-provide-status-2026-11-07]] — 2015-07-07 historical Stripe API note. Transfers submitted to the bank that haven't arrived now provide an in_transit status.

- [[raw/stripe-changelog-2015-07-13-2026-11-07]] — Historical 2015-07-13 release navigator.

- [[raw/stripe-changelog-2015-07-13-accounts-include-verification-disabled-reason-field-2026-11-07]] — 2015-07-13 historical Stripe API note. Accounts now include the verification[disabled_reason] field to describe why they can't make transfers or charges.

- [[raw/stripe-changelog-2015-07-28-2026-11-07]] — Historical 2015-07-28 release navigator.

- [[raw/stripe-changelog-2015-07-28-transfers-immediately-processed-trigger-balance-available-2026-11-07]] — 2015-07-28 historical Stripe API note. Transfers that are immediately processed now trigger the balance.available event.

- [[raw/stripe-changelog-2015-08-07-2026-11-07]] — Historical 2015-08-07 release navigator.

- [[raw/stripe-changelog-2015-08-07-stripe-ensures-tos-acceptance-date-valid-timestamp-2026-11-07]] — 2015-08-07 historical Stripe API note. Stripe now ensures the tos_acceptance[date] field on accounts is a valid timestamp.

- [[raw/stripe-changelog-2015-08-19-2026-11-07]] — Historical 2015-08-19 release navigator.

- [[raw/stripe-changelog-2015-08-19-balance-transactions-refunds-disputes-specify-source-2026-11-07]] — 2015-08-19 historical Stripe API note. Balance transactions with refunds or disputes now specify the corresponding ID in the source field.

- [[raw/stripe-changelog-2015-09-03-2026-11-07]] — Historical 2015-09-03 release navigator.

- [[raw/stripe-changelog-2015-09-03-reuse-idempotency-tokens-alter-error-2026-11-07]] — 2015-09-03 historical Stripe API note. Requests that reuse idempotency tokens but alter request parameters now throw an error.

- [[raw/stripe-changelog-2015-09-08-2026-11-07]] — Historical 2015-09-08 release navigator.

- [[raw/stripe-changelog-2015-09-08-rate-limited-requests-return-429-no-rate-limit-2026-11-07]] — September 2015 archived change to HTTP 429 for rate-limited requests and removal of the historical `rate_limit` error code.

- [[raw/stripe-changelog-2015-09-23-2026-11-07]] — Historical 2015-09-23 release navigator.

- [[raw/stripe-changelog-2015-09-23-charges-support-offset-list-pagination-source-2026-11-07]] — September 2015 archived List Charges rule requiring a source-type filter when using the deprecated `offset` parameter.

- [[raw/stripe-changelog-2015-09-23-invoice-charge-field-reflect-latest-charge-2026-11-07]] — 2015-09-23 historical Stripe API note. The charge field now always reflects the latest charge on invoices.

- [[raw/stripe-changelog-2015-09-23-invoices-no-longer-include-payment-field-2026-11-07]] — 2015-09-23 historical Stripe API note. Invoices no longer include the payment property.

- [[raw/stripe-changelog-2015-09-23-listing-charges-includes-payments-funding-sources-2026-11-07]] — 2015-09-23 historical Stripe API note. Listing all charges now includes payments from all funding sources.

- [[raw/stripe-changelog-2015-10-01-2026-11-07]] — Historical 2015-10-01 release navigator.

- [[raw/stripe-changelog-2015-10-01-accounts-include-external-accounts-field-2026-11-07]] — October 2015 archived replacement of the Account object’s `bank_accounts` property with `external_accounts`.

- [[raw/stripe-changelog-2015-10-01-accounts-specify-additional-fields-bank-accounts-2026-11-07]] — October 2015 archived replacement of the `fields_needed` value `bank_account` with `external_account`.

- [[raw/stripe-changelog-2015-10-12-2026-11-07]] — Historical 2015-10-12 release navigator.

- [[raw/stripe-changelog-2015-10-12-invalid-parameters-throw-400-error-2026-11-07]] — October 2015 archived change from HTTP 402 to 400 for missing required card or bank-account parameters in the documented creation flows.

- [[raw/stripe-changelog-2015-10-16-2026-11-07]] — Historical 2015-10-16 release navigator.

- [[raw/stripe-changelog-2015-10-16-customers-must-include-plan-tax-percentage-2026-11-07]] — 2015-10-16 historical Stripe API note. Creating or updating customers must now include a plan if a tax percentage is specified.

### 2016

- [[raw/stripe-changelog-2016-02-03-2026-11-07]] — Historical 2016-02-03 release navigator.

- [[raw/stripe-changelog-2016-02-03-accounts-only-show-country-fields-legal-entity-2026-11-07]] — February 2016 archived `legal_entity` response visibility for country-applicable or previously supplied fields.

- [[raw/stripe-changelog-2016-02-19-2026-11-07]] — Historical 2016-02-19 release navigator.

- [[raw/stripe-changelog-2016-02-19-renames-name-field-bank-accounts-account-holder-name-2026-11-07]] — 2016-02-19 historical Stripe API note. Renames the name field on Bank Accounts to account_holder_name.

- [[raw/stripe-changelog-2016-02-22-2026-11-07]] — Historical 2016-02-22 release navigator.

- [[raw/stripe-changelog-2016-02-22-no-more-than-250-invoice-items-2026-11-07]] — 2016-02-22 historical Stripe API note. You can no longer add more than 250 invoice items to an invoice.

- [[raw/stripe-changelog-2016-02-23-2026-11-07]] — Historical 2016-02-23 release navigator.

- [[raw/stripe-changelog-2016-02-23-orders-paid-fulfilled-refund-associated-charges-2026-11-07]] — 2016-02-23 historical Stripe API note. Orders that are paid or fulfilled, and then become canceled or returned, now automatically refund associated charges.

- [[raw/stripe-changelog-2016-02-29-2026-11-07]] — Historical 2016-02-29 release navigator.

- [[raw/stripe-changelog-2016-02-29-creating-updating-account-validates-postal-code-2026-11-07]] — 2016-02-29 historical Stripe API note. Creating or updating an account now validates the postal code for its legal entity.

- [[raw/stripe-changelog-2016-03-07-2026-11-07]] — Historical 2016-03-07 release navigator.

- [[raw/stripe-changelog-2016-03-07-supported-currencies-defined-country-spec-2026-11-07]] — 2016-03-07 historical Stripe API note. Supported currencies are defined on the country spec for an account's country.

- [[raw/stripe-changelog-2016-06-15-2026-11-07]] — Historical 2016-06-15 release navigator.

- [[raw/stripe-changelog-2016-06-15-deactivating-product-deactivates-skus-2026-11-07]] — 2016-06-15 historical Stripe API note. Deactivating a product no longer automatically deactivates its SKUs.

- [[raw/stripe-changelog-2016-07-06-2026-11-07]] — Historical 2016-07-06 release navigator.

- [[raw/stripe-changelog-2016-07-06-filter-canceled-subscriptions-retrieve-individually-2026-11-07]] — 2016-07-06 historical Stripe API note. Filter lists of subscriptions for canceled subscriptions.

- [[raw/stripe-changelog-2016-10-19-2026-11-07]] — Historical 2016-10-19 release navigator.

- [[raw/stripe-changelog-2016-10-19-insufficient-permissions-throw-403-error-2026-11-07]] — 2016-10-19 historical Stripe API note. Using insufficient permissions to make API requests now throws an HTTP 403 error.

### 2017

- [[raw/stripe-changelog-2017-01-27-2026-11-07]] — Historical 2017-01-27 release navigator.

- [[raw/stripe-changelog-2017-01-27-balance-transactions-no-longer-include-sourced-transfers-2026-11-07]] — 2017-01-27 historical Stripe API note. Balance transactions no longer include the sourced_transfers field.

- [[raw/stripe-changelog-2017-02-14-2026-11-07]] — Historical 2017-02-14 release navigator.

- [[raw/stripe-changelog-2017-02-14-charges-specify-dispute-associated-transaction-2026-11-07]] — 2017-02-14 historical Stripe API note. Charges now specify the ID for the dispute associated with a transaction, which can be expanded.

- [[raw/stripe-changelog-2017-02-14-charges-specify-rule-blocking-transaction-2026-11-07]] — 2017-02-14 historical Stripe API note. Charges now specify the ID for the rule blocking a transaction, which can be expanded.

- [[raw/stripe-changelog-2017-04-06-2026-11-07]] — Historical 2017-04-06 release navigator.

- [[raw/stripe-changelog-2017-04-06-transfers-split-payouts-transfers-2026-11-07]] — 2017-04-06 historical Stripe API note. Transfers are now split into payouts and transfers.

- [[raw/stripe-changelog-2017-05-25-2026-11-07]] — Historical 2017-05-25 release navigator.

- [[raw/stripe-changelog-2017-05-25-accounts-specify-type-standard-express-custom-2026-11-07]] — May 2017 archived Account create requirement for `standard`, `express` or `custom`.

- [[raw/stripe-changelog-2017-05-25-events-connect-specify-originating-account-2026-11-07]] — 2017-05-25 historical Stripe API note. Events for Connect now specify the originating connected account using the account field.

- [[raw/stripe-changelog-2017-05-25-events-previous-attributes-render-complete-sub-array-2026-11-07]] — 2017-05-25 historical Stripe API note. Events with the previous_attributes field now render the complete affected sub-array.

- [[raw/stripe-changelog-2017-05-25-events-specify-request-id-idempotency-key-2026-11-07]] — 2017-05-25 historical Stripe API note. The request field of the Events object now specifies both the request ID and idempotency key.

- [[raw/stripe-changelog-2017-06-05-2026-11-07]] — Historical 2017-06-05 release navigator.

- [[raw/stripe-changelog-2017-06-05-accounts-specify-under-review-reason-2026-11-07]] — 2017-06-05 historical Stripe API note. Accounts can now specify why an account isn't enabled with the new reason under_review.

- [[raw/stripe-changelog-2017-08-15-2026-11-07]] — Historical 2017-08-15 release navigator.

- [[raw/stripe-changelog-2017-08-15-sources-specify-no-authentication-redirect-required-2026-11-07]] — 2017-08-15 historical Stripe API note. Sources can now specify that an authentication redirect isn't required.

- [[raw/stripe-changelog-2017-12-14-2026-11-07]] — Historical 2017-12-14 release navigator.

- [[raw/stripe-changelog-2017-12-14-invoice-line-items-must-set-description-2026-11-07]] — December 2017 archived populated Invoice Line Item `description`, including subscription-generated lines.

- [[source-stripe-api-invoices-pay#December 2017 declined Invoice payment behavior]] — December 2017 Invoice Pay card error on a declined charge.

### 2018

- [[raw/stripe-changelog-2018-01-23-2026-11-07]] — Historical 2018-01-23 release navigator.

- [[source-stripe-api-cards-object#January 2018 Connect fingerprint scope]] — January 2018 Connect fingerprint scope across connected accounts.

- [[raw/stripe-changelog-2018-02-05-2026-11-07]] — Historical 2018-02-05 release navigator.

- [[raw/stripe-changelog-2018-02-05-free-plans-with-prorations-produce-zero-dollar-invoices-2026-11-07]] — 2018-02-05 historical Stripe API note. Free plans with prorations now produce zero-dollar invoices.

- [[raw/stripe-changelog-2018-02-05-plans-link-individual-products-several-fields-moved-2026-11-07]] — 2018-02-05 archived Stripe API reference. Plan-to-Product relationship and field migration.

- [[raw/stripe-changelog-2018-02-05-products-require-type-field-differentiating-use-2026-11-07]] — 2018-02-05 archived Stripe API reference. Historical Product type distinction.

- [[raw/stripe-changelog-2018-02-05-subscriptions-delay-first-full-invoice-future-date-2026-11-07]] — 2018-02-05 archived Stripe API reference. First full subscription invoice and future billing anchor.

- [[raw/stripe-changelog-2018-02-06-2026-11-07]] — 2018-02-06 archived Stripe API reference. release navigator.

- [[raw/stripe-changelog-2018-02-06-sources-provide-recommended-use-3d-secure-2026-11-07]] — 2018-02-06 archived Stripe API reference. Legacy Source card 3DS advisory enum, including issuer recommendation.

- [[raw/stripe-changelog-2018-02-28-2026-11-07]] — 2018-02-28 archived Stripe API reference. release navigator.

- [[raw/stripe-changelog-2018-02-28-updating-canceled-subscription-no-longer-resets-status-2026-11-07]] — February 2018 archived update of a Subscription scheduled to cancel. The legacy clear action is `cancel_at_period_end=false`.

- [[raw/stripe-changelog-2018-05-21-2026-11-07]] — 2018-05-21 archived Stripe API reference. release navigator.

- [[raw/stripe-changelog-2018-05-21-changing-subscription-new-plan-extends-trial-2026-11-07]] — May 2018 archived plan switch with explicit `trial_from_plan=true` grants the new Plan’s full trial period without subtracting time already served.

- [[raw/stripe-changelog-2018-05-21-invoice-line-items-have-unique-ids-cannot-use-subscription-2026-11-07]] — 2018-05-21 archived Stripe API reference. Invoice Line Item identity and historical Subscription ID change.

- [[raw/stripe-changelog-2018-05-21-products-no-longer-embed-sku-lists-2026-11-07]] — 2018-05-21 archived Stripe API reference. Product SKU-list response change.

- [[source-stripe-subscriptions-free-trials#May 2018 trial_from_plan default and exception]] — 2018-05-21 archived Stripe API reference. Legacy plan-supplied trial default and the already-trialing plan-change exception.

- [[raw/stripe-changelog-2018-05-21-valid-characters-ids-coupons-skus-customers-products-plans-2026-11-07]] — 2018-05-21 archived Stripe API reference. Custom IDs and historical character restrictions.

- [[raw/stripe-changelog-2018-07-27-2026-11-07]] — 2018-07-27 archived Stripe API reference. release navigator.

- [[raw/stripe-changelog-2018-07-27-coupons-use-floats-specify-percent-off-2026-11-07]] — 2018-07-27 archived Stripe API reference. Coupon percent_off representation.

- [[raw/stripe-changelog-2018-07-27-ending-subscription-trial-uses-request-timestamp-2026-11-07]] — 2018-07-27 archived Stripe API reference. Immediate trial termination timestamp.

- [[raw/stripe-changelog-2018-07-27-stripe-validates-email-addresses-customers-2026-11-07]] — 2018-07-27 archived Stripe API reference. Customer email validation.

- [[raw/stripe-changelog-2018-07-27-subscriptions-no-longer-support-modifying-source-2026-11-07]] — 2018-07-27 archived Stripe API reference. Subscription payment source update restrictions.

- [[raw/stripe-changelog-2018-08-23-2026-11-07]] — 2018-08-23 archived Stripe API reference. release navigator.

- [[raw/stripe-changelog-2018-08-23-customers-provide-tax-info-object-2026-11-07]] — 2018-08-23 archived Stripe API reference. Historical Customer tax information.

- [[raw/stripe-changelog-2018-08-23-renames-amount-field-plan-tiers-unit-amount-2026-11-07]] — 2018-08-23 archived Stripe API reference. Legacy Plan tier unit amount name.

- [[raw/stripe-changelog-2018-08-23-subscription-ending-period-cannot-configured-canceling-2026-11-07]] — 2018-08-23 archived Stripe API reference. Subscription cancel operation and period-end controls.

- [[raw/stripe-changelog-2018-09-06-2026-11-07]] — 2018-09-06 archived Stripe API reference. release navigator.

- [[raw/stripe-changelog-2018-09-06-sku-values-no-longer-need-unique-2026-11-07]] — 2018-09-06 archived Stripe API reference. Historical SKU value uniqueness.

- [[raw/stripe-changelog-2018-09-24-2026-11-07]] — 2018-09-24 archived Stripe API reference. release navigator.

- [[raw/stripe-changelog-2018-09-24-file-uploads-renamed-files-require-secret-keys-2026-11-07]] — 2018-09-24 archived Stripe API reference. FileUpload-to-File rename. The title and Impact say File.url needs a secret key, while the change text says the authenticated URL eliminates that need. The separate File Link supplies a public URL.

- [[raw/stripe-changelog-2018-10-31-2026-11-07]] — 2018-10-31 archived Stripe API reference. release navigator.

- [[raw/stripe-changelog-2018-10-31-descriptions-customers-character-limit-2026-11-07]] — October 2018 archived 350-character limit for Customer `description`.

- [[raw/stripe-changelog-2018-10-31-descriptions-invoice-line-items-character-limit-2026-11-07]] — 2018-10-31 archived Stripe API reference. Invoice Line Item description length.

- [[raw/stripe-changelog-2018-10-31-first-invoice-subscription-billing-reason-subscription-create-2026-11-07]] — 2018-10-31 archived Stripe API reference. First subscription invoice billing_reason.

- [[raw/stripe-changelog-2018-10-31-names-products-character-limit-2026-11-07]] — 2018-10-31 archived Stripe API reference. Product name length.

- [[raw/stripe-changelog-2018-11-08-2026-11-07]] — 2018-11-08 archived Stripe API reference. release navigator.

- [[source-stripe-api-invoices-object#November 2018 invoice automatic collection change]] — 2018-11-08 archived Stripe API reference. Invoice closed and auto_advance field migration.

- [[raw/stripe-changelog-2018-11-08-mark-invoice-uncollectible-instead-forgiven-2026-11-07]] — 2018-11-08 archived Stripe API reference. Invoice uncollectible operation and legacy forgiveness.

- [[raw/stripe-changelog-2018-11-08-one-off-invoices-no-longer-auto-collect-payment-2026-11-07]] — November 2018 archived `auto_advance=false` default for one-off invoices.

- [[raw/stripe-changelog-2018-11-08-renames-invoice-error-code-invoice-already-finalized-2026-11-07]] — 2018-11-08 archived Stripe API reference. Invoice finalization error code.

- [[raw/stripe-changelog-2018-11-08-several-changes-payment-intents-private-beta-2026-11-07]] — 2018-11-08 archived Stripe API reference. PaymentIntent private beta migration restrictions.

### 2019

- [[raw/stripe-changelog-2019-02-11-2026-11-07]] — 2019-02-11 archived Stripe API reference. release navigator.

- [[raw/stripe-changelog-2019-02-11-renames-allowed-source-types-payment-method-types-2026-11-07]] — 2019-02-11 archived Stripe API reference. Historical PaymentIntent name change beside the independently scoped Checkout payment methods.

- [[raw/stripe-changelog-2019-02-11-renames-authorize-with-url-redirect-to-url-2026-11-07]] — 2019-02-11 archived Stripe API reference. PaymentIntent redirect action naming.

- [[raw/stripe-changelog-2019-02-11-renames-next-source-action-next-action-2026-11-07]] — 2019-02-11 archived Stripe API reference. PaymentIntent next action naming.

- [[raw/stripe-changelog-2019-02-11-renames-save-source-to-customer-save-payment-method-2026-11-07]] — 2019-02-11 archived Stripe API reference. PaymentIntent payment-method saving fields.

- [[raw/stripe-changelog-2019-02-11-renames-several-statuses-payment-intents-2026-11-07]] — 2019-02-11 archived Stripe API reference. PaymentIntent state names.

- [[raw/stripe-changelog-2019-02-19-2026-11-07]] — 2019-02-19 archived Stripe API reference. release navigator.

- [[raw/stripe-changelog-2019-02-19-accounts-no-longer-provide-keys-field-2026-11-07]] — February 2019 Account creation note. The heading and Impact describe removal of `keys`, while What’s new uses rename wording. The note directs platforms to use their own key with `Stripe-Account`.

- [[raw/stripe-changelog-2019-02-19-accounts-us-require-specifying-capabilities-creation-2026-11-07]] — 2019-02-19 archived Stripe API reference. Creation-time capabilities for US Accounts.

- [[raw/stripe-changelog-2019-02-19-business-details-moved-business-profile-object-2026-11-07]] — 2019-02-19 archived Stripe API reference. Account business_profile migration.

- [[raw/stripe-changelog-2019-02-19-changes-statement-descriptor-behaviors-charges-2026-11-07]] — 2019-02-19 archived Stripe API reference. Charge statement descriptor composition.

- [[raw/stripe-changelog-2019-02-19-renames-business-id-number-business-registration-number-2026-11-07]] — February 2019 archived Account `legal_entity[business_id_number]` rename to `legal_entity[business_registration_number]`.

- [[source-stripe-api-accounts-object#February 2019 Account field refactor]] — 2019-02-19 archived Stripe API reference. Account legal entity, requirements and settings migration.

- [[raw/stripe-changelog-2019-02-19-verification-accounts-persons-supports-front-back-2026-11-07]] — 2019-02-19 archived Stripe API reference. Historical verification document hash, front/back slots and error codes.

- [[raw/stripe-changelog-2019-03-14-2026-11-07]] — 2019-03-14 archived Stripe API reference. release navigator.

- [[raw/stripe-changelog-2019-03-14-invoices-provide-timestamps-state-transitions-2026-11-07]] — 2019-03-14 archived Stripe API reference. Invoice status-transition timestamps.

- [[raw/stripe-changelog-2019-03-14-invoices-specify-finalized-alongside-status-transitions-2026-11-07]] — March 2019 archived move of Invoice root `finalized_at` into `status_transitions.finalized_at`.

- [[raw/stripe-changelog-2019-03-14-renames-application-fee-invoices-application-fee-amount-2026-11-07]] — 2019-03-14 archived Stripe API reference. Invoice application-fee amount field.

- [[raw/stripe-changelog-2019-03-14-renames-date-field-invoices-created-2026-11-07]] — 2019-03-14 archived Stripe API reference. Invoice date versus creation timestamp.

- [[raw/stripe-changelog-2019-03-14-subscriptions-successfully-created-first-payment-fails-2026-11-07]] — 2019-03-14 archived Stripe API reference. Subscription creation on initial payment failure.

- [[raw/stripe-changelog-2019-05-16-2026-11-07]] — May 2019 release navigator. The bank-pull refund row links to a capability-themed URL whose body describes refunds.

- [[source-stripe-refunds#May 2019 internal refunds on failed bank-pull payments]] — 2019-05-16 archived Stripe API reference. Bank-pull refund visibility under a mismatched capability URL.

- [[raw/stripe-changelog-2019-08-14-2026-11-07]] — August 2019 release navigator. The captured capability and Person rows have mismatched titles and destinations.

- [[raw/stripe-changelog-2019-08-14-accounts-many-countries-require-specifying-capabilities-2026-11-07]] — 2019-08-14 archived Stripe API reference. Person account-opener and executive flags. The captured body concerns Person despite a capability-themed URL.

- [[raw/stripe-changelog-2019-08-14-configuring-person-account-opener-no-longer-sets-executive-2026-11-07]] — August 2019 capability note behind a Person-themed URL. The heading names `card_payments` as the `platform_payments` replacement. The body names `transfers` and says `card_payments` no longer implies it.

- [[raw/stripe-changelog-2019-09-09-2026-11-07]] — 2019-09-09 archived Stripe API reference. release navigator.

- [[raw/stripe-changelog-2019-09-09-2019-09-09-1-2026-11-07]] — 2019-09-09 archived Stripe API reference. September 2019 captured Accounts region rule.

- [[raw/stripe-changelog-2019-09-09-adds-detail-code-person-document-verification-2026-11-07]] — 2019-09-09 archived Stripe API reference. Historical Person document detail code.

- [[raw/stripe-changelog-2019-10-08-2026-11-07]] — 2019-10-08 archived Stripe API reference. release navigator.

- [[raw/stripe-changelog-2019-10-08-renames-person-object-relationship-attribute-2026-11-07]] — 2019-10-08 archived Stripe API reference. Person relationship field rename.

- [[raw/stripe-changelog-2019-10-17-2026-11-07]] — 2019-10-17 archived Stripe API reference. release navigator.

- [[raw/stripe-changelog-2019-10-17-invoice-due-date-null-2026-11-07]] — October 2019 archived null Invoice due date with `billing=charge_automatically`.

- [[raw/stripe-changelog-2019-10-17-renames-account-balance-customer-object-2026-11-07]] — 2019-10-17 archived Stripe API reference. Customer balance field rename.

- [[raw/stripe-changelog-2019-10-17-renames-billing-attribute-2026-11-07]] — 2019-10-17 archived Stripe API reference. Subscription collection-method field history.

- [[raw/stripe-changelog-2019-10-17-replaces-subscription-start-field-2026-11-07]] — October 2019 archived `start_date` for the original Subscription start, beside the old `start` for the current Plan configuration.

- [[source-stripe-subscriptions-schedules#October 2019 Subscription Schedule renewal behavior]] — 2019-10-17 archived Stripe API reference. Subscription Schedule end behavior and renewal transitions.

- [[raw/stripe-changelog-2019-11-05-2026-11-07]] — 2019-11-05 archived Stripe API reference. release navigator.

- [[raw/stripe-changelog-2019-11-05-adds-requested-capabilities-requirement-custom-account-2026-11-07]] — 2019-11-05 archived Stripe API reference. Requested capabilities for Custom Account creation.

- [[raw/stripe-changelog-2019-11-05-nests-subscription-schedule-settings-2026-11-07]] — 2019-11-05 archived Stripe API reference. Subscription Schedule settings nesting.

- [[raw/stripe-changelog-2019-12-03-2026-11-07]] — 2019-12-03 archived Stripe API reference. release navigator.

- [[source-stripe-subscriptions-invoices#December 2019 applied customer balance on invoice void]] — December 2019 archived restoration of previously applied customer balance, including the documented debit and credit cases.

- [[raw/stripe-changelog-2019-12-03-post-payment-credit-note-requirement-2026-11-07]] — 2019-12-03 archived Stripe API reference. Historical post-payment Credit Note allocation rules.

- [[raw/stripe-changelog-2019-12-03-removes-deprecated-tax-information-fields-2026-11-07]] — 2019-12-03 archived Stripe API reference. Historical removal of Customer tax information fields.

- [[raw/stripe-changelog-2019-12-03-standardizes-invoice-line-item-ids-2026-11-07]] — 2019-12-03 archived Stripe API reference. Invoice Line Item ID formatting and response scope.

### 2020

- [[raw/stripe-changelog-2020-03-02-2026-11-07]] — 2020-03-02 archived Stripe API reference. release navigator.

- [[raw/stripe-changelog-2020-03-02-sequentially-number-invoices-2026-11-07]] — March 2020 archived optional account-level invoice numbering instead of per-customer numbering. Drafts receive their number at finalization.

- [[raw/stripe-changelog-2020-08-27-2026-11-07]] — 2020-08-27 archived Stripe API reference. release navigator.

- [[raw/stripe-changelog-2020-08-27-adds-error-codes-accounts-persons-capabilities-2026-11-07]] — 2020-08-27 archived Stripe API reference. Requirements errors on accounts, persons and capabilities.

- [[raw/stripe-changelog-2020-08-27-deprecates-auto-expansion-customer-sources-2026-11-07]] — 2020-08-27 archived Stripe API reference. Explicit expansion of Customer sources.

- [[raw/stripe-changelog-2020-08-27-deprecates-auto-expansion-customer-subscriptions-2026-11-07]] — 2020-08-27 archived Stripe API reference. Explicit expansion of Customer subscriptions.

- [[raw/stripe-changelog-2020-08-27-deprecates-auto-expansion-plan-tiers-2026-11-07]] — 2020-08-27 archived Stripe API reference. Historical Plan tiers expansion.

- [[raw/stripe-changelog-2020-08-27-deprecates-auto-expansion-tax-id-customer-2026-11-07]] — 2020-08-27 archived Stripe API reference. Explicit expansion of Customer tax IDs.

- [[raw/stripe-changelog-2020-08-27-deprecates-prorate-parameters-subscriptions-2026-11-07]] — 2020-08-27 archived Stripe API reference. Subscription and schedule proration-parameter migration.

- [[raw/stripe-changelog-2020-08-27-formats-requirements-key-persons-accounts-2026-11-07]] — 2020-08-27 archived Stripe API reference. Account requirement keys for Person fields.

- [[raw/stripe-changelog-2020-08-27-removes-display-items-checkout-session-2026-11-07]] — 2020-08-27 archived Stripe API reference. Checkout Session display_items migration.

- [[raw/stripe-changelog-2020-08-27-removes-tax-percent-attribute-2026-11-07]] — 2020-08-27 archived Stripe API reference. Historic tax_percent attribute removal.

- [[raw/stripe-changelog-2020-08-27-renames-automatically-updated-event-type-2026-11-07]] — 2020-08-27 archived Stripe API reference. Historical PaymentMethod event type rename.

- [[raw/stripe-changelog-2020-08-27-renames-phases-attributes-subscription-schedules-2026-11-07]] — 2020-08-27 archived Stripe API reference. Subscription Schedule phase attribute renames.

- [[raw/stripe-changelog-2020-08-27-updates-3d-scure-charge-object-2026-11-07]] — 2020-08-27 archived Stripe API reference. Historical removal of old Charge and SetupAttempt 3D Secure fields.

### 2022

- [[raw/stripe-changelog-2022-08-01-2026-11-07]] — 2022-08-01 archived Stripe API reference. release navigator.

- [[raw/stripe-changelog-2022-08-01-adds-3d-secure-exemption-charges-2026-11-07]] — 2022-08-01 archived Stripe API reference. Charge 3D Secure exemption evidence.

- [[raw/stripe-changelog-2022-08-01-adds-design-rejected-value-cards-2026-11-07]] — 2022-08-01 archived Stripe API reference. Historical Card design-rejected enum.

- [[raw/stripe-changelog-2022-08-01-default-customer-creation-checkout-session-2026-11-07]] — August 2022 archived payment-mode Checkout Session Create default change from `always` to `if_required`.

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

---
title: "Stripe API Changelog"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/changelog"
raw_files:
  - "stripe-changelog-dahlia-2026-08-26-disable-payout-methods-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-08-26-updates-v2-payout-method-and-vault-bank-account-resources-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-adds-network-fee-details-to-estimated-fees-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-opens-adjusted-flow-type-enum-and-changes-date-filtering-syntax-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-pre-ga-upgrades-v2-poms-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-06-24-received-debits-failure-reason-enum-capability-inactive-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-06-24-under-review-status-events-for-outbound-payments-and-transfers-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-07-29-change-us-bank-account-to-optional-on-received-debit-bank-transfer-to-enable-additional-bank-transfer-types-2026-11-07.md"
  - "stripe-changelog-clover-2026-02-25-payout-method-bank-account-identification-2026-11-07.md"
  - "stripe-changelog-clover-2026-02-25-transaction-flow-nullable-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-03-25-adds-description-and-counterparty-to-transactions-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-03-25-elements-update-returns-promise-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-03-25-multicurrency-v2-payout-methods-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-03-25-payout-method-restricted-property-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-04-22-adds-workflows-api-with-programmatic-invocation-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-04-22-transaction-categories-flow-specific-reversal-types-2026-11-07.md"
  - "stripe-changelog-clover-2025-10-29-crypto-wallet-errors-2026-11-07.md"
  - "stripe-changelog-clover-2025-10-29-list-bank-accounts-2026-11-07.md"
  - "stripe-changelog-clover-2025-10-29-microdeposits-us-bank-accounts-2026-11-07.md"
  - "stripe-changelog-clover-2025-12-15-cross-border-payouts-new-countries-2026-11-07.md"
  - "stripe-changelog-clover-2025-12-15-generic-error-types-payout-methods-2026-11-07.md"
  - "stripe-changelog-clover-2026-01-28-alternative-reference-field-2026-11-07.md"
  - "stripe-changelog-clover-2026-01-28-card-payout-methods-fingerprint-property-2026-11-07.md"
  - "stripe-changelog-clover-2026-01-28-outbound-setup-intents-error-codes-2026-11-07.md"
  - "stripe-changelog-basil-2025-04-30-adds-support-for-global-payouts-2026-11-07.md"
  - "stripe-changelog-basil-2025-06-30-enhance-money-management-apis-2026-11-07.md"
  - "stripe-changelog-basil-2025-07-30-add-financial-address-requirement-2026-11-07.md"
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
| Basil | `2025-03-31.basil` lists the move from Upcoming Invoice methods to Create Preview Invoice and removal of legacy usage-based billing as breaking API changes. That release lists adding Checkout Session custom UI mode as a non-breaking API change and adding `initCheckout` as a non-breaking Stripe.js change (lines 1452–1493). See [[raw/stripe-changelog-basil-2026-11-07]] for the complete Basil family matrix. |
| Acacia | `2024-09-30.acacia` lists Meter Event v2 endpoints as a non-breaking Billing API addition and consent modeling when saving cards with Terminal as a breaking Terminal API change (lines 1762–1813). See [[raw/stripe-changelog-acacia-2026-11-07]] for the complete Acacia family matrix. |

The `2026-09-30.endive` Trial Offer general-availability row gives a release classification. The November [[source-stripe-subscriptions-trial-offers#November 2026 trial-offer requirements|Trial Offers guide]] supplies the integration scope. It specifies `2026-09-30.endive` or later and flexible billing for subscription use, private preview for invited accounts using flexible-billing Stripe-hosted Checkout, and separate public preview for API-only subscription schedules with timestamp offers. Its schedule examples pin `2026-03-25.preview` (November Trials guide lines 25–43 and 241–279).

### 2024-09-30.acacia change notes

- [[source-stripe-api-account-links-create#September 2024 Acacia Account Link collection fields]] — 2024-09-30.acacia reference. Acacia v1 Account Link collection_options fields default.

- [[source-stripe-api-accounts-object#September 2024 Acacia risk verification details]] — 2024-09-30.acacia reference. Acacia risk verification requirements and historical Account API scope.

- [[source-stripe-usage-based-billing-alerts-setup#September 2024 Acacia Billing Alert resource and operations]] — 2024-09-30.acacia reference. Acacia Billing Alert operations and lifecycle coverage.

- [[raw/stripe-changelog-acacia-2024-09-30-adds-girocard-paymentmethod-brand-network-2026-11-07]] — Acacia archived Girocard `card.network` option on specific operations and object responses.

- [[raw/stripe-changelog-acacia-2024-09-30-adds-offline-details-card-present-paymentmethods-2026-11-07]] — Acacia card_present wallet-detail note behind an offline-themed URL. The REST rows cover Charge, PaymentMethod, and ConfirmationToken.

- [[raw/stripe-changelog-acacia-2024-09-30-adds-tax-id-type-hr-oib-croatian-personal-id-number-2026-11-07]] — 2024-09-30.acacia reference. Acacia Croatian OIB type.

- [[raw/stripe-changelog-acacia-2024-09-30-affirm-transaction-id-dashboard-2026-11-07]] — 2024-09-30.acacia reference. Archived change note on adds support for Affirm transaction IDs.

- [[raw/stripe-changelog-acacia-2024-09-30-api-v2-thin-events-2026-11-07]] — 2024-09-30.acacia reference. Acacia API v2 thin-event retrieval; current envelope and delivery authorities remain separate.

- [[raw/stripe-changelog-acacia-2024-09-30-automatically-finalizes-at-invoice-2026-11-07]] — 2024-09-30.acacia reference. Acacia invoice automatically_finalizes_at scheduling.

- [[raw/stripe-changelog-acacia-2024-09-30-billing-alert-trigger-event-2026-11-07]] — 2024-09-30.acacia reference. Acacia billing.alert.triggered event envelope.

- [[raw/stripe-changelog-acacia-2024-09-30-billing-alert-webhook-listener-2026-11-07]] — 2024-09-30.acacia reference. Acacia billing.alert.triggered registration in WebhookEndpoint create and update.

- [[raw/stripe-changelog-acacia-2024-09-30-billing-alerts-api-2026-11-07]] — 2024-09-30.acacia reference. Acacia Alert API versions and operations.

- [[raw/stripe-changelog-acacia-2024-09-30-billing-alerts-contextualizing-filters-2026-11-07]] — 2024-09-30.acacia reference. Acacia contextual Alert filter migration.

- [[raw/stripe-changelog-acacia-2024-09-30-billing-alerts-subscription-items-subscriptions-2026-11-07]] — 2024-09-30.acacia reference. Acacia subscription and subscription-item Alert applicability.

- [[raw/stripe-changelog-acacia-2024-09-30-billing-due-date-webhooks-2026-11-07]] — 2024-09-30.acacia reference. Acacia invoice due and overdue event types.

- [[raw/stripe-changelog-acacia-2024-09-30-billing-mutlibanco-support-2026-11-07]] — 2024-09-30.acacia reference. Archived change note on adds support for using the Multibanco payment method with  billing.

- [[source-stripe-api-customer-portal-configurations-create#September 2024 Acacia Portal subscription update options]] — 2024-09-30.acacia reference. Acacia optional Portal subscription update product and price choices.

- [[source-stripe-api-charges-object#September 2024 Acacia BLIK buyer ID]] — 2024-09-30.acacia reference. Acacia BLIK Charge buyer identifier scope.

- [[raw/stripe-changelog-acacia-2024-09-30-card-interac-present-support-2026-11-07]] — 2024-09-30.acacia reference. Acacia card-present Interac branch.

- [[source-stripe-api-issuing-cards-create#September 2024 Acacia Issuing shipping validation]] — 2024-09-30.acacia reference. Acacia physical Issuing shipping validation default and submitted enum.

- [[raw/stripe-changelog-acacia-2024-09-30-charges-klarna-payer-details-country-2026-11-07]] — 2024-09-30.acacia reference. Acacia Klarna payer country on Charge.

- [[raw/stripe-changelog-acacia-2024-09-30-checkout-update-method-2026-11-07]] — 2024-09-30.acacia reference. Archived change note on adds a method to update the metadata for Checkout Sessions.

- [[raw/stripe-changelog-acacia-2024-09-30-credit-note-email-type-2026-11-07]] — 2024-09-30.acacia reference. Archived change note on adds support for email types to Credit Notes.

- [[source-stripe-api-checkout-sessions-object#September 2024 Acacia Checkout line item description]] — 2024-09-30.acacia reference. Acacia optional Checkout Session LineItem description response field.

- [[raw/stripe-changelog-acacia-2024-09-30-display-amazonpay-dispute-type-2026-11-07]] — 2024-09-30.acacia reference. Archived change note on displays Amazon Pay dispute type on Disputes.

- [[raw/stripe-changelog-acacia-2024-09-30-displays-authorization-code-for-charges-2026-11-07]] — Acacia archived card-only Charge `payment_method_details.card.authorization_code` path.

- [[source-stripe-api-treasury-outbound-payments-object#September 2024 CHIPS wire tracking and nullable IMAD]] — 2024-09-30.acacia reference. Treasury v1 domestic CHIPS tracing and test-helper scope.

- [[raw/stripe-changelog-acacia-2024-09-30-disputes-case-type-card-2026-11-07]] — 2024-09-30.acacia reference. Archived change note on adds support for identifying the case type for card disputes.

- [[raw/stripe-changelog-acacia-2024-09-30-ef-features-2026-11-07]] — Acacia note centered on ReceivedDebit. Its REST table adds `international_transaction` to both ReceivedDebit and ReceivedCredit failure_code (raw lines 19–22).

- [[raw/stripe-changelog-acacia-2024-09-30-error-code-invalid-mandate-reference-prefix-2026-11-07]] — 2024-09-30.acacia reference. Acacia invalid mandate reference prefix error.

- [[raw/stripe-changelog-acacia-2024-09-30-error-code-transaction-limit-2026-11-07]] — 2024-09-30.acacia reference. Acacia transaction-limit error.

- [[source-stripe-api-financial-connections-sessions-create#September 2024 Acacia standalone Session subcategory filters]] — 2024-09-30.acacia reference. Acacia standalone Financial Connections Session filter scope.

- [[source-stripe-ach-direct-debit#September 2024 Acacia Financial Connections payment-method filters]] — 2024-09-30.acacia reference. Financial Connections subcategory filters for payment-method creation.

- [[raw/stripe-changelog-acacia-2024-09-30-identity-verification-session-related-customer-2026-11-07]] — 2024-09-30.acacia reference. Archived change note on adds parameter to link Verification Sessions to Customers.

- [[raw/stripe-changelog-acacia-2024-09-30-invoice-rendering-template-methods-2026-11-07]] — 2024-09-30.acacia reference. Archived change note on adds retrieve and archive methods for Invoice Rendering Templates.

- [[raw/stripe-changelog-acacia-2024-09-30-invoice-rendering-template-parameter-2026-11-07]] — 2024-09-30.acacia reference. Archived change note on adds support for templates to Invoices and Customers.

- [[raw/stripe-changelog-acacia-2024-09-30-invoice-rendering-template-resource-2026-11-07]] — 2024-09-30.acacia reference. Archived change note on adds Invoice Rendering Templates for Invoices.

- [[raw/stripe-changelog-acacia-2024-09-30-invoice-rendering-template-version-2026-11-07]] — 2024-09-30.acacia reference. Archived change note on adds version support for Invoice Rendering Templates.

- [[raw/stripe-changelog-acacia-2024-09-30-invoicing-bulk-line-item-operations-2026-11-07]] — 2024-09-30.acacia reference. Archived change note on adds support for bulk invoice line item operations.

- [[raw/stripe-changelog-acacia-2024-09-30-issuing-address-validation-2026-11-07]] — 2024-09-30.acacia reference. Archived change note on adds address validation for physical cards.

- [[raw/stripe-changelog-acacia-2024-09-30-issuing-webhook-fund-deduction-2026-11-07]] — 2024-09-30.acacia reference. Archived change note on adds a new webhook event for when funds are deducted as part of a dispute.

- [[source-stripe-api-test-clocks-object#September 2024 Acacia Test Clock status details]] — 2024-09-30.acacia reference. Acacia required Test Clock status_details resource hash.

- [[source-stripe-api-payment-link-create#September 2024 Acacia Payment Link payment methods]] — 2024-09-30.acacia reference. Acacia Multibanco, Twint and Zip Payment Link enum scope.

- [[source-stripe-products-prices#September 2024 Acacia inline default Price custom amount]] — 2024-09-30.acacia reference. Acacia Product Create inline default Price custom_unit_amount.

- [[source-stripe-checkout-collect-taxes#September 2024 Acacia required Tax IDs]] — 2024-09-30.acacia reference. Acacia Checkout and ordinary Payment Link tax ID requirement.

- [[source-stripe-api-tax-calculations-retrieve#September 2024 Acacia Tax Calculation retrieval window]] — 2024-09-30.acacia reference. Acacia Tax Calculation retrieval by ID and 90-day window.

- [[raw/stripe-changelog-acacia-2024-09-30-support-customer-payment-method-preview-2026-11-07]] — 2024-09-30.acacia reference. Archived change note on adds customer ID to payment method preview on a confirmation token.

- [[raw/stripe-changelog-acacia-2024-09-30-support-payment-element-customer-session-2026-11-07]] — 2024-09-30.acacia reference. Archived change note on adds support for the Payment Element on a Customer Session.

- [[raw/stripe-changelog-acacia-2024-09-30-support-payment-method-options-confirmation-2026-11-07]] — 2024-09-30.acacia reference. Archived change note on adds option to retrieve CVC tokens on Confirmation Tokens.

- [[raw/stripe-changelog-acacia-2024-09-30-support-status-details-test-clock-2026-11-07]] — Acacia Test Clock advance target_frozen_time in the title and addition of the status_details resource hash in the REST table.

- [[raw/stripe-changelog-acacia-2024-09-30-support-us-state-sales-tax-elections-api-2026-11-07]] — 2024-09-30.acacia reference. Archived change note on adds support for specifying US state sales tax elections while creating tax registrations.

- [[raw/stripe-changelog-acacia-2024-09-30-switzerland-tax-uid-2026-11-07]] — 2024-09-30.acacia reference. Acacia Switzerland UID.

- [[raw/stripe-changelog-acacia-2024-09-30-tax-posting-time-on-creation-2026-11-07]] — 2024-09-30.acacia reference. Archived change note on adds support for posting time on tax transaction creation.

- [[source-stripe-api-account-sessions-object#September 2024 Acacia tax embedded components]] — 2024-09-30.acacia reference. Acacia Account Session Tax Settings and Tax Registrations.

- [[source-stripe-api-payment-methods-object#September 2024 Acacia offline collection details]] — 2024-09-30.acacia reference. Acacia offline collection details on card_present PaymentMethods.

- [[source-stripe-api-terminal-readers-object#September 2024 Acacia Terminal S700 reader type]] — 2024-09-30.acacia reference. Acacia Terminal Reader device_type and distinct S700 hardware context.

- [[raw/stripe-changelog-acacia-2024-09-30-terminal-reboot-window-2026-11-07]] — 2024-09-30.acacia reference. Archived change note on adds support for configuring the reboot time setting.

- [[raw/stripe-changelog-acacia-2024-09-30-terminal-remove-customer-consent-require-allow-redisplay-2026-11-07]] — 2024-09-30.acacia reference. Archived change note on updates consent modeling for saving cards with Terminal.

- [[raw/stripe-changelog-acacia-2024-09-30-twint-support-payment-method-configuration-2026-11-07]] — 2024-09-30.acacia reference. Archived change note on adds Twint to the PaymentMethodConfiguration API.

- [[source-stripe-usage-based-billing-recording-usage-api#September 2024 Acacia Meter Event Stream launch]] — 2024-09-30.acacia reference. Meter Event Streams launch and historically distinct throughput statements.

### 2024-10-28.acacia change notes

- [[source-stripe-alma#October 2024 Acacia Alma API support]] — 2024-10-28.acacia reference. Alma in France and scoped Account, Checkout and ordinary Payment Link API changes.

- [[raw/stripe-changelog-acacia-2024-10-28-amazon-pay-domain-registration-2026-11-07]] — 2024-10-28.acacia reference. Amazon Pay domain registration and PaymentMethodDomain activation status.

- [[raw/stripe-changelog-acacia-2024-10-28-billing-credits-apis-2026-11-07]] — 2024-10-28.acacia reference. Dated introduction of Credit Grant and related Billing Credits APIs.

- [[source-stripe-api-credit-notes-object#October 2024 Acacia Credit Note pre-tax credits]] — 2024-10-28.acacia reference. CreditNote and CreditNoteLineItem pretax_credit_amounts reporting.

- [[source-stripe-api-invoices-object#October 2024 Acacia pre-tax credit reporting]] — 2024-10-28.acacia reference. Invoice total_pretax_credit_amounts and Invoice Line Item pretax_credit_amounts.

- [[raw/stripe-changelog-acacia-2024-10-28-customer-portal-config-business-profile-2026-11-07]] — 2024-10-28.acacia reference. Customer Portal Configuration Create business_profile optionality.

- [[source-stripe-api-customer-portal-configurations-create#October 2024 Acacia scheduled Portal downgrades]] — 2024-10-28.acacia reference. Portal Configuration downgrade scheduling at period end.

- [[source-stripe-api-account-sessions-object#October 2024 Acacia component authentication controls]] — 2024-10-28.acacia reference. Versioned disable_stripe_user_authentication features and component scope.

- [[raw/stripe-changelog-acacia-2024-10-28-event-destinations-api-2026-11-07]] — 2024-10-28.acacia reference. Event Destinations v2 rollout for webhook and Amazon EventBridge subscriptions.

- [[raw/stripe-changelog-acacia-2024-10-28-forwarding-api-metadata-field-2026-11-07]] — 2024-10-28.acacia reference. ForwardingRequest Create and object metadata for reconciliation.

- [[raw/stripe-changelog-acacia-2024-10-28-issuing-transactions-updated-receipt-event-2026-11-07]] — 2024-10-28.acacia reference. Issuing Transaction receipt update event and WebhookEndpoint registration enum.

- [[source-stripe-api-accounts-object#October 2024 Acacia Account pricing groups]] — 2024-10-28.acacia reference. Connected Account pricing group assignment and readback.

- [[source-stripe-refunds#October 2024 Acacia refund webhook coverage]] — 2024-10-28.acacia reference. Historical expansion of refund.created, refund.updated and refund.failed.

- [[raw/stripe-changelog-acacia-2024-10-28-schedule-invoice-finalization-2026-11-07]] — 2024-10-28.acacia reference. Invoice Create and Update automatically_finalizes_at scheduling input.

- [[source-stripe-korea-payment-methods#October 2024 Acacia South Korean payment method API surfaces]] — 2024-10-28.acacia reference. Five payment methods and distinct Account, Checkout, Invoice and Subscription API surfaces.

- [[raw/stripe-changelog-acacia-2024-10-28-tax-ids-2026-11-07]] — 2024-10-28.acacia reference. Versioned Tax ID enum additions for the listed country and identifier pairs.

- [[raw/stripe-changelog-acacia-2024-10-28-tax-registration-new-countries-2026-11-07]] — 2024-10-28.acacia reference. Nine dated Tax Registration country_options additions on Create and object.

- [[source-stripe-api-tax-rates-object#October 2024 Acacia retail delivery fee tax type]] — 2024-10-28.acacia reference. retail_delivery_fee and flat-rate additions across Tax Rates, Tax Calculations and bulk Invoice line requests.

- [[source-stripe-api-customers-update#October 2024 Acacia automatic tax location validation]] — 2024-10-28.acacia reference. Customer Update tax.validate_location auto eligibility and HTTP 400 behavior.

- [[raw/stripe-changelog-acacia-2024-10-28-terminal-tipping-pln-2026-11-07]] — 2024-10-28.acacia reference. PLN on-reader tipping option in Terminal Configuration Create, Update and object.

- [[raw/stripe-changelog-acacia-2024-10-28-testmode-helper-shipping-status-2026-11-07]] — 2024-10-28.acacia reference. Physical Issuing Card test helper for the submitted state.

- [[raw/stripe-changelog-acacia-2024-10-28-visa-compelling-evidence-3-0-2026-11-07]] — 2024-10-28.acacia reference. Visa Compelling Evidence 3.0 Dispute evidence and eligibility field additions.

### 2024-11-20.acacia change notes

- [[source-stripe-api-accounts-object#November 2024 Acacia Account disabled reason types]] — 2024-11-20.acacia reference. Account requirements and future_requirements disabled_reason changed from string to enum.

- [[source-stripe-api-account-sessions-object#November 2024 Acacia Account Session authentication response]] — 2024-11-20.acacia reference. Required authentication response field on five listed embedded components.

- [[source-stripe-api-checkout-sessions-create#November 2024 Acacia Adaptive Pricing override]] — 2024-11-20.acacia reference. Checkout Session Adaptive Pricing override of Dashboard setting.

- [[source-stripe-api-issuing-authorizations-test-mode-create#November 2024 Acacia test-mode authorization amounts]] — 2024-11-20.acacia reference. Test-mode Issuing Authorization Create merchant_amount, merchant_currency and optional amount.

- [[raw/stripe-changelog-acacia-2024-11-20-advanced-card-features-2026-11-07]] — 2024-11-20.acacia reference. Four Checkout card authorization and capture options for IC+ payment-mode manual-capture Sessions.

- [[source-stripe-api-persons-object#November 2024 Acacia Person authorizer relationship]] — 2024-11-20.acacia reference. Person authorizer eligibility and operation-specific evidence.

- [[raw/stripe-changelog-acacia-2024-11-20-checkout-sessions-sepa-debit-bacs-debit-mandate-options-2026-11-07]] — 2024-11-20.acacia reference. Checkout Session SEPA and Bacs mandate-option changes.

- [[source-stripe-api-treasury-inbound-transfers-object#November 2024 Acacia InboundTransfer origin payment method]] — 2024-11-20.acacia reference. Nullable Treasury v1 response origin_payment_method with separate ACH requirement.

- [[raw/stripe-changelog-acacia-2024-11-20-issuing-fraud-challenges-2026-11-07]] — 2024-11-20.acacia reference. Two Issuing Authorization fraud challenge evidence fields.

- [[raw/stripe-changelog-acacia-2024-11-20-li-vat-2026-11-07]] — 2024-11-20.acacia reference. Liechtenstein VAT Tax ID type.

- [[raw/stripe-changelog-acacia-2024-11-20-link-card-brand-2026-11-07]] — 2024-11-20.acacia reference. Link card brand rendering on specified Charge and PaymentMethod card schemas.

- [[source-stripe-customer-balance-funding-instructions#November 2024 Acacia bank transfer beneficiary details]] — 2024-11-20.acacia reference. Four ABA and SWIFT beneficiary fields on two response surfaces.

- [[raw/stripe-changelog-acacia-2024-11-20-payout-trace-id-api-2026-11-07]] — 2024-11-20.acacia reference. Historical payout trace_id lookup and distinct retrieval status.

- [[source-stripe-refunds#November 2024 Acacia refund network decline codes]] — 2024-11-20.acacia reference. BLIK and Swish Refund destination_details network_decline_code.

- [[source-stripe-api-tax-rates-object#November 2024 Acacia service tax type]] — 2024-11-20.acacia reference. service_tax on Tax Rates, bulk Invoice line requests and the listed calculation and transaction breakdowns.

- [[source-stripe-api-checkout-sessions-create#November 2024 Acacia South Korean Checkout capture and saving]] — 2024-11-20.acacia reference. Five manual capture options and three documented future-use options for South Korean Checkout payment methods.

- [[source-stripe-api-checkout-sessions-create#November 2024 Acacia recurring Checkout submit type]] — 2024-11-20.acacia reference. Recurring Checkout and ordinary Payment Link submit_type additions.

### 2024-12-18.acacia change notes

- [[source-stripe-api-invoices-object#December 2024 Acacia automatic tax disabled reason]] — 2024-12-18.acacia reference. Invoice, Subscription and Subscription Schedule automatic-tax disabled_reason fields.

- [[source-stripe-payment-links#December 2024 Acacia Payment Link trial period update]] — 2024-12-18.acacia reference. Payment Link Update trial_period_days and scope for future subscriptions.

- [[source-stripe-usage-based-billing-credits-overview#December 2024 Acacia billing credits after invoice voiding]] — 2024-12-18.acacia reference. Reinstated grant balance, expiry and credit ledger enum on Invoice void.

- [[source-stripe-api-accounts-object#December 2024 Acacia optional business profile response fields]] — 2024-12-18.acacia reference. Account annual_revenue and estimated_worker_count returned, null or omitted.

- [[source-stripe-api-cards-object#December 2024 Acacia Card and Source redisplay controls]] — 2024-12-18.acacia reference. Card and Source allow_redisplay and qualified PaymentMethod Update linkage.

- [[source-stripe-api-charges-object#December 2024 Acacia Charge network transaction ID]] — 2024-12-18.acacia reference. Charge network transaction ID population and reference-path qualification.

- [[source-stripe-api-charges-object#December 2024 Acacia Amazon Pay and Revolut Pay funding details]] — 2024-12-18.acacia reference. Charge payment-method funding details and PaymentIntent latest_charge retrieval.

- [[source-stripe-api-issuing-authorizations-object#December 2024 Acacia Issuing network fallback authorizations]] — 2024-12-18.acacia reference. Issuing Authorization network fallback outcomes and webhook distinctions.

- [[source-stripe-api-issuing-authorizations-object#December 2024 Acacia Issuing merchant tax ID]] — 2024-12-18.acacia reference. Issuing Authorization and Transaction merchant_data tax_id with French-seller population prose.

- [[raw/stripe-changelog-acacia-2024-12-18-mandate-reference-prefix-2026-11-07]] — 2024-12-18.acacia reference. Versioned SEPA Direct Debit and Bacs Direct Debit mandate reference prefixes.

- [[source-stripe-api-errors#December 2024 Acacia network advice and decline codes]] — 2024-12-18.acacia reference. Versioned network_advice_code and network_decline_code response fields.

- [[source-stripe-bank-transfers-accept-payment#December 2024 Acacia bank transfer beneficiary addresses]] — 2024-12-18.acacia reference. Beneficiary addresses on the listed FundingInstructions and PaymentIntent financial address shapes.

- [[source-stripe-payouts-minimum-balance#December 2024 Acacia payout minimum balance transactions]] — 2024-12-18.acacia reference. Automatic payout minimum balance hold and release transaction types.

- [[source-stripe-api-customer-portal-configurations-object#December 2024 Acacia Portal schedule response requiredness]] — 2024-12-18.acacia reference. Required schedule_at_period_end configuration response field.

- [[raw/stripe-changelog-acacia-2024-12-18-regulated-status-2026-11-07]] — 2024-12-18.acacia reference. regulated_status on the listed Issuing Card, Charge, ConfirmationToken and PaymentMethod card surfaces.

- [[source-stripe-billing-customer-tax-ids#December 2024 Acacia tax IDs for 19 countries]] — 2024-12-18.acacia reference. Versioned tax ID enum and country scope.

- [[raw/stripe-changelog-acacia-2024-12-18-tax-registration-21-new-countries-2026-11-07]] — 2024-12-18.acacia reference. Tax Registration country and country-specific options matrix.

- [[source-stripe-api-payouts-object#December 2024 Acacia payout trace ID requiredness]] — 2024-12-18.acacia reference. Payout trace_id response requiredness and separate bank trace availability.

- [[raw/stripe-changelog-acacia-2024-12-18-vault-and-forward-request-signature-replacement-2026-11-07]] — 2024-12-18.acacia reference. ForwardingRequest request_signature replacement on Create and object.

- [[raw/stripe-changelog-acacia-2024-12-18-visa-compliance-2026-11-07]] — 2024-12-18.acacia reference. Versioned Dispute evidence and eligibility fields for Visa compliance.

### 2025-01-27.acacia change notes

- [[source-stripe-payment-links#January 2025 Acacia Payment Link phone collection update]] — 2025-01-27.acacia reference. Phone number collection control for existing ordinary Payment Links.

- [[source-stripe-api-charges-object#January 2025 Acacia Charge outcome and error advice codes]] — 2025-01-27.acacia reference. Charge outcome advice_code and versioned error response hashes.

- [[raw/stripe-changelog-acacia-2025-01-27-checkout-sessions-discounts-field-2026-11-07]] — 2025-01-27.acacia reference. Versioned applied discounts array on the Checkout Session object.

- [[raw/stripe-changelog-acacia-2025-01-27-checkout-sudan-shipping-support-2026-11-07]] — 2025-01-27.acacia reference. Versioned SD shipping country enum in Checkout Sessions and ordinary Payment Links.

- [[source-stripe-api-accounts-object#January 2025 Acacia directorship declaration]] — 2025-01-27.acacia reference. Versioned directorship declaration fields in Accounts v1.

- [[source-stripe-api-account-sessions#January 2025 Acacia Issuing and Treasury embedded components]] — 2025-01-27.acacia reference. Four Issuing and Treasury Account Session Create component controls.

- [[source-stripe-api-treasury-financial-accounts#January 2025 Acacia multiple Treasury Financial Accounts]] — 2025-01-27.acacia reference. Multiple Treasury v1 Financial Accounts, closure and linked-transfer field additions.

- [[source-stripe-api-accounts-object#January 2025 Acacia ownership exemption reason]] — 2025-01-27.acacia reference. Accounts v1 ownership exemption reason and verification scope.

- [[source-stripe-pay-by-bank#January 2025 Acacia Pay by Bank API support]] — 2025-01-27.acacia reference. Pay by Bank launch and versioned API resource scope.

- [[source-stripe-api-charges-object#January 2025 Acacia PayPal buyer country]] — 2025-01-27.acacia reference. Read-only PayPal buyer country and separate ConfirmationToken schema row.

- [[source-stripe-api-accounts-object#January 2025 Acacia beneficial ownership document]] — 2025-01-27.acacia reference. Accounts v1 proof_of_ultimate_beneficial_ownership request fields.

- [[raw/stripe-changelog-acacia-2025-01-27-terminal-jp-supported-country-2026-11-07]] — 2025-01-27.acacia reference. JPY on-reader tipping option in Terminal Configuration Create, Update and object.

### 2025-02-24.acacia change notes

- [[raw/stripe-changelog-acacia-2025-02-24-afterpay-shipping-details-optional-2026-11-07]] — 2025-02-24.acacia reference. Afterpay PaymentIntent shipping optionality and address fields when supplied.

- [[source-stripe-usage-based-billing-credits-setup#February 2025 Acacia Billing Credit price scope]] — 2025-02-24.acacia reference. Credit Grant metered prices or price_type and balance-summary applicability filter.

- [[raw/stripe-changelog-acacia-2025-02-24-billing-credits-priority-2026-11-07]] — 2025-02-24.acacia reference. Credit Grant priority order and Create and object scope.

- [[source-stripe-api-checkout-sessions-object#February 2025 Acacia Checkout collected information]] — 2025-02-24.acacia reference. Checkout shipping details introduced under collected_information before the Basil removal.

- [[raw/stripe-changelog-acacia-2025-02-24-checkout-add-brands-blocked-2026-11-07]] — 2025-02-24.acacia reference. Checkout Session Create card brand restriction array and object scope.

- [[source-stripe-klarna-accept-payment#February 2025 Acacia Klarna optional billing fields]] — 2025-02-24.acacia reference. Dated Klarna billing country and email optionality and currency scope.

- [[source-stripe-products-prices#February 2025 Acacia inline default Price metadata]] — 2025-02-24.acacia reference. Product Create default_price_data.metadata for the inline Price.

- [[source-stripe-bank-debits#February 2025 Acacia bank debit target date]] — 2025-02-24.acacia reference. Historical target_date parameter and Debit payment-method scope.

#### 2025-02-24.acacia Stripe.js change notes

- [[raw/stripe-changelog-acacia-2025-02-24-stripe-js-versioning-2026-11-07]] — 2025-02-24.acacia reference. Hosted Stripe.js versioning and twice-yearly major update cadence.

### 2025-03-31.basil change notes

- [[source-stripe-billie#March 2025 Basil Billie API support]] — 2025-03-31.basil reference. Billie REST method and capability additions and single-use scope.

- [[source-stripe-api-checkout-sessions-create#March 2025 Basil Checkout custom UI mode]] — 2025-03-31.basil reference. Historical Checkout Session Create and object custom ui_mode value.

- [[source-stripe-api-invoices-object#March 2025 Basil multiple partial payments on invoices]] — 2025-03-31.basil reference. InvoicePayment resource and migration from single-payment assumptions.

- [[source-stripe-api-balance-transactions-object#March 2025 Basil Pay with Stripe Balance transaction types]] — 2025-03-31.basil reference. Connect payment debit and refund reversal signs by account side.

- [[source-stripe-adaptive-pricing#March 2025 Basil Adaptive Pricing presentment details]] — 2025-03-31.basil reference. Adaptive Pricing reporting migration using presentment_details and Session currency.

- [[source-stripe-api-invoices-object#March 2025 Basil invoicing parent migration]] — 2025-03-31.basil reference. Typed parent relationships on Invoice, Invoice Item and Invoice Line Item.

- [[source-stripe-api-accounts-object#March 2025 Basil requirement error codes]] — 2025-03-31.basil reference. Accounts v1, Capability, Person and external bank account requirement error codes.

- [[source-stripe-api-accounts-object#March 2025 Basil read-only KYC fields]] — 2025-03-31.basil reference. Listed Account and Person read-only KYC fields across requirement collection modes.

- [[source-stripe-api-events-types#March 2025 Basil Billing Credit webhook types]] — 2025-03-31.basil reference. Credit Grant created and updated and Credit Balance Transaction created webhooks.

- [[raw/stripe-changelog-basil-2025-03-31-billing-meter-webhooks-2026-11-07]] — 2025-03-31.basil reference. Four Billing Meter lifecycle webhook event types.

- [[source-stripe-api-checkout-sessions-object#March 2025 Basil subscription Checkout completion]] — 2025-03-31.basil reference. Versioned subscription and invoice creation timing around Checkout completion.

- [[source-stripe-api-checkout-sessions-object#March 2025 Basil Checkout shipping details migration]] — 2025-03-31.basil reference. Checkout Session shipping_details migration to collected_information.

- [[raw/stripe-changelog-basil-2025-03-31-checkout-session-shipping-options-update-param-2026-11-07]] — 2025-03-31.basil reference. Historical shipping_options input on Checkout Session Update.

- [[raw/stripe-changelog-basil-2025-03-31-checkout-optional-items-2026-11-07]] — 2025-03-31.basil reference. Versioned Checkout Session and ordinary Payment Link optional_items.

- [[raw/stripe-changelog-basil-2025-03-31-cs-add-checkout-session-permissions-2026-11-07]] — 2025-03-31.basil reference. Checkout Session shipping-update permissions and server_only behavior.

- [[source-stripe-payment-links#March 2025 Basil Payment Link custom field defaults]] — 2025-03-31.basil reference. Text, numeric and dropdown custom field default_value on ordinary Payment Links.

- [[source-stripe-terminal-regional#March 2025 Basil Interac capture method migration]] — 2025-03-31.basil reference. Interac top-level manual capture removal and separate card_present override.

- [[source-stripe-billing-subscriptions-usage-based-legacy#March 2025 Basil legacy usage billing retirement]] — 2025-03-31.basil reference. March migration from legacy Usage Records and price fields to Billing Meters.

- [[source-stripe-subscriptions-coupons#March 2025 Basil stackable discount migration]] — 2025-03-31.basil reference. Operation-scoped replacement of singular coupon, promotion code and discount fields.

- [[source-stripe-api-subscriptions-object#March 2025 Basil subscription item periods]] — 2025-03-31.basil reference. Subscription billing period migration to SubscriptionItem and event change.

- [[source-stripe-api-pagination#March 2025 Basil List total_count expansion removal]] — 2025-03-31.basil reference. List total_count expansion removal, has_more migration and nested-list exception.

- [[source-stripe-api-accounts-update#March 2025 Basil Hosted Invoice Page payment method saving]] — 2025-03-31.basil reference. Accounts v1 control for saving payment methods after one-time hosted invoice payments.

- [[source-stripe-subscriptions-invoices#March 2025 Basil manual invoice line tax fields]] — 2025-03-31.basil reference. Manual invoice line taxability_reason and jurisdiction_level on single and bulk requests.

- [[source-stripe-api-invoices-create-preview#March 2025 Basil migration from Upcoming Invoice]] — 2025-03-31.basil reference. Removal of both Upcoming Invoice routes and the scoped Create Preview selectors.

- [[source-stripe-api-invoiceitems-object#March 2025 Basil invoice item pricing migration]] — 2025-03-31.basil reference. Polymorphic pricing fields and separate writes and readback.

- [[source-stripe-api-invoices-object#March 2025 Basil invoice and credit note tax migration]] — 2025-03-31.basil reference. Invoice and Credit Note aggregate totals and line tax migration.

- [[source-stripe-api-issuing-authorizations-object#March 2025 Basil Issuing authorization expiry status]] — 2025-03-31.basil reference. Issuing authorization expired versus reversed and the List status enum.

- [[source-stripe-api-issuing-authorizations-object#March 2025 Basil Issuing authorization JSON response]] — 2025-03-31.basil reference. Issuing authorization request webhook JSON negotiation and scoped 406 behavior.

- [[source-stripe-klarna#March 2025 Basil Klarna on the Hosted Invoice Page]] — 2025-03-31.basil reference. Klarna for hosted send-invoice collection and scoped Invoice and Subscription settings.

- [[source-stripe-wechat-pay-accept-payment#March 2025 Basil WeChat Pay client timing]] — 2025-03-31.basil reference. WeChat Pay client optionality before confirmation and separate confirmation prose.

- [[source-stripe-usage-based-billing-meters-configure#March 2025 Basil last meter aggregation]] — 2025-03-31.basil reference. Billing Meter last formula and separate existing meter boundary.

- [[source-stripe-payment-methods#March 2025 Basil Naver Pay PaymentMethod update restriction]] — 2025-03-31.basil reference. Naver Pay-specific PaymentMethod creation fields removed from Update.

- [[source-stripe-naver-pay-set-up-future-payments#March 2025 Basil Naver Pay saving and reuse]] — 2025-03-31.basil reference. Naver Pay save paths and buyer identifier evidence with distinct API roles.

- [[source-stripe-customer-balance#March 2025 Basil Checkout subscription balance transactions]] — 2025-03-31.basil reference. Checkout subscription CustomerBalanceTransaction entries and paired expiry reversals.

- [[source-stripe-api-issuing-authorizations-object#March 2025 Basil Issuing network fallback reason]] — 2025-03-31.basil reference. Issuing Authorization request_history network_fallback enum and dated scope.

- [[source-stripe-nz-becs-debit#March 2025 Basil New Zealand BECS Debit API support]] — 2025-03-31.basil reference. New Zealand BECS Debit historical API and capability additions.

- [[source-stripe-api-persons-object#March 2025 Basil Person political exposure enum]] — 2025-03-31.basil reference. Person political_exposure wording and Token Create REST enum scope.

- [[source-stripe-api-v2-overview#March 2025 Basil v2 Events and Event Destinations pagination]] — 2025-03-31.basil reference. Historical page token removal on two v2 List endpoints and later parameter discrepancy.

- [[source-stripe-refunds#March 2025 Basil partial capture and cancellation refund changes]] — 2025-03-31.basil reference. Partial capture and cancellation Refund, Charge, balance and event changes.

- [[source-stripe-subscriptions-coupons#March 2025 Basil coupon duration restriction and reversal]] — 2025-03-31.basil reference. Historical amount-off forever coupon restrictions and January 2026 Clover reversal.

- [[raw/stripe-changelog-basil-2025-03-31-satispay-lpm-2026-11-07]] — 2025-03-31.basil reference. Historical Satispay single-use launch for businesses in Italy accepting EU buyers.

- [[source-stripe-terminal-save-directly#March 2025 Basil Terminal mobile wallet setup error]] — 2025-03-31.basil reference. Terminal mobile-wallet setup failure and separate error-enum surfaces.

- [[raw/stripe-changelog-basil-2025-03-31-terminal-wifi-configuration-2026-11-07]] — 2025-03-31.basil reference. Terminal Configuration Wi-Fi branch and historical reader bootstrap.

- [[source-stripe-vault-and-forward#March 2025 Basil Vault and Forward preconnection timeouts]] — 2025-03-31.basil reference. HTTP 402 for preconnection timeout and narrow documented retry boundary.

#### 2025-03-31.basil Stripe.js change notes

- [[raw/stripe-changelog-basil-2025-03-31-add-init-checkout-2026-11-07]] — 2025-03-31.basil reference. Historical Stripe.js initCheckout for Elements with Checkout Sessions.

- [[source-stripe-payment-element#March 2025 Basil Payment Element layout defaults]] — 2025-03-31.basil reference. Historical Stripe.js accordion default and collapse migration wording.

### April 2025 Global Payouts preview launch

The April 30 changelog announces a US and UK launch for sending money directly to third parties. It describes no-code, hosted and API paths for sending and tracking payouts without using Stripe to accept payments. The REST change matrix and upgrade instructions use `Stripe-Version: 2025-04-30.preview`. The release URL is under Basil. The REST table adds v2 Core Account Link Create, and the prose identifies Account Links as a route to Stripe-hosted Recipient Onboarding (changelog raw lines 9–26, 30–38 and 258–265).

- Financial Accounts configure money movement and Financial Addresses supply information for sending funds to them. Inbound Transfers move funds from the user’s own PaymentMethod to that user’s Financial Account. Outbound Payments send funds from a Financial Account to a third party. Outbound Transfers send funds from that account to oneself (changelog raw lines 15–20).
- Adjustments record Stripe-initiated credits or debits. Received Credits and Debits identify funds sent into or debited from a Financial Account. Transactions describe changes to its balance over time. Transaction Entries describe individual movements across states within a Transaction (changelog raw lines 15, 21–24).
- The REST operation rows list Cancel, Create, List and Retrieve for both Outbound Payments and Outbound Transfers. Outbound Payment Quotes list Create and Retrieve. Payout Methods list Archive, List, Retrieve and Unarchive. Financial Address test helpers separately list `credit` and `generate_microdeposits` (changelog raw lines 36–48).

- [[source-stripe-api-changelog#January 2026 preview card Payout Method fingerprint]] — January 2026 preview card fingerprint readback on Payout Method Retrieve.

- The REST event inventory lists Posted, Returned and Failed event classes for both Outbound Payment and Outbound Transfer, among other additions. The REST error inventory includes `feature_not_enabled`, `insufficient_funds`, `not_cancelable` and `recipient_not_notifiable`. These tables give no event order or per-operation error mapping. The .NET SDK table also names Core Account, Account Link and Account Person event classes absent from the REST event row. SDK binding names and beta upgrade instructions have their own scope (changelog raw lines 50–56, 58–254 and 269–344).

For separately dated operation evidence, see [[stripe-money-management-v2#Outbound Payments|Money Management v2 operation routes]], [[source-stripe-api-v2-money-management-outbound-payments-create|Outbound Payment Create]] and [[source-stripe-api-v2-core-account-links-create|Core Account Link Create]]. The April note gives no current account access, destination coverage, timing or settlement outcome.

- [[source-stripe-api-changelog#December 2025 Money Management v2 cross-border payout preview]] — December 2025 preview expansion for 13 recipient countries and its separate operation scope.

- [[source-stripe-api-v2-core-accounts-object#January 2026 preview cross-border payout country expansion]] — January 2026 preview expansion for 15 recipient countries and its Accounts v2 recipient scope.

- [[source-stripe-api-v2-core-events-event-types#July 2025 preview Global Payouts payout method update event]] — 2025-07-30.preview reference. Dated payout-method thin event and trigger scope.

- [[source-stripe-api-v2-core-accounts-object#April 2026 preview Global Payouts recipient expansion]] — 2026-04-22.preview reference. Dated recipient expansion and Japan bank-account enum compatibility.

### September 2026 preview Global Payouts estimated network fee details

The September 30, 2026 preview adds `network_fee` to `estimated_fees[].type` on the returned v2 Outbound Payment Quote. Update readers to accept the new value. For a `network_fee` item, the optional `estimated_fees[].network_fee_details` object identifies the network and any network-specific options. Stripe gives `ach`, `swift`, `sepa` and `rtp` as examples (changelog raw lines 9–25).

The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.preview` (raw lines 87–94). The note leaves the complete network enum, options schema, and when optional details are omitted unspecified. The fee is a quote estimate. The capture gives no final charge or settlement outcome. See [[stripe-money-management-v2#Outbound Payments|Outbound Payments]] and the [separate payment-network selection guide](https://docs.stripe.com/global-payouts/send-money.md#select-a-payment-network).

- [[source-stripe-global-payouts-supplemental-pricing-information#November 2026 Global Payouts pricing mechanics]] — Dated payout fee, conversion and pricing applicability mechanics.

### June 2025 Money Management v2 preview migration

The June 30, 2025 Money Management changes use `2025-06-30.preview` despite the changelog’s Basil family URL. The direct REST header specifies that preview and the language-specific upgrade instructions list beta SDK releases. The note leaves account opening latency, exact error triggers, and later availability unspecified. (June raw lines 9–14 and 249–337.)

- **Financial Account.** A created account that is still opening can have `status=pending`. The response object gains `metadata` and loses `description`. (Lines 11–12, 27–28 and 35–43.)
- **Received Credit.** The `balance_transfer` object gains `from_account`, `outbound_payment`, and `outbound_transfer`. Its `type` expands from the literal `payout_v1` to `outbound_payment`, `outbound_transfer`, or `payout_v1`; the `payout_v1` field changes from a string to a nullable string. See [[source-stripe-api-v2-money-management-received-credits-object#Credited amount and originating flow|Received Credit object]] for the later capture. (Lines 13, 39 and 45–48.)

The changelog gives these error-code migrations for Create Outbound Transfer and [[source-stripe-api-v2-money-management-outbound-payments-create|Create Outbound Payment]] (June raw lines 14–29 and 50–60).

| Operation | Previous code | June preview code |
| --- | --- | --- |
| Outbound Transfer Create | `outbound_transfer_insufficient_funds` | `insufficient_funds` |
| Outbound Payment Create | `outbound_payment_insufficient_funds` | `insufficient_funds` |
| Outbound Payment Create | `outbound_payment_recipient_amount_limit_exceeded` | `recipient_amount_limit_exceeded` |
| Outbound Payment Create | `outbound_payment_recipient_count_limit_exceeded` | `recipient_count_limit_exceeded` |
| Outbound Payment Create | `outbound_payment_recipient_email_does_not_exist` | `recipient_email_does_not_exist` |
| Outbound Payment Create | `outbound_payment_recipient_feature_not_active` | `recipient_feature_not_active` |

The REST `Error.code` rows separately add `storer_capability_missing` and `storer_capability_not_active`, with no per-operation mapping there. See [[stripe-money-management-v2#Overview|Money Management v2]] for the product and API family routes.

- [[source-stripe-api-payouts-create#June 2026 preview Financial Account capability error codes]] — 2026-06-24.preview reference. Dated Financial Account capability errors on named payment operations.

### July 2025 Money Management v2 financial address requirement preview

In `2025-07-30.preview`, Money Management v2 Outbound Payments and Outbound Transfers return HTTP 400 `financial_address_creation_required` when an active FinancialAddress is required and missing. Stripe says this replaces silent failure in that case and ties the active-address requirement to wire-transfer funds traceability in some markets. Its remediation is to create a new FinancialAddress. The capture supplies no list of affected markets, activation timing, or guarantee of a successful retry. The direct REST upgrade used `Stripe-Version: 2025-07-30.preview`. (July raw lines 7–23.)

For navigation, see the Create row in the [[source-stripe-api-v2-money-management-financial-addresses#Financial Address endpoint map|Financial Address endpoint map]] and [[source-stripe-api-v2-money-management-outbound-payments-create|v2 Outbound Payment Create]]. The [[source-stripe-api-v2-money-management-financial-addresses-credit#Simulate a Sandbox credit|Financial Address credit simulation]] is a separate Sandbox test helper. [[source-stripe-api-treasury-outbound-transfers#Treasury v1 routes|Treasury v1 Outbound Transfers]] has its own API routes.

- [[raw/stripe-changelog-clover-2025-09-30-outbound-setup-intents-2026-11-07]] — 2025-09-30.preview reference. Dated preview Outbound SetupIntents for payment credential setup.

### October 2025 preview Outbound Setup Intent crypto wallet errors

For Money Management v2 Outbound Setup Intent Create with the `crypto_wallet` payout method, the October 29, 2025 changelog replaces a generic HTTP 500 for the listed failures with HTTP 400 and a specific code. The direct REST upgrade pins `Stripe-Version: 2025-10-29.preview`.

| Error code | Documented condition | REST table grouping |
| --- | --- | --- |
| `blocked_payout_method_crypto_wallet` | Suspicious activity prevents use of the wallet. | `blocked_by_stripe` |
| `unsupported_payout_method_crypto_wallet` | Stripe cannot support the type of wallet. | `blocked_by_stripe` |
| `limit_payout_method_crypto_wallet` | The workspace exceeds its crypto-wallet count limit. | `quota_exceeded` |

The REST table’s final column is unlabeled and links to the Outbound Setup Intent object. Its groupings do not identify a response payload property. The prose scopes the failures to Create. Python, Node.js and Go list corresponding SDK error types. The changelog gives no numeric wallet limit or retry rule. See [[stripe-money-management-v2#Outbound Payments|Money Management v2]] for the nearby, separate outbound routes. (October changelog raw lines 9–26, 28–63 and 67–74.)

### December 2025 Money Management v2 cross-border payout preview

The December 15, 2025 preview adds bank-account destination support for recipients in 13 countries using Global Payouts and Accounts v2. The release directs integrations to Outbound Setup Intents for creating bank accounts and to [[source-stripe-api-v2-money-management-outbound-payments-create#Required request objects and destination defaults|Outbound Payments]] for sending payouts to recipients. The bank accounts can serve as a recipient default. The REST table adds these type values on the read-only Account `configuration.recipient.default_outbound_destination.type`. It gives no direct write parameter for setting that field. (December changelog lines 9–35.)

| Recipient country | Added destination type |
| --- | --- |
| Albania | `al_bank_account` |
| Algeria | `dz_bank_account` |
| Armenia | `am_bank_account` |
| Botswana | `bw_bank_account` |
| Brunei | `bn_bank_account` |
| Guyana | `gy_bank_account` |
| Jamaica | `jm_bank_account` |
| Jordan | `jo_bank_account` |
| Kuwait | `kw_bank_account` |
| Morocco | `ma_bank_account` |
| Oman | `om_bank_account` |
| Sri Lanka | `lk_bank_account` |
| Tanzania | `tz_bank_account` |

Python, PHP, Node.js and Go list the enum additions. Ruby, Java and .NET are marked unaffected in their change tables. The direct REST upgrade uses `Stripe-Version: 2025-12-15.preview`. This release lists recipient markets and gives no originating-market corridor, payout currency, timing, fees or observed payout. See [[source-stripe-api-v2-core-accounts-object#Identity, configurations, and access|Account object]], [[stripe-money-management-v2#Outbound Payments|Money Management v2 outbound payments]], and [[stripe-index#Stripe API changelog navigation|Stripe API changelog navigation]]. (Lines 31–82.)

### December 2025 preview Payout Method errors

The December 15, 2025 preview replaces type-specific Payout Method action codes with `payout_method_cannot_be_updated`, `payout_method_cannot_be_archived`, and `payout_method_cannot_be_unarchived`. It separately adds the `controlled_by_alternate_resource` error type for modifications to resources controlled by another API resource. Stripe directs integrations to update error-code matching and to handle the new type where they branch by type. The changelog gives no old-to-new code map, HTTP status, controlling resource inventory, or evidence that each action code pairs with the new type. (December changelog lines 9–23.)

The REST change row lists `controlled_by_alternate_resource` with a blank Codes cell. Ruby, Python, Node.js and Go name `ControlledByAlternateResourceError`. PHP, Java and .NET name `ControlledByAlternateResourceException`. The direct REST upgrade uses `Stripe-Version: 2025-12-15.preview`. See [[stripe-money-management-v2#Outbound Payments|Money Management v2 Outbound Payments]] for Payout Method and setup context and [[stripe-index#Stripe API changelog navigation|Stripe API changelog navigation]]. The cross-border and event notes are separate release routes. (Lines 27–84 and 165–168.)

### August 2026 preview Payout Method disable and re-enable

The August 26, 2026 preview adds Disable for v2 Payout Methods to prevent their use in outbound money movement. The REST table adds `disabled` to `usage_status.payments` and `usage_status.transfers` on the object and to both matching List filters. Stripe describes the status as non-terminal and says to create a new Outbound Setup Intent to re-enable the payout method. (Changelog raw lines 9–29.)

The REST code table adds `default_payout_method_cannot_be_disabled` under `cannot_proceed`. This is separate from [[source-stripe-api-v2-core-accounts-update#August 2026 preview Accounts v2 default payout methods|Accounts v2 default payout assignment]] and the `restricted` property below. Direct REST uses `Stripe-Version: 2026-08-26.preview`. The capture gives no exact request path or body, HTTP status, in-flight payout handling, or re-enable conditions. See [[stripe-money-management-v2#Outbound Payments|Money Management v2 Outbound Payments]]. (Changelog raw lines 17–33 and 109–120.)

### March 2026 preview Payout Method restricted property

The March 25, 2026 preview changelog adds the Boolean `restricted` property to `V2.MoneyManagement.PayoutMethod`. A value of `true` means restrictions prevent using that payout method for payouts, even if it is correctly set up. Stripe gives denylisting as an example. The REST and SDK tables list the field on the object.

The direct REST upgrade uses `Stripe-Version: 2026-03-25.preview`. The release leaves eligibility when `restricted` is `false`, reason categories, update or remediation steps, transition events, and attempted-payout errors unspecified. See [[stripe-money-management-v2#Outbound Payments|Money Management v2 Outbound Payments]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

### August 2026 preview Payout Method and Vault bank credentials

The August 26, 2026 Global Payouts preview replaces `bank_account.enabled_delivery_options` with `bank_account.enabled_delivery_schemes` on `V2.MoneyManagement.PayoutMethod`. Update code that reads the field. The old field is removed, and Stripe warns that unchanged code can miss expected data or encounter errors (changelog raw lines 9–18 and 24–30).

Separately, `V2.Core.Vault.UsBankAccount` and `V2.Core.Vault.GbBankAccount` gain the optional-to-consume Boolean `restricted` readback. It indicates whether restrictions affect use of a correctly configured bank account for money movement, including receipt of Stripe payouts. This additive Vault field is separate from the [[#March 2026 preview Payout Method restricted property|March Payout Method object flag]]. The note gives no scheme list, exact error codes, restriction reasons, remediation steps, or payout outcome guarantee (raw lines 9–30). The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-08-26.preview` (raw line 94).

See [[stripe-money-management-v2#Outbound Payments|Money Management v2 Outbound Payments]] and the separately dated [[#October 2025 preview Core Vault bank account listing|Core Vault List operations]].

### September 2026 preview Payout Method usage eligibility and Vault errors

The September 30, 2026 preview moves `archived` to the top level of Payout Method and removes it from the `bank_account` and `card` response branches. It adds `ineligible` to `usage_status.payments` and `usage_status.transfers` and both corresponding List filters. Stripe says an archived or restricted Payout Method is ineligible (changelog raw lines 9–13 and 37–46).

For GB bank-account Payout Methods, Confirmation of Payee no longer gates payment eligibility in `2026-09-30.preview` and later. For the Confirmation of Payee path described, `usage_status.payments` becomes `eligible` instead of `requires_action`, `confirmation_of_payee` no longer appears as a next action, and the Outbound Setup Intent resolves to `succeeded` instead of `requires_action`. The Confirmation of Payee change leaves `usage_status.transfers` unchanged. Confirmation of Payee can still be required to receive payouts, and the general archived-or-restricted ineligibility rule also applies (raw lines 11 and 19–27).

| Vault scope | Error code or type changes listed |
| --- | --- |
| US bank accounts | `unsupported_us_bank` is listed under `blocked_by_stripe`. The REST row separately lists `verification_attempt_failed`, `verification_expired`, `verification_not_initiated` and `invalid_vaulted_credential`, with corresponding SDK error or exception names. |
| GB bank accounts | `blocked_gb_bank_account` and `unsupported_gb_bank` are listed under `blocked_by_stripe`, `gb_bank_account_cannot_be_archived` under `controlled_by_alternate_resource`, and `limit_gb_bank_account` under `quota_exceeded`. |

The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.preview` (raw lines 15–17, 48–54 and 167–174). The note gives no exact HTTP statuses, wider transfer or verification rule, or observed money movement. See [[stripe-money-management-v2#Outbound Payments|Outbound Payments]] and [[#August 2026 preview Payout Method and Vault bank credentials|the separate August credential changes]].

### January 2026 Money Management v2 external credential references preview

The January 28, 2026 preview adds the read-only `alternative_reference` property on `V2.Core.Vault.GbBankAccount`, `V2.Core.Vault.UsBankAccount` and `V2.MoneyManagement.PayoutMethod`. Stripe says it populates automatically for credentials originating from External Accounts. Its example `{type: "external_account", id: "ba_123"}` identifies the originating External Account. Use the reference to trace credentials from a Payout Method. The prose mentions updating credentials as needed and provides no write operation for this field, credential-update or synchronization contract, or rule for other origins. `GbBankAccount` is the resource name given by the note. (January changelog lines 9–19 and 23–27.)

REST and seven SDK change tables list all three resources. The direct REST upgrade uses `Stripe-Version: 2026-01-28.preview`. See [[stripe-money-management-v2#Outbound Payments|Money Management v2 Outbound Payments]], [[source-stripe-api-external-account-bank-accounts-update|the separate External Bank Account Update reference]], and [[stripe-index#Stripe API changelog navigation|Stripe API changelog navigation]]. (Lines 23–80.)

### January 2026 preview card Payout Method fingerprint

The January 28, 2026 preview adds `card.fingerprint` to the Money Management v2 Payout Method. Stripe says [Payout Method Retrieve](https://docs.stripe.com/api/v2/money-management/payout-methods/retrieve.md?api-version=2026-01-28.preview#v2_retrieve_payout_methods-response-card-fingerprint) can expose this merchant-scoped identifier. The fingerprint stays consistent across multiple payout methods that use the same physical card. Stripe describes tracking, deduplication and fraud prevention as possible uses. The note gives no cross-merchant match guarantee, continuity for a reissued or tokenized card, List or event projection, write input or observed deduplication outcome. (January changelog lines 9–21.)

The REST row and seven SDK tables place the addition on `PayoutMethod.card`. The direct REST upgrade uses `Stripe-Version: 2026-01-28.preview`. For navigation see [[stripe-money-management-v2#Overview|Money Management v2 overview]] and [[source-stripe-api-v2-core-events-event-types#December 2025 preview Payout Method created event|the separately dated Payout Method created event]]. The January scope is a card payout credential, with no comparison with payment-side fingerprints or legacy Card resources. (Lines 17–74.)

### February 2026 preview Payout Method bank account identification

The February 25, 2026 preview adds `bank_account.swift_code` and `bank_account.branch_number` to Money Management v2 Payout Method retrieval. `swift_code` contains the bank’s SWIFT or BIC code, and `branch_number` contains the branch identifier. Each returns null when its value is unavailable or inapplicable to the bank account (changelog raw lines 9–13).

The REST table places the fields on `V2.MoneyManagement.PayoutMethod.bank_account`. The direct upgrade uses `Stripe-Version: 2026-02-25.preview`. The note establishes retrieval and leaves write inputs and coverage by bank and country open. See [[stripe-money-management-v2#Outbound Payments|Money Management v2 outbound routes]] (changelog raw lines 17–21 and 67–74).

### January 2026 preview Outbound Setup Intent errors

The January 28, 2026 Clover changelog documents a breaking change for Money Management v2 Outbound Setup Intent error-code checks. It pins REST to `Stripe-Version: 2026-01-28.preview` and says error messages and underlying reasons stay the same. Its replacement prose gives the following mappings.

| Previous credential-specific codes | Replacement in prose |
| --- | --- |
| `blocked_payout_method_bank_account`, `blocked_payout_method_card`, `blocked_payout_method_crypto_wallet` | `blocked_payout_method` |
| `unsupported_payout_method_bank_account`, `unsupported_payout_method_card` | `unsupported_payout_method` |
| `invalid_payout_method_bank_account`, `invalid_payout_method_card`, `invalid_payout_method_crypto_wallet` | `invalid_payout_method` |
| `limit_payout_method_bank_account`, `limit_payout_method_card`, `limit_payout_method_crypto_wallet` | `limit_payout_method` |

> [!warning] Contradiction
> The replacement prose says the invalid variants now return `invalid_payout_method` (raw line 13). The REST table instead lists `invalid_payout_method_data` in the Codes column and `invalid_payout_method` in the last column (raw line 33). Python, Node.js and Go also list `invalid_payout_method_data` with `InvalidPayoutMethodError`. These descriptions leave the actual returned invalid code unresolved.

The REST table groups the blocked and unsupported codes under `blocked_by_stripe` and the limit code under `quota_exceeded`. Ruby, PHP, Java and .NET are marked unaffected at the SDK binding level. See [[stripe-money-management-v2#Outbound Payments|Money Management v2 outbound routes]] and [[source-stripe-api-errors#Declines and diagnostic fields|API error diagnostics]].

### February 2026 preview Money Management Transaction flow nullability

The February 25, 2026 preview makes Money Management v2 `Transaction.flow` nullable. When no other API object represents the money movement, `flow` returns `null`. Earlier versions returned `flow.type=other` in that case. Represented movements such as Outbound Payments continue to populate `flow`. Integrations that assume an object must handle null (changelog raw lines 9–19).

The REST table changes `Transaction.flow` and `TransactionEntry.transaction_details.flow` from required to optional. The prose explicitly describes the null behavior for Transaction and leaves the exact Entry response form open. Ruby, Python, PHP and Node.js list binding changes. Java, Go and .NET are marked unaffected. The direct REST upgrade uses `Stripe-Version: 2026-02-25.preview`. See [[stripe-money-management-v2#Overview|Money Management v2]] for the separate v2 resource context (changelog raw lines 23–74).

### March 2026 preview Transaction context

The March 25, 2026 preview adds two optional readback fields to the [[stripe-money-management-v2#Outbound Payments|Money Management v2]] [Transaction object](https://docs.stripe.com/api/v2/money-management/transactions/object.md?api-version=2026-03-25.preview). The `description` string typically comes from the referenced flow’s description. The `counterparty` object contains `name` for the other party, with the recipient of an Outbound Payment as the example. Stripe says existing integrations need no code changes unless they want to use the fields (changelog raw lines 9–16).

The REST row lists the fields on `V2.MoneyManagement.Transaction`. The direct upgrade specifies `Stripe-Version: 2026-03-25.preview`. The release leaves exact null and omission behavior unspecified. The recipient-name example gives display context without establishing a unique identity or payout outcome (changelog raw lines 20–24 and 70–77).

### September 2026 preview Adjustment flow and Money Management date filters

The September 30, 2026 preview makes Money Management v2 Adjustment `adjusted_flow.type` an open enum. Readers must accept arbitrary string values. This change is specific to the Adjustment response field (changelog raw lines 9–21).

Use `created[lt]`, `created[lte]`, `created[gt]` or `created[gte]` in place of the corresponding `created_*` filters. The changelog removes the equality filter. Its REST and SDK tables specify List for Adjustments, Transactions and Transaction Entries, remove the four flat comparison keys, and change `created` from a `DateTime` to an object. The prose names Retrieve as well. The tables give no concrete Retrieve input, leaving its contract unresolved. The server-validation prose names Adjustments and Transactions and gives `invalid_filters` as an example, with no corresponding Transaction Entry error behavior or exact error body (raw lines 17–43 and 45–113).

The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.preview` (raw lines 117–124). See [[stripe-money-management-v2#March 2026 preview Transaction context|Money Management v2 Transaction context]].

### March 2026 preview Money Management v2 multicurrency credentials

The March 25, 2026 preview lets v2 Payout Method credentials support foreign-currency payouts, including as an alternative to External Bank Accounts or External Account Cards for connected-account payouts. Creating a credential requires an explicit `currency`. The request fails if it omits that input. Set it at the top level for US or GB Vault Bank Account Create, or under `payout_method_data.bank_account` or `payout_method_data.card` for Outbound Setup Intent Create. The REST table also lists these branches on Outbound Setup Intent Update, while the stated requirement applies to credential creation.

For GB Bank Account Create, GBP uses both `sort_code` and `account_number`. For a non-GBP currency supply `iban` alone for these credentials. The one-element `supported_currencies` array reflects the chosen currency. Create a separate payout credential object for each currency. The prose describes top-level Vault account readback and nested bank or card hashes for Payout Methods and Outbound Setup Intents. The REST row lists the two Vault account objects and the Payout Method card branch. It lists `currencies` for the bank account spec at `countries.value.fields[]`, while the prose describes the broader `countries` hash. The separate `invalid_payment_method` enum row adds `currency` and leaves the omitted-currency error payload unspecified.

The named Outbound Payments, Outbound Transfers, and Inbound Transfers flows only accept Payout Methods set up in local currency. The release leaves the full currency and corridor matrix unspecified. The direct REST upgrade uses `Stripe-Version: 2026-03-25.preview`. See [[stripe-money-management-v2#Outbound Payments|Money Management v2 Outbound Payments]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

### April 2026 preview Money Management transaction categories

The April 22, 2026 Dahlia preview lists the same enum changes on Money Management v2 `Transaction.category` and `TransactionEntry.transaction_details.category`. It replaces `return` with five flow-specific values: `outbound_payment_reversal`, `outbound_transfer_reversal`, `inbound_transfer_reversal`, `received_credit_reversal`, and `received_debit_reversal`. It separately adds `stripe_fee_tax` for taxes charged on Stripe fees. The impact section says `return` stops appearing on new transactions after upgrade. It gives no historical reclassification rule or List request filter contract.

The REST upgrade uses `Stripe-Version: 2026-04-22.preview`. Python, PHP, Node.js, and Go list the enum changes, while Ruby, Java, and .NET are marked unaffected at the SDK level. The breaking-change paragraph links `category` to the v1 Balance Transaction reference. The REST table and its resource fragments identify the two v2 fields and establish the scope of this change.

See [[stripe-money-management-v2#Overview|Money Management v2 overview]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

### June 2026 preview Received Debit inactive capability

The June 24, 2026 preview adds `capability_inactive` to Money Management v2 `ReceivedDebit.status_details.failed.reason`. Stripe says a debit that fails because its associated capability is inactive now returns this value where it previously reported a generic failure reason. Integrations that branch on this returned enum need to handle the separate value. The REST table lists the object field and direct REST upgrade uses `Stripe-Version: 2026-06-24.preview` (changelog raw lines 9–25 and 65–72).

Python, PHP, Node.js and Go list the enum addition. Ruby, Java and .NET are marked unaffected at the SDK level. The notice gives no capability identifier, HTTP error, recovery, retry or event contract. See [[stripe-money-management-v2#Events and states|Money Management v2 states]] and [[source-stripe-api-treasury-received-debits-object#Approved and declined ReceivedDebits|the separate Treasury v1 ReceivedDebit reference]] (changelog raw lines 27–61).

### June 2026 preview outbound internal review

The June 24, 2026 preview documents internal review for Money Management v2 OutboundPayment and OutboundTransfer. While a payment or transfer is on hold, the object remains in `processing`; its `status_details.processing` gives `under_review` as a reason. The changelog's event links name `v2.money_management.outbound_payment.under_review` and `v2.money_management.outbound_transfer.under_review`. The hold for internal review is the stated trigger for the event on each resource (changelog raw lines 9–21).

After review, a failed payment or transfer can report `fx_rate_drift_exceeded_after_review` or `review_rejected` in `status_details.failed.reason`. The REST table adds the processing branch, both failure enum values and the event classes for both resources. All seven SDK tables list processing and the event classes. Python, PHP, Node.js and Go also list both failure enum values. Direct REST upgrade uses `Stripe-Version: 2026-06-24.preview` (changelog raw lines 25–131 and 135–142).

The note leaves hold length, event payload and delivery guarantees, review release, retries and funds outcomes unspecified. See [[stripe-money-management-v2#Events and states|Money Management v2 event and state routes]] and [[source-stripe-api-v2-money-management-outbound-payments-object#Arrival, verification and status fields|Outbound Payment object status fields]].

- [[source-stripe-global-payouts-manage-payouts#November 2026 managing Stripe Global Payouts]] — Payout state, risk review, conditional reversal and reporting operations.

### July 2026 preview Received Debit bank transfer credential compatibility

The July 29, 2026 preview changes `bank_transfer.us_bank_account` from required to optional on the Money Management v2 ReceivedDebit response to allow other bank transfer types. Stripe says readers could encounter null for another payment method type and should check for the property before accessing it. The REST table states the optionality change. The exact omitted-versus-null representation and any newly supported transfer types remain unspecified (changelog raw lines 9–25).

Ruby, Python, PHP and Node.js list the binding change. Java, Go and .NET are marked unaffected. The direct REST upgrade uses `Stripe-Version: 2026-07-29.preview`. The note gives no request-side change, eligibility, rail coverage or transaction result. See [[stripe-money-management-v2#Received Debits|Money Management v2 Received Debits]] and [[source-stripe-api-treasury-received-debits-object#Approved and declined ReceivedDebits|the separate Treasury v1 ReceivedDebit reference]] (changelog raw lines 27–72).

### 2025-04-30.basil change notes

- [[source-stripe-api-accounts-object#April 2025 Basil Account business ownership designations]] — 2025-04-30.basil reference. Accounts v1 business-profile ownership designation fields.

- [[source-stripe-api-payment-methods-object#April 2025 Basil PaymentMethod billing tax ID]] — 2025-04-30.basil reference. Dated Pix billing tax ID requirement and prohibited-use validation.

- [[source-stripe-billing-customer-tax-ids#April 2025 Basil tax ID enum additions]] — 2025-04-30.basil reference. Ten dated Tax ID enum additions and the separate eleven-country prose discrepancy.

- [[source-stripe-api-persons-object#April 2025 Basil Person US CFPB data]] — 2025-04-30.basil reference. Dated Person demographic fields and v1 Person Token Create branch.

- [[raw/stripe-changelog-basil-2025-04-30-add-pix-to-payment-method-configuration-2026-11-07]] — 2025-04-30.basil reference. Basil Pix Configuration Create, Update and object option for dynamic payment methods.

- [[source-stripe-api-events-object#April 2025 Basil organization Connect event context]] — 2025-04-30.basil reference. v1 Event context, Connect account and organization webhook Stripe-Context scope.

- [[raw/stripe-changelog-basil-2025-04-30-additional-tax-registration-countries-2026-11-07]] — 2025-04-30.basil reference. Twelve Tax Registration Create and object country_options additions. See raw lines 15–34 for the exact dated list.

- [[source-stripe-affirm#April 2025 Basil Affirm on the Hosted Invoice Page]] — 2025-04-30.basil reference. Historical Affirm send_invoice support and later product-scope differences.

- [[raw/stripe-changelog-basil-2025-04-30-billie-capture-method-option-2026-11-07]] — 2025-04-30.basil reference. Billie-specific PaymentIntent capture_method scope.

- [[source-stripe-api-checkout-sessions-create#April 2025 Basil Checkout Link wallet option]] — 2025-04-30.basil reference. Checkout Session Create wallet_options for disabling Link on one Session.

- [[raw/stripe-changelog-basil-2025-04-30-cs-document-event-destination-ping-event-2026-11-07]] — 2025-04-30.basil reference. Event Destination ping test and published v2 event type.

- [[source-stripe-two-step-confirmation#April 2025 Basil ConfirmationToken card installments]] — 2025-04-30.basil reference. ConfirmationToken card installment readback and test-helper plan input.

- [[raw/stripe-changelog-basil-2025-04-30-refund-pending-reason-2026-11-07]] — 2025-04-30.basil reference. Refund pending_reason and three documented returned reasons.

- [[raw/stripe-changelog-basil-2025-04-30-us-cfpb-2026-11-07]] — 2025-04-30.basil reference. Dated business registration_date in Accounts v1 and Account Token Create.

### 2025-04-30.preview change notes

- [[source-stripe-api-v2-core-accounts#April 2025 Accounts v2 third-party tax preview]] — 2025-04-30.preview reference. Accounts v2 third-party tax preview announcement with narrow provider and operation scope.

- [[source-stripe-api-changelog#April 2025 Global Payouts preview launch]] — 2025-04-30.preview reference. Dated US and UK Global Payouts launch and Money Management v2 operation map.

- [[source-stripe-fx-quotes-api#April 2025 FX Quote API preview]] — 2025-04-30.preview reference. FX Quote preview rate durations, operations and payment or transfer linkage.

- [[raw/stripe-changelog-basil-2025-04-30-new-accounts-v2-events-2026-11-07]] — 2025-04-30.preview reference. Four Accounts v2 event additions, including v2.core.account[defaults].updated for defaults-hash integration changes.

- [[source-stripe-payment-line-items#April 2025 PaymentIntent line items preview]] — 2025-04-30.preview reference. Historical PaymentIntent line items resource, List route and request field coverage.

- [[source-stripe-api-v2-core-accounts-object#April 2025 preview Accounts v2 payouts capability]] — 2025-04-30.preview reference. Dated Accounts v2 payouts capability and distinct account configuration scope.

- [[source-stripe-pix#April 2025 Pix cross-border preview]] — 2025-04-30.preview reference. Historical US seller and Brazilian buyer Pix PaymentMethodConfiguration preview.

- [[source-stripe-billing-subscriptions-script-coupons#April 2025 preview script coupon configuration]] — 2025-04-30.preview reference. Preview Coupon Create and object script configuration and required nested fields.

- [[source-stripe-subscriptions-billing-mode#April 2025 flexible billing preview]] — 2025-04-30.preview reference. Preview flexible billing API surfaces, credit prorations and three anchor scenarios.

- [[source-stripe-billing-taxes-collect#April 2025 preview automatic tax providers]] — 2025-04-30.preview reference. Automatic tax app installation and provider response fields on Checkout Session, Invoice and Quote.

- [[source-stripe-api-v2-core-accounts-update#April 2025 preview Stripe Tax identity address validation]] — 2025-04-30.preview reference. Historical Accounts v2 Customer configuration validate_location and separately dated update restrictions.

### 2025-05-28.basil change notes

- [[raw/stripe-changelog-basil-2025-05-28-add-balance-type-to-balance-transactions-2026-11-07]] — 2025-05-28.basil reference. BalanceTransaction balance_type addition and separately documented later enum.

- [[raw/stripe-changelog-basil-2025-05-28-add-metadata-on-tax-calculation-line-item-2026-11-07]] — 2025-05-28.basil reference. Optional per-line Tax Calculation metadata on Create and object.

- [[raw/stripe-changelog-basil-2025-05-28-add-refund-and-dispute-prefunding-to-balances-2026-11-07]] — 2025-05-28.basil reference. Balance response refund and dispute prefunding field.

- [[raw/stripe-changelog-basil-2025-05-28-adds-pix-capability-for-us-sellers-2026-11-07]] — 2025-05-28.basil reference. Historical US Connect Pix capability request for Brazilian buyer coverage.

- [[raw/stripe-changelog-basil-2025-05-28-checkout-payment-method-remove-2026-11-07]] — 2025-05-28.basil reference. Checkout Session Create save-option payment_method_remove.

- [[raw/stripe-changelog-basil-2025-05-28-collect-inputs-2026-11-07]] — 2025-05-28.basil reference. Terminal Reader form inputs, action fields and device-free test helpers.

- [[source-stripe-api-account-sessions-object#May 2025 Basil Connect embedded disputes components]] — 2025-05-28.basil reference. Account Session Create and response scope for embedded disputes.

- [[source-stripe-api-identity-verification-reports-object#May 2025 Basil Identity document output fields]] — 2025-05-28.basil reference. Versioned document and session outputs with restricted-key and expansion scope.

- [[raw/stripe-changelog-basil-2025-05-28-korea-payment-method-configuration-2026-11-07]] — 2025-05-28.basil reference. Five South Korean PaymentMethodConfiguration Create, Update and object branches.

- [[source-stripe-naver-pay-set-up-future-payments#May 2025 Basil Naver Pay Checkout saving and buyer ID]] — 2025-05-28.basil reference. Checkout Naver Pay future-use option and required buyer ID on named response branches.

- [[source-stripe-api-invoices-object#May 2025 Basil attachment of invoice payments]] — 2025-05-28.basil reference. Invoice attach_payment, attached payment event and mixed Credit Note allocation.

- [[source-stripe-refunds#May 2025 Basil PayPal refund network decline code]] — 2025-05-28.basil reference. PayPal branch of Refund destination_details network_decline_code.

- [[source-stripe-usage-based-billing-thresholds-setup#May 2025 Basil billing thresholds restoration]] — 2025-05-28.basil reference. Billing threshold restoration and distinct legacy usage retirement.

- [[raw/stripe-changelog-basil-2025-05-28-satispay-capture-method-option-2026-11-07]] — 2025-05-28.basil reference. Satispay-specific PaymentIntent capture_method option and listed REST branches.

- [[source-stripe-wechat-pay#May 2025 Basil WeChat Pay SetupIntent support]] — 2025-05-28.basil reference. Off-session WeChat Pay SetupIntent schema additions with historical scope.

- [[raw/stripe-changelog-basil-2025-05-28-simulated-s700-device-type-2026-11-07]] — 2025-05-28.basil reference. Simulated S700 Reader device_type on List and object.

### 2025-05-28.preview change notes

- [[source-stripe-subscriptions-cancel#May 2025 preview flexible billing cancel date enums]] — 2025-05-28.preview reference. Flexible cancel_at period-end helpers and mixed-item scope.

- [[source-stripe-api-tax-associations-object#May 2025 preview Tax Association transaction attempts]] — 2025-05-28.preview reference. Preview Tax Association object replacement of status fields with tax_transaction_attempts.

- [[source-stripe-subscriptions-billing-mode#May 2025 preview flexible subscription migration]] — 2025-05-28.preview reference. Classic to flexible preview endpoint and historical billing_mode_details.updated_at response path.

- [[source-stripe-api-privacy-redaction-job-validation-error-object#May 2025 redaction validation error object preview]] — 2025-05-28.preview reference. Typed redaction validation error object and separately documented nullability.

- [[source-stripe-checkout-collect-taxes#May 2025 PaymentIntent tax linking preview migration]] — 2025-05-28.preview reference. Private-preview rename from async_workflows to hooks.

- [[source-stripe-terminal-additional-payment-methods#May 2025 Terminal WeChat Pay and Affirm preview]] — 2025-05-28.preview reference. Smart-reader WeChat Pay and Affirm preview with distinct Reader Confirm and Process configuration.

### 2025-06-30.basil change notes

- [[source-stripe-api-accounts-update#June 2025 Basil Accounts v1 proof of address]] — 2025-06-30.basil reference. Accounts v1 Create and Update proof_of_address input and physical presence scope.

- [[source-stripe-jp-installments#June 2025 Basil Japan installment plan types]] — 2025-06-30.basil reference. Japan installment bonus and revolving plans with dated API field scope.

- [[source-stripe-subscriptions-billing-mode#June 2025 Basil flexible billing launch and migration]] — 2025-06-30.basil reference. Flexible billing opt-in, classic default and one-way migration at launch.

- [[source-stripe-stablecoin-payments#June 2025 Basil crypto payment method API support]] — 2025-06-30.basil reference. Historical crypto payment method and Account capability with fiat Stripe-balance settlement.

- [[raw/stripe-changelog-basil-2025-06-30-financial-accounts-status-filter-2026-11-07]] — 2025-06-30.basil reference. Treasury v1 FinancialAccount List open and closed status filter.

- [[source-stripe-payouts#June 2025 Basil flexible payout schedules]] — 2025-06-30.basil reference. Accounts v1 monthly and weekly multiple payout day fields.

- [[raw/stripe-changelog-basil-2025-06-30-ideal-buut-support-2026-11-07]] — 2025-06-30.basil reference. iDEAL BUUT bank and readback-only BIC additions.

- [[source-stripe-api-identity-verification-sessions-create#June 2025 Basil Identity verification for related persons]] — 2025-06-30.basil reference. Connect onboarding VerificationSession related_person scope.

- [[source-stripe-klarna-set-up-future-payments#June 2025 Basil Klarna saved payments API scope]] — 2025-06-30.basil reference. Basil Klarna saving, subscriptions and on-demand API scope.

- [[source-stripe-api-terminal-readers-object#June 2025 Basil Terminal server-driven card payments]] — 2025-06-30.basil reference. Server-driven Reader collect and confirm actions and action_updated event scope.

- [[raw/stripe-changelog-basil-2025-06-30-visa-compliance-disputes-2026-11-07]] — 2025-06-30.basil reference. Visa compliance fee acknowledgment input and recorded status.

### 2025-06-30.preview change notes

- [[source-stripe-api-v2-core-accounts-object#June 2025 Accounts v2 proof of address preview]] — 2025-06-30.preview reference. Versioned Accounts v2 proof_of_address field and qualified endpoint links.

- [[raw/stripe-changelog-basil-2025-06-30-add-submission-method-to-disputes-evidence-details-2026-11-07]] — 2025-06-30.preview reference. Dispute evidence submission method response examples in the June preview.

- [[source-stripe-api-v2-core-accounts-update#June 2025 preview unsupported capability status]] — 2025-06-30.preview reference. Accounts v2 unsupported capability status and configuration reasons.

- [[source-stripe-subscriptions-billing-mode#June 2025 preview billing mode object migration]] — 2025-06-30.preview reference. Preview billing_mode string-to-object and timestamp migration and requiredness scope.

- [[source-stripe-api-changelog#June 2025 Money Management v2 preview migration]] — 2025-06-30.preview reference. Preview Financial Account, ReceivedCredit and outbound error changes.

- [[raw/stripe-changelog-basil-2025-06-30-klarna-saved-payment-methods-preview-2026-11-07]] — 2025-06-30.preview reference. Klarna saving and the Order Create and Update scope distinct from the named Basil release, with subscriptions and on_demand on Order inputs and setup_future_usage on listed Order inputs and readback.

### 2025-07-30.basil change notes

- [[raw/stripe-changelog-basil-2025-07-30-ad-hoc-prices-for-payment-links-2026-11-07]] — 2025-07-30.basil reference. Payment Link Create inline price_data and optional price selector.

- [[source-stripe-api-charges-object#July 2025 Basil Cash App Charge transaction ID]] — 2025-07-30.basil reference. Cash App-assigned identifier on the Charge cashapp method branch.

- [[raw/stripe-changelog-basil-2025-07-30-add-new-enum-to-payment-review-close-reason-2026-11-07]] — 2025-07-30.basil reference. Basil Review closure-reason prose, no-impact REST row and separate Go Reason change.

- [[source-stripe-subscriptions-schedules#July 2025 Basil schedule phase duration]] — 2025-07-30.basil reference. Time-based phase duration and iterations deprecation across Schedule and Invoice Preview inputs.

- [[raw/stripe-changelog-basil-2025-07-30-add-terminal-tipping-currency-aed-bgn-huf-chf-ron-2026-11-07]] — 2025-07-30.basil reference. Terminal tipping additions AED, BGN, HUF and RON. The URL also includes CHF, absent from the body and tables.

- [[raw/stripe-changelog-basil-2025-07-30-america-coyhaique-timezone-2026-11-07]] — 2025-07-30.basil reference. America/Coyhaique Report Run Create parameter addition.

- [[source-stripe-usage-based-billing-thresholds-setup#July 2025 Basil flexible-billing thresholds]] — 2025-07-30.basil reference. Dated thresholds support with flexible billing.

- [[source-stripe-subscriptions-cancel#July 2025 Basil flexible billing cancellation enums]] — 2025-07-30.basil reference. Dated cancellation enum rollout and scope for flexible billing.

- [[source-stripe-api-checkout-sessions-create#July 2025 Basil Checkout app-to-web origin context]] — 2025-07-30.basil reference. Historical Checkout origin context for app-to-web requests and Session readback.

- [[source-stripe-checkout-receipts#July 2025 Basil post-payment invoice rendering templates]] — 2025-07-30.basil reference. Checkout and Payment Link invoice rendering template selection.

- [[source-stripe-api-customer-portal-configurations-create#July 2025 Basil Portal quantity adjustment]] — 2025-07-30.basil reference. Dated customer portal quantity adjustment limits and exact API coverage.

- [[source-stripe-pix-accept-payment#July 2025 Basil Pix Checkout future-use restriction]] — 2025-07-30.basil reference. Dated Checkout Pix future-use restriction and separate save details guide.

- [[source-stripe-api-account-sessions-object#July 2025 Basil embedded Instant Payouts promotion]] — 2025-07-30.basil reference. Basil Instant Payouts promotion component and Account Session surface.

- [[raw/stripe-changelog-basil-2025-07-30-nz-bank-account-checkout-payment-links-2026-11-07]] — 2025-07-30.basil reference. Dated New Zealand BECS Debit Checkout and Payment Link product support.

- [[source-stripe-subscriptions-mixed-interval#July 2025 Basil mixed interval subscriptions]] — 2025-07-30.basil reference. Dated mixed-interval subscription support and item-level periods.

### 2025-07-30.preview change notes

- [[source-stripe-api-changelog#July 2025 Money Management v2 financial address requirement preview]] — 2025-07-30.preview reference. Outbound payment and transfer financial_address_creation_required error and remediation scope.

- [[source-stripe-radar-reviews#July 2025 Radar Review closure reasons preview discrepancy]] — 2025-07-30.preview reference. Radar Review preview prose adds closure reasons while the change tables show removed fields.

- [[raw/stripe-changelog-basil-2025-07-30-adds-smart-disputes-2026-11-07]] — 2025-07-30.preview reference. Preview Dispute smart_disputes response availability field with a mismatched nested href.

- [[source-stripe-payouts#July 2025 preview Balance Settings settlement timing rename]] — 2025-07-30.preview reference. Accounts v2 preview settlement delay rename and separate payout authority.

- [[source-stripe-upi-autopay#July 2025 preview UPI mandates on Invoices and Subscriptions]] — 2025-07-30.preview reference. Preview UPI mandate options and readback on Invoices and Subscriptions.

- [[source-stripe-api-v2-core-account-links-create#July 2025 preview Connect Account Links]] — 2025-07-30.preview reference. Accounts v2 hosted onboarding and account update flows.

- [[raw/stripe-changelog-basil-2025-07-30-increase-payment-line-items-limit-to-200-2026-11-07]] — 2025-07-30.preview reference. Dated preview PaymentIntent line-item limit of 200.

- [[source-stripe-api-account-sessions-object#July 2025 preview embedded Instant Payouts promotion]] — 2025-07-30.preview reference. Dated Instant Payouts promotion component and Account Session permissions.

- [[raw/stripe-changelog-basil-2025-07-30-payment-line-items-increment-authorization-2026-11-07]] — 2025-07-30.preview reference. Preview incremental authorization inputs for amount_details and payment_details.

- [[raw/stripe-changelog-basil-2025-07-30-payment-line-items-multicapture-2026-11-07]] — 2025-07-30.preview reference. Dated preview PaymentIntent multicapture field support.

- [[source-stripe-api-v2-core-events-event-types#July 2025 preview Global Payouts payout method update event]] — 2025-07-30.preview reference. Dated payout-method thin event and trigger scope.

- [[source-stripe-payouts#July 2025 preview Balance Settings payout schedule]] — 2025-07-30.preview reference. Preview Balance Settings payout schedule customization, separate from June Accounts v1.

- [[raw/stripe-changelog-basil-2025-07-30-terminal-onboarding-links-2026-11-07]] — 2025-07-30.preview reference. Preview Create Terminal onboarding link API.

### 2025-08-27.basil change notes

- [[source-stripe-subscriptions-billing-mode#August 2025 Basil flexible billing third-party tax]] — 2025-08-27.basil reference. Dated third-party tax support for flexible billing and separate Accounts v2 preview.

- [[raw/stripe-changelog-basil-2025-08-27-add-payout-method-to-payouts-2026-11-07]] — 2025-08-27.basil reference. Dated Payout Create and object payout_method field for a v2 FinancialAccount.

- [[source-stripe-disputes-api#August 2025 Basil Dispute Preventions]] — 2025-08-27.basil reference. Dated dispute prevention case-type values and separately described statuses.

- [[source-stripe-subscriptions-schedules#August 2025 Basil schedule invoice item metadata and period]] — 2025-08-27.basil reference. Phase invoice-item metadata and service period inputs.

- [[source-stripe-paypay#August 2025 Basil PayPay Accounts v1 onboarding]] — 2025-08-27.basil reference. PayPay merchant settings and capability additions for Accounts v1.

- [[raw/stripe-changelog-basil-2025-08-27-alma-installments-2026-11-07]] — 2025-08-27.basil reference. Dated Alma installment selection and response scope.

- [[raw/stripe-changelog-basil-2025-08-27-card-present-payment-method-2026-11-07]] — 2025-08-27.basil reference. Historical card_present PaymentMethod input for the simulated reader.

- [[source-stripe-payment-intents#August 2025 Basil PaymentIntent payment method exclusions]] — 2025-08-27.basil reference. Dated PaymentIntent exclusions and separate Checkout coverage.

- [[raw/stripe-changelog-basil-2025-08-27-customer-portal-config-name-2026-11-07]] — 2025-08-27.basil reference. Dated internal-only Customer Portal configuration name.

- [[source-stripe-api-account-sessions-object#August 2025 Basil embedded Payout Details]] — 2025-08-27.basil reference. Dated Payout Details component and Account Session request and response surfaces.

- [[source-stripe-api-account-sessions-object#August 2025 Basil embedded Payout Details public preview]] — 2025-08-27.basil reference. Public-preview Payout Details component under the Basil API header.

- [[source-stripe-api-issuing-cards-create#August 2025 Basil Issuing virtual card expiration]] — 2025-08-27.basil reference. Dated optional virtual-card expiration request and response fields.

- [[source-stripe-terminal-testing#August 2025 Basil simulated reader CVC optionality]] — 2025-08-27.basil reference. Dated CVC optionality on the simulated reader test helper.

- [[source-stripe-pix#August 2025 Basil Pix IOF tax fields]] — 2025-08-27.basil reference. Dated Pix IOF tax field map by operation and resource.

- [[raw/stripe-changelog-basil-2025-08-27-terminal-android-apk-file-purpose-2026-11-07]] — 2025-08-27.basil reference. Dated terminal_android_apk File purpose on upload and readback.

- [[source-stripe-api-charges-object#August 2025 Basil Terminal PayNow Charge details]] — 2025-08-27.basil reference. Dated Terminal-specific PayNow Charge details and reader surface.

- [[raw/stripe-changelog-basil-2025-08-27-terminal-tipping-configuration-mxn-2026-11-07]] — 2025-08-27.basil reference. Historical MXN tipping configuration addition.

- [[source-stripe-api-charges-object#August 2025 Basil Charge payment-method transaction IDs]] — 2025-08-27.basil reference. Method-specific Charge transaction ID readback.

### 2025-08-27.preview change notes

- [[raw/stripe-changelog-basil-2025-08-27-accounts-v2-support-more-id-types-2026-11-07]] — 2025-08-27.preview reference. Dated Accounts v2 preview business and individual identity document types.

- [[source-stripe-payouts-minimum-balance#August 2025 preview Balance Settings payments wrapper]] — 2025-08-27.preview reference. Dated Balance Settings payments wrapper and operation scope.

- [[raw/stripe-changelog-basil-2025-08-27-billing-mode-default-flexible-2026-11-07]] — 2025-08-27.preview reference. Dated preview flexible-billing default and distinct later Clover rollout.

- [[source-stripe-api-treasury-financial-accounts#August 2025 preview Money Management FinancialAccount display name]] — 2025-08-27.preview reference. Preview FinancialAccount display name scoped to Money Management v2.

- [[source-stripe-api-mandates-object#August 2025 preview Mandates List and latest active mandate]] — 2025-08-27.preview reference. Dated Mandates List operation and latest active mandate lookup.

- [[raw/stripe-changelog-basil-2025-08-27-payment-line-items-overcapture-2026-11-07]] — 2025-08-27.preview reference. Dated preview PaymentIntent overcapture line-item support.

- [[source-stripe-payment-records#August 2025 preview Payment Records field migration]] — 2025-08-27.preview reference. Dated Payment Record and Payment Attempt Record field migration.

- [[raw/stripe-changelog-basil-2025-08-27-payout-payout-method-2026-11-07]] — 2025-08-27.preview reference. Dated preview Payout response field presence and distinct identifier population.

- [[source-stripe-subscriptions-schedules#August 2025 preview schedule iterations removal]] — 2025-08-27.preview reference. Dated preview replacement of schedule phase iterations by duration.

- [[raw/stripe-changelog-basil-2025-08-27-terminal-configurable-admin-menu-passcode-2026-11-07]] — 2025-08-27.preview reference. Dated Terminal admin menu passcode configuration preview.

- [[source-stripe-api-v2-core-accounts-update#August 2025 preview Accounts v2 configuration deactivation]] — 2025-08-27.preview reference. Configuration deactivation conditions and operation scope.

### 2025-09-30.clover change notes

- [[source-stripe-api-discounts-object#September 2025 Clover Discount source migration]] — 2025-09-30.clover reference. Discount source hash and coupon expansion migration.

- [[source-stripe-terminal-locations-and-zones#September 2025 Clover Terminal Location fields in Japan]] — 2025-09-30.clover reference. Dated Terminal Location address and display-name fields for Japan.

- [[source-stripe-payouts#September 2025 Clover Balance Settings launch]] — 2025-09-30.clover reference. Dated Balance Settings release alongside the July preview.

- [[source-stripe-subscriptions-schedules#September 2025 Clover schedule phase end computation]] — 2025-09-30.clover reference. Dated schedule phase end calculation for omitted end dates.

- [[source-stripe-subscriptions-billing-mode#September 2025 Clover flexible billing default]] — 2025-09-30.clover reference. Dated change to the default billing mode and affected creation scope.

- [[source-stripe-api-accounts-object#September 2025 Clover business type verification error]] — 2025-09-30.clover reference. Dated business type verification error and REST and SDK coverage.

- [[raw/stripe-changelog-clover-2025-09-30-chargeback-loss-reason-2026-11-07]] — 2025-09-30.clover reference. Dated Dispute.payment_method_details.klarna.chargeback_loss_reason_code for lost Klarna disputes.

- [[source-stripe-api-checkout-sessions-create#September 2025 Clover Checkout capture method overrides]] — 2025-09-30.clover reference. Per-method Checkout capture overrides and Session readback.

- [[raw/stripe-changelog-clover-2025-09-30-checkout-name-collection-2026-11-07]] — 2025-09-30.clover reference. Historical Checkout individual and business name collection.

- [[raw/stripe-changelog-clover-2025-09-30-checkout-sessions-branding-settings-2026-11-07]] — 2025-09-30.clover reference. Historical Checkout Session branding settings.

- [[raw/stripe-changelog-clover-2025-09-30-crypto-cash-value-2026-11-07]] — 2025-09-30.clover reference. The dated Charge payment_method_details.crypto.token_currency enum adds cash.

- [[raw/stripe-changelog-clover-2025-09-30-custom-bbpos-wisepad3-splash-screens-2026-11-07]] — 2025-09-30.clover reference. Historical BBPOS WisePad 3 custom splash-screen configuration.

- [[source-stripe-api-customers-create#September 2025 Clover Customer business and individual names]] — 2025-09-30.clover reference. Dated Customers v1 name fields and separate request and response paths.

- [[source-stripe-api-customer-portal-configurations-create#September 2025 Clover Portal trial update behavior]] — 2025-09-30.clover reference. Dated trial behavior for Portal subscription updates.

- [[raw/stripe-changelog-clover-2025-09-30-exclude-payment-methods-checkout-sessions-2026-11-07]] — 2025-09-30.clover reference. Excluded payment method types on Checkout Session Create and object and PaymentIntent Update and Confirm.

- [[source-stripe-api-accounts-object#September 2025 Clover risk review and legal hold requirements]] — 2025-09-30.clover reference. Dated Accounts v1 risk review and legal hold requirements.

- [[source-stripe-api-errors#September 2025 Clover Financial Connections payment method errors]] — 2025-09-30.clover reference. Dated PaymentMethod validation codes for Financial Connections.

- [[source-stripe-api-issuing-cards-object#September 2025 Clover Issuing Card second line]] — 2025-09-30.clover reference. Dated optional physical card second-line text and bundle requirement.

- [[source-stripe-subscriptions-billing-mode#September 2025 Clover itemized proration discounts]] — 2025-09-30.clover reference. Dated Billing Mode proration discount representation on invoice surfaces.

- [[raw/stripe-changelog-clover-2025-09-30-lpm-descriptive-decline-codes-2026-11-07]] — 2025-09-30.clover reference. Dated local-method outcome reason expansion and client compatibility.

- [[raw/stripe-changelog-clover-2025-09-30-mb-way-payments-2026-11-07]] — 2025-09-30.clover reference. Historical MB WAY payment support.

- [[source-stripe-subscriptions-coupons#September 2025 Clover promotion code coupon migration]] — 2025-09-30.clover reference. Dated Promotion Code coupon-to-promotion migration and exact API scope.

- [[source-stripe-payment-line-items#September 2025 Clover inline product unit labels]] — 2025-09-30.clover reference. Dated GA-family inline product unit label and exact REST paths.

- [[source-stripe-radar-reviews#September 2025 Clover Radar Review closure reason enum]] — 2025-09-30.clover reference. Dated Review.closed_reason additions and developer compatibility scope.

- [[source-stripe-adaptive-pricing#September 2025 Clover Checkout currency conversion removal]] — 2025-09-30.clover reference. Dated Checkout conversion removal and Adaptive Pricing reporting fields.

- [[source-stripe-subscriptions-schedules#September 2025 Clover schedule iterations removal]] — 2025-09-30.clover reference. Dated replacement of phase iterations by explicit duration.

- [[source-stripe-api-issuing-authorizations-object#September 2025 Clover Issuing authorization risk levels]] — 2025-09-30.clover reference. Dated Issuing risk readback and specific test-mode simulation fields.

- [[raw/stripe-changelog-clover-2025-09-30-stablecoin-payments-processing-status-2026-11-07]] — 2025-09-30.clover reference. Dated crypto PaymentIntent processing and cancellation exception.

- [[source-stripe-api-tax-settings-object#September 2025 Clover default Tax calculation provider]] — 2025-09-30.clover reference. Dated Tax Settings response field for the account-default calculation provider.

#### 2025-09-30.clover Stripe.js change notes

- [[source-stripe-web-elements-overview#September 2025 Clover Stripe.js Intent state validation]] — 2025-09-30.clover Stripe.js release. Dated browser client-secret validation before rendering Elements.

- [[source-stripe-save-during-payment-elements#September 2025 Clover Stripe.js saved payment method defaults]] — 2025-09-30.clover Stripe.js release. Dated Checkout Session save and redisplay triggers and explicit browser opt-out.

- [[source-stripe-how-checkout-works#September 2025 Clover Stripe.js regional card postal codes]] — 2025-09-30.clover Stripe.js release. Dated card postal collection changes in two integration paths.

- [[source-stripe-checkout-quickstart#September 2025 Clover Stripe.js Checkout redirect removal]] — 2025-09-30.clover Stripe.js release. Dated redirectToCheckout removal and hosted redirect routes.

- [[raw/stripe-changelog-clover-2025-09-30-stripe-js-developer-assistant-2026-11-07]] — 2025-09-30.clover Stripe.js release. Dated sandbox Elements with Intents testing assistant.

- [[source-stripe-payment-element#September 2025 Clover Stripe.js deprecated Element removal]] — 2025-09-30.clover Stripe.js release. Dated removal of legacy messaging and bank elements and replacement functions.

- [[raw/stripe-changelog-clover-2025-09-30-update-init-checkout-synchronous-2026-11-07]] — 2025-09-30.clover Stripe.js release. Dated synchronous initCheckout and loadActions migration.

### 2025-09-30.preview change notes

- [[source-stripe-paypay#September 2025 PayPay single-use preview]] — 2025-09-30.preview reference. Single-use PayPay for Japan-based businesses and dated API enum additions.

- [[source-stripe-products-prices#September 2025 preview inline product unit labels]] — 2025-09-30.preview reference. Preview inline product unit labels and the separate documented REST surface.

- [[source-stripe-api-checkout-sessions-update#September 2025 preview Checkout Session tax and invoice updates]] — 2025-09-30.preview reference. Dated Checkout Session updates to three tax and invoice settings.

- [[raw/stripe-changelog-clover-2025-09-30-dispute-submission-method-2026-11-07]] — 2025-09-30.preview reference. Dated Smart Disputes submission intent input and output fields.

- [[source-stripe-payouts-minimum-balance#September 2025 preview per-currency payout minimums]] — 2025-09-30.preview reference. Preview per-currency amounts retained after automatic payouts on connected accounts.

- [[source-stripe-api-v2-core-accounts-object#September 2025 preview Accounts v2 defaults profile migration]] — 2025-09-30.preview reference. Dated move of Accounts v2 business identity fields to the defaults profile.

- [[raw/stripe-changelog-clover-2025-09-30-outbound-setup-intents-2026-11-07]] — 2025-09-30.preview reference. Dated preview Outbound SetupIntents for payment credential setup.

- [[source-stripe-api-balance-balance-object#September 2025 preview Balance Settings payments optionality]] — 2025-09-30.preview reference. Dated omission of the payments field on Balance Settings Update.

- [[source-stripe-smart-disputes-setup#September 2025 preview Smart Disputes recommended evidence restructuring]] — 2025-09-30.preview reference. Dated Smart Disputes evidence response structure.

- [[raw/stripe-changelog-clover-2025-09-30-subscriptions-prebilling-2026-11-07]] — 2025-09-30.preview reference. Dated Subscription Items prebilling preview.

- [[source-stripe-billing-subscriptions-usage-based-analytics#September 2025 preview Meter Usage result fields]] — 2025-09-30.preview reference. Dated Meter Usage API result compatibility changes.

### 2025-10-29.clover change notes

- [[raw/stripe-changelog-clover-2025-10-29-automatic-tax-provider-2026-11-07]] — 2025-10-29.clover reference. Dated automatic tax provider fields following the separate April preview.

- [[source-stripe-api-events-types#October 2025 Clover Balance Settings update event]] — 2025-10-29.clover reference. Dated Balance Settings change event and separate endpoint configuration.

- [[source-stripe-usage-based-billing-credits-setup#October 2025 Clover Credit Grant optional category]] — 2025-10-29.clover reference. Credit Grant Create makes category optional and defaults an omitted category to paid.

- [[source-stripe-api-charges-object#October 2025 Clover Solana Charge network]] — 2025-10-29.clover reference. Dated Solana enum addition on the Charge crypto network field.

- [[raw/stripe-changelog-clover-2025-10-29-custom-payment-methods-2026-11-07]] — 2025-10-29.clover reference. Dated custom payment method creation and response schema and separate reporting route.

- [[source-stripe-api-customer-portal-configurations-create#October 2025 Clover Portal payment method configuration]] — 2025-10-29.clover reference. Dated Portal payment method configuration selection independent of Checkout setup.

- [[source-stripe-api-customer-sessions-create#October 2025 Clover mobile Customer Session components]] — 2025-10-29.clover reference. Dated mobile Payment Sheet and Payment Method Settings Sheet component and credential migration.

- [[raw/stripe-changelog-clover-2025-10-29-exclude-payment-methods-setup-intents-2026-11-07]] — 2025-10-29.clover reference. Dated SetupIntent payment method exclusion input and readback scope.

- [[raw/stripe-changelog-clover-2025-10-29-invoice-payment-attempt-required-event-2026-11-07]] — 2025-10-29.clover reference. Dated Invoice payment attempt required event in merchant-owned external processing.

- [[source-stripe-api-invoices-attach-payment#October 2025 Clover attaching Payment Records to invoices]] — 2025-10-29.clover reference. Dated Payment Record attachment and related Credit Note and InvoicePayment changes.

- [[raw/stripe-changelog-clover-2025-10-29-klarna-items-payment-intents-2026-11-07]] — 2025-10-29.clover reference. Dated Klarna line data on the named PaymentIntent paths.

- [[source-stripe-payment-line-items#October 2025 Clover Klarna line-item references]] — 2025-10-29.clover reference. Dated Klarna line-item reference and separate API surfaces.

- [[source-stripe-mb-way#October 2025 Clover MB WAY Checkout and Payment Links]] — 2025-10-29.clover reference. Dated MB WAY Checkout and Payment Link support and related availability context.

- [[raw/stripe-changelog-clover-2025-10-29-mb-way-payment-method-configuration-2026-11-07]] — 2025-10-29.clover reference. Dated MB WAY support in Payment Method Configuration.

- [[raw/stripe-changelog-clover-2025-10-29-payment-line-items-2026-11-07]] — 2025-10-29.clover reference. Dated PaymentIntent line items API availability and field coverage.

- [[raw/stripe-changelog-clover-2025-10-29-payment-links-name-collection-2026-11-07]] — 2025-10-29.clover reference. Dated individual and business name collection on Payment Links.

- [[raw/stripe-changelog-clover-2025-10-29-payment-records-2026-11-07]] — 2025-10-29.clover reference. Dated external payment reporting launch and separate record and attempt operations.

- [[source-stripe-api-accounts-object#October 2025 Clover Accounts v1 representative declaration]] — 2025-10-29.clover reference. Dated Accounts v1 representative declaration and exact REST scope.

- [[raw/stripe-changelog-clover-2025-10-29-stablecoin-payments-pmc-2026-11-07]] — 2025-10-29.clover reference. Dated crypto payment support in Payment Method Configuration.

- [[source-stripe-api-refunds-object#October 2025 Clover stablecoin refund reference details]] — 2025-10-29.clover reference. Dated stablecoin Refund reference details and separate outcome scope.

- [[raw/stripe-changelog-clover-2025-10-29-stripe-tax-taiwan-remote-support-2026-11-07]] — 2025-10-29.clover reference. Dated Taiwan remote-seller Stripe Tax registration support.

- [[raw/stripe-changelog-clover-2025-10-29-terminal-reader-last-seen-2026-11-07]] — 2025-10-29.clover reference. Dated Terminal Reader last report time.

- [[raw/stripe-changelog-clover-2025-10-29-terminal-tips-gip-2026-11-07]] — 2025-10-29.clover reference. Dated Terminal tipping configuration for GIP.

- [[source-stripe-twint-save-during-payment#October 2025 Clover TWINT Checkout reuse override]] — 2025-10-29.clover reference. Dated TWINT Checkout reuse option and separately scoped one-time flow.

- [[raw/stripe-changelog-clover-2025-10-29-upload-file-terms-of-service-2026-11-07]] — 2025-10-29.clover reference. Dated Files API purpose for terms-of-service uploads.

- [[raw/stripe-changelog-clover-2025-10-29-v2-events-api-filtering-2026-11-07]] — 2025-10-29.clover reference. Dated Events v2 List filtering inputs.

### 2025-10-29.preview change notes

- [[source-stripe-api-accounts-object#October 2025 preview Account verification data error]] — 2025-10-29.preview reference. Dated Accounts v1 verification-data error and source qualifiers.

- [[source-stripe-api-changelog#October 2025 preview Outbound Setup Intent crypto wallet errors]] — 2025-10-29.preview reference. Dated preview crypto wallet errors for Outbound Setup Intents.

- [[source-stripe-api-customer-sessions-create#October 2025 preview Customer Session Tax ID Element]] — 2025-10-29.preview reference. Dated Customer Session tax_id_element component request and readback.

- [[source-stripe-api-changelog#October 2025 preview Core Vault bank account listing]] — 2025-10-29.preview reference. Dated Core Vault bank account list operations and separate Connect and Financial Connections scope.

- [[source-stripe-api-changelog#October 2025 preview Core Vault US Bank Account microdeposits]] — 2025-10-29.preview reference. Dated Core Vault VerifyMicrodeposits and distinct verification scope.

- [[source-stripe-api-v2-core-accounts-update#October 2025 preview Stripe Tax payment method location]] — 2025-10-29.preview reference. Dated payment method location source for Accounts v2 Stripe Tax.

- [[raw/stripe-changelog-clover-2025-10-29-payment-records-updates-2026-11-07]] — 2025-10-29.preview reference. Dated Payment Records preview operation and readback updates.

- [[raw/stripe-changelog-clover-2025-10-29-return-closed-v2-accounts-2026-11-07]] — 2025-10-29.preview reference. Dated Accounts v2 close and list behavior for closed accounts.

- [[source-stripe-api-customers-object#October 2025 preview Customer tax location provider]] — 2025-10-29.preview reference. Dated Customer v1 tax location provider response field.

- [[source-stripe-api-treasury-financial-accounts#October 2025 preview Money Management Financial Account update]] — 2025-10-29.preview reference. Dated Money Management Financial Account Update and separate Treasury v1 scope.

- [[source-stripe-api-v2-core-accounts-object#October 2025 preview Accounts v2 representative attestation]] — 2025-10-29.preview reference. Dated representative attestation and exact Accounts v2 operation coverage.

#### October 2025 preview Core Vault bank account listing

The October 29, 2025 changelog adds List to the Money Movement Core Vault resources `V2.Core.Vault.UsBankAccount` and `V2.Core.Vault.GbBankAccount`. Its Impact prose documents filtering the US list by `verification.status`, with `unverified`, `verified`, `awaiting_verification`, and `verification_failed`. The prose links this field to the US Bank Account Archive response anchor. The REST List row links to the two objects and supplies no exact List path, pagination contract, or corresponding GB filter. (Changelog raw lines 9–21.)

The direct REST upgrade specifies `Stripe-Version: 2025-10-29.preview`. The SDK tables also list the two resource bindings, with PHP naming its method `all`. See [[#October 2025 preview Core Vault US Bank Account microdeposits|the separate Core Vault microdeposit change]] for verification operations. Core Vault listing has a separate scope from [[source-stripe-api-financial-connections-accounts|Financial Connections Accounts]]. (Changelog raw lines 23–74 and 155–157.)

- [[source-stripe-api-changelog#August 2026 preview Payout Method and Vault bank credentials]] — 2026-08-26.preview reference. Dated Payout Method and Core Vault bank account migration.

#### October 2025 preview Core Vault US Bank Account microdeposits

The October 29, 2025 preview exposes a previously Dashboard-only Core Vault US Bank Account microdeposit verification flow through the API. It adds `send_microdeposits` and `confirm_microdeposits` and returns `verification` on `V2.Core.Vault.UsBankAccount` to show needed actions, details, and progress. The prose supplies separate operation documentation links. The REST change rows name both operations and the object field but point to the object reference. No request body, exact REST operation path, verification state list, or deadline is documented here. The direct REST upgrade pins `Stripe-Version: 2025-10-29.preview`. (Changelog raw lines 9–25 and 99–106.)

In the October changelog, each SDK table lists both operations and the verification field on its Core Vault US Bank Account binding. Go and .NET use `SendMicrodeposits`, `ConfirmMicrodeposits`, and `Verification`. (Changelog raw lines 27–95.)

See [[#October 2025 preview Core Vault bank account listing|Core Vault bank account listing]] for the companion List change. The [[source-stripe-api-payment-intents-verify-microdeposits#Overview|PaymentIntent]] and [[source-stripe-api-setup-intents-verify-microdeposits#Overview|SetupIntent]] verification APIs concern different v1 resources.

### 2025-11-17.clover change notes

- [[source-stripe-payment-intents#November 2025 Clover card-present PaymentIntent capture options]] — 2025-11-17.clover reference. Dated card-present capture options and separate Interac history.

- [[source-stripe-customer-balance#November 2025 Clover Customer Balance Transaction creation filters]] — 2025-11-17.clover reference. Dated Customer Balance Transaction List created filters.

- [[source-stripe-api-financial-connections-sessions-object#November 2025 Clover Financial Connections client secret]] — 2025-11-17.clover reference. Hosted Session client_secret omission and the nullable response schema.

- [[source-stripe-api-issuing-authorizations-object#November 2025 Clover Issuing fraud risk assessments]] — 2025-11-17.clover reference. Dated Issuing authorization fraud risk assessment and separate risk-level schema.

- [[source-stripe-ideal-accept-payment#November 2025 Clover Finom iDEAL issuer]] — 2025-11-17.clover reference. Dated addition of the Finom issuer for iDEAL.

- [[source-stripe-ideal#November 2025 Clover iDEAL transaction ID]] — 2025-11-17.clover reference. Dated iDEAL transaction ID readback and operation matrix.

- [[raw/stripe-changelog-clover-2025-11-17-invoice-payments-list-created-2026-11-07]] — 2025-11-17.clover reference. Dated InvoicePayment List exact and range created filters.

- [[source-stripe-api-issuing-cards-object#November 2025 Clover Issuing fraud warnings]] — 2025-11-17.clover reference. Dated Issuing fraud warning fields and events.

- [[source-stripe-refunds#November 2025 Clover MB WAY and TWINT refund destination details]] — 2025-11-17.clover reference. Dated MB WAY and TWINT refund trace fields and distinct method support.

- [[source-stripe-checkout-collect-taxes#November 2025 Clover automatic PaymentIntent tax commitment]] — 2025-11-17.clover reference. Dated integrated tax commitment at PaymentIntent capture and Tax Association announcement.

- [[source-stripe-api-customer-portal-configurations-object#November 2025 Clover Portal payment method configuration]] — 2025-11-17.clover reference. Dated Portal configuration payment method field and separate session scope.

- [[raw/stripe-changelog-clover-2025-11-17-terminal-onboarding-links-2026-11-07]] — 2025-11-17.clover reference. Dated Clover Terminal onboarding link API and separate July preview.

- [[source-stripe-api-financial-connections-accounts-object#November 2025 Clover tokenized account number lifecycle]] — 2025-11-17.clover reference. Dated tokenized account number lifecycle and exact readback and event scopes.

### 2025-11-17.preview change notes

- [[source-stripe-api-v2-core-accounts-object#November 2025 preview Accounts v2 Storer euro capability]] — 2025-11-17.preview reference. Dated Accounts v2 Storer euro capability configuration and scope.

- [[source-stripe-api-v2-core-accounts-object#November 2025 preview Accounts v2 future requirements]] — 2025-11-17.preview reference. Dated future requirements and include-dependent access.

- [[source-stripe-api-v2-core-accounts-update#November 2025 preview Accounts v2 Konbini and Japanese descriptors]] — 2025-11-17.preview reference. Dated Konbini capability and Japanese descriptor operations.

- [[source-stripe-api-v2-core-accounts-object#November 2025 preview Accounts v2 requirements collection]] — 2025-11-17.preview reference. Dated requirements collection shape and account review scope.

- [[raw/stripe-changelog-clover-2025-11-17-accounts-v2-tokens-2026-11-07]] — 2025-11-17.preview reference. Dated Accounts v2 Account Token and Person Token preview.

- [[raw/stripe-changelog-clover-2025-11-17-argentine-id-types-2026-11-07]] — 2025-11-17.preview reference. Dated Accounts v2 preview identifier values for Argentina.

- [[source-stripe-api-v2-core-events-event-types#November 2025 preview event generation failure alert]] — 2025-11-17.preview reference. Dated event generation failure alert and independent delivery scope.

- [[source-stripe-industry-metadata#November 2025 preview industry fields for cards and Klarna]] — 2025-11-17.preview reference. Dated industry metadata request and response scope for cards and Klarna.

- [[source-stripe-billing-subscriptions-usage-based-analytics#November 2025 preview Meter Usage tenant and dimension filters]] — 2025-11-17.preview reference. Dated Meter Usage filter additions and exact preview and fixture scope.

- [[source-stripe-paypay#November 2025 preview PayPay Connect capability]] — 2025-11-17.preview reference. Dated PayPay Connect account capability request and separate method eligibility.

- [[source-stripe-api-v2-core-accounts-update#November 2025 preview stablecoin Financial Account terms]] — 2025-11-17.preview reference. Dated Accounts v2 attestation and Financial Account terms scope.

- [[source-stripe-api-tax-associations-object#November 2025 preview Tax Association transaction attempt presence]] — 2025-11-17.preview reference. Dated Tax Association response field presence independent of values and outcomes.

- [[source-stripe-api-v2-core-events-object#November 2025 preview thin event envelope changes]] — 2025-11-17.preview reference. Dated thin event envelope and reference changes.

- [[raw/stripe-changelog-clover-2025-11-17-v2-accounts-payment-methods-2026-11-07]] — 2025-11-17.preview reference. Dated Accounts v2 customer-account filter for PaymentMethod listing.

### 2025-12-15.clover change notes

- [[source-stripe-api-accounts-update#December 2025 Clover Accounts v1 digital attestation]] — 2025-12-15.clover reference. Dated digital attestation inputs and response scope for Accounts v1.

- [[source-stripe-api-v2-core-accounts#December 2025 Clover Accounts v2 Connect rollout]] — 2025-12-15.clover reference. Dated Accounts v2 Connect generally available rollout and historical configuration scope.

- [[raw/stripe-changelog-clover-2025-12-15-accounts-v2-v1-api-support-2026-11-07]] — 2025-12-15.clover reference. Dated Accounts v2 interoperability with selected v1 operations and the SetupIntent example.

- [[source-stripe-api-payment-record-object#December 2025 Clover Payment Record card details]] — 2025-12-15.clover reference. Dated Payment Record card details and separately scoped Payment Attempt Record.

- [[source-stripe-customer-balance#December 2025 Clover Customer Balance Transaction invoice filter]] — 2025-12-15.clover reference. Dated Customer Balance Transaction List invoice filter.

- [[source-stripe-api-customer-portal-configurations-create#December 2025 Clover Portal billing-cycle anchor]] — 2025-12-15.clover reference. Dated Customer Portal subscription update billing-cycle anchor field.

- [[source-stripe-api-invoiceitems-object#December 2025 Clover expandable invoice Price details]] — 2025-12-15.clover reference. Dated expandable nested Price in Invoice Item and Invoice Line Item readback.

- [[source-stripe-bank-debits#December 2025 Clover expected bank debit date fields]] — 2025-12-15.clover reference. Dated expected debit date readback for supported bank debits.

- [[raw/stripe-changelog-clover-2025-12-15-invoice-line-item-subtotal-2026-11-07]] — 2025-12-15.clover reference. Dated Invoice Line Item subtotal and amount distinction.

- [[raw/stripe-changelog-clover-2025-12-15-mollie-ideal-issuer-2026-11-07]] — 2025-12-15.clover reference. Dated Mollie issuer option for iDEAL.

- [[source-stripe-payto#December 2025 Clover PayTo API support]] — 2025-12-15.clover reference. Dated PayTo API support and separate off-session and Connect scope.

- [[raw/stripe-changelog-clover-2025-12-15-update-line-items-2026-11-07]] — 2025-12-15.clover reference. Dated Checkout Session line-item updates and separate dynamic guide.

### 2025-12-15.preview change notes

- [[raw/stripe-changelog-clover-2025-12-15-account-tokens-identity-optional-2026-11-07]] — 2025-12-15.preview reference. Dated preview optional Account Token Create identity.

- [[source-stripe-api-v2-core-accounts-object#December 2025 preview Accounts v2 capability requested field removal]] — 2025-12-15.preview reference. Dated capability response migration to status or non-null presence.

- [[source-stripe-api-v2-core-accounts-retrieve#December 2025 preview Accounts v2 included responsibilities]] — 2025-12-15.preview reference. Dated include-dependent Accounts v2 defaults and responsibilities readback.

- [[source-stripe-api-changelog#December 2025 Money Management v2 cross-border payout preview]] — 2025-12-15.preview reference. Dated recipient-country expansion and exact money movement resource scope.

- [[source-stripe-api-changelog#December 2025 preview Payout Method errors]] — 2025-12-15.preview reference. Dated preview Payout Method errors and exact routes.

- [[source-stripe-api-v2-core-events-event-types#December 2025 preview Payout Method created event]] — 2025-12-15.preview reference. Dated Payout Method created event and exact family scope.

- [[raw/stripe-changelog-clover-2025-12-15-reserves-retrieve-api-2026-11-07]] — 2025-12-15.preview reference. Dated preview Reserves Retrieve and separate product routes.

- [[source-stripe-api-v2-money-management-received-credits-object#December 2025 preview connected-account Transfer reconciliation]] — 2025-12-15.preview reference. Dated reconciliation between connected-account Transfers and Financial Account Received Credits.

### 2026-01-28.clover change notes

- [[source-stripe-3ds-import#January 2026 Clover 3D Secure version support]] — 2026-01-28.clover reference. Dated version support for importing externally handled 3D Secure.

- [[raw/stripe-changelog-clover-2026-01-28-accounts-contact-phone-2026-11-07]] — 2026-01-28.clover reference. Dated Accounts v2 contact_phone field and exact token and account scopes.

- [[raw/stripe-changelog-clover-2026-01-28-accounts-v2-registration-date-2026-11-07]] — 2026-01-28.clover reference. Dated Account and Account Token registration date coverage.

- [[raw/stripe-changelog-clover-2026-01-28-adds-adyen-as-an-issuer-for-ideal-payments-2026-11-07]] — 2026-01-28.clover reference. Dated Adyen issuer option for iDEAL.

- [[source-stripe-terminal-tipping-config#January 2026 Clover Bulgaria Terminal tipping currency]] — 2026-01-28.clover reference. BGN removed from Terminal tipping configuration. Stripe directs affected Bulgarian integrations to use EUR.

- [[source-stripe-checkout-adjustable-quantities#January 2026 Clover LineItem adjustable quantity readback]] — 2026-01-28.clover reference. Dated adjustable quantity readback on Checkout, Payment Links and Quotes.

- [[raw/stripe-changelog-clover-2026-01-28-loosen-arithmetic-validation-for-payment-line-items-2026-11-07]] — 2026-01-28.clover reference. Dated changes to Payment Line Items arithmetic validation.

- [[source-stripe-api-balance-transactions-object#January 2026 Clover Balance Transaction reserve activity]] — 2026-01-28.clover reference. Dated reserve activity categories and underlying source readback.

- [[raw/stripe-changelog-clover-2026-01-28-polish-nip-tax-id-type-2026-11-07]] — 2026-01-28.clover reference. Dated Polish NIP Tax ID enum addition.

- [[source-stripe-subscriptions-coupons#January 2026 Clover amount-off forever coupon restoration]] — 2026-01-28.clover reference. Dated restoration and distinct preexisting coupon and Checkout scopes.

- [[source-stripe-api-treasury-received-debits-object#January 2026 Clover ReceivedDebit top-up linkage]] — 2026-01-28.clover reference. Dated Treasury ReceivedDebit union and top-up linkage.

#### 2026-01-28.clover OpenAPI artifact announcements

- [[source-stripe-api-v2-overview#January 2026 Clover unified OpenAPI artifacts]] — 2026-01-28 Clover OpenAPI artifact announcement. Dated unified v1 and v2 OpenAPI in GA and preview directories.

### 2026-01-28.preview change notes

- [[source-stripe-paypay#January 2026 preview PayPay Accounts v1 onboarding parameters]] — 2026-01-28.preview reference. Dated PayPay accounts onboarding fields and scope.

- [[source-stripe-api-changelog#January 2026 Money Management v2 external credential references preview]] — 2026-01-28.preview reference. Read-only External Account reference on Core Vault GbBankAccount and UsBankAccount and Money Management v2 PayoutMethod objects.

- [[source-stripe-api-changelog#January 2026 preview card Payout Method fingerprint]] — 2026-01-28.preview reference. Dated preview card Payout Method fingerprint readback.

- [[source-stripe-api-v2-core-accounts-object#January 2026 preview cross-border payout country expansion]] — 2026-01-28.preview reference. Dated cross-border payout expansion and exact Accounts v2 recipient coverage.

- [[source-stripe-api-invoices-object#January 2026 preview Invoice payment detachment]] — 2026-01-28.preview reference. Dated Invoice payment detachment, events and separate consequences.

- [[raw/stripe-changelog-clover-2026-01-28-financial-address-account-holder-information-2026-11-07]] — 2026-01-28.preview reference. Dated Financial Address US bank credential account-holder metadata.

- [[source-stripe-api-financial-connections-sessions-create#January 2026 preview Financial Connections relinking]] — 2026-01-28.preview reference. Dated Financial Connections session relink inputs, returned data and account scope.

- [[source-stripe-api-capital-financing-summary-object#January 2026 preview Capital line-of-credit events]] — 2026-01-28.preview reference. Dated Capital line-of-credit event and financing summary scope.

- [[source-stripe-api-changelog#January 2026 preview Outbound Setup Intent errors]] — 2026-01-28.preview reference. Dated preview Outbound Setup Intent error codes and separate operation scope.

- [[source-stripe-api-payment-methods-object#January 2026 preview Stripe Balance PaymentMethod source type]] — 2026-01-28.preview reference. Stripe Balance PaymentMethod Create no longer accepts source_type, and the response field is nullable.

### March 2026 Dahlia Stripe.js Elements update completion

The March 25, 2026 Dahlia hosted Stripe.js changelog changes the group method `elements.update()` from `void` to `Promise<void>`. Callers can await completion across all rendered Elements before continuing. Stripe illustrates `await elements.update({locale: 'fr'})`. The `update-end` event remains available, and TypeScript code that explicitly types the return as `void` must change it to `Promise<void>` even if it keeps the listener.

This note concerns updates to the `Elements` object. It leaves rejection behavior and overlapping update order unspecified. See the [[source-github-stripe-js#Elements Changes|Stripe.js package evidence]] and [[stripe-elements#Stripe.js Loader Boundary|Stripe.js loader boundary]] for the distinct package and hosted-script scopes, and [[stripe-index#Stripe API changelog navigation|API changelog navigation]] for release lookup.

### April 2026 preview Workflows API invocation

The April 22, 2026 preview adds v2 Extend APIs to list, retrieve, and programmatically invoke Workflows created through the Dashboard. Stripe says previously only Stripe events could trigger them. The announcement gives application actions, batch processing, and outcomes of other workflows as invocation examples. The prose links Invoke under `/api/v2/extend/workflow-runs/invoke-workflow`, while the REST table groups `invoke` with `V2.Extend.Workflow`.

`V2.Extend.WorkflowRun` has separate List and Retrieve operations. Stripe describes lifecycle notifications for started, succeeded, and failed runs. The REST change row names `V2ExtendWorkflowRunStartedEvent`, `V2ExtendWorkflowRunSucceededEvent`, and `V2ExtendWorkflowRunFailedEvent`, without giving their wire event keys.

The direct REST upgrade uses `Stripe-Version: 2026-04-22.preview`. The announcement leaves Workflow creation via API, invocation payload, access, idempotency, and delivery guarantees unspecified. See [[source-stripe-api-v2-overview#Events, testing, and logs|API v2 events and testing]], the separate [[source-stripe-radar-reviews-auth-capture#November 7, 2026 Workflows Template|Radar workflow template]], and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

### 2026-02-25.clover change notes

- [[raw/stripe-changelog-clover-2026-02-25-billing-api-pay-by-bank-2026-11-07]] — 2026-02-25.clover reference. Dated Billing Pay by Bank payment settings and named quote preview scope.

- [[source-stripe-api-mandates-object#February 2026 Clover Bacs mandate display name and service user number]] — 2026-02-25.clover reference. Dated Bacs mandate display details and their object scope.

- [[source-stripe-api-payment-record-object#February 2026 Clover Boleto tax ID readback nullability]] — 2026-02-25.clover reference. Dated nullable Boleto tax ID on Payment Record and Payment Attempt Record.

- [[source-stripe-api-events-types#February 2026 Clover reserve hold release and plan events]] — 2026-02-25.clover reference. Dated snapshot events for reserve hold, release and plan resources.

- [[source-stripe-api-application-fees#February 2026 Clover Application Fee settlement type]] — 2026-02-25.clover reference. Dated Application Fee settlement type readback.

- [[raw/stripe-changelog-clover-2026-02-25-sri-lanka-tax-id-2026-11-07]] — 2026-02-25.clover reference. Dated Sri Lanka Tax ID types.

- [[source-stripe-api-terminal-readers-object#February 2026 Clover Terminal S710 reader type]] — 2026-02-25.clover reference. Dated S710 reader type and separate fleet operations.

- [[source-stripe-api-subscription-items-delete#February 2026 Clover Subscription Item Delete payment behavior]] — 2026-02-25.clover reference. Dated payment behavior input and distinct proration scope on Subscription Item Delete.

- [[source-stripe-api-tax-registrations-create#February 2026 Clover Sri Lanka Tax Registration]] — 2026-02-25.clover reference. Dated Sri Lanka digital-services registration input and readback.

- [[raw/stripe-changelog-clover-2026-02-25-terminal-cellular-configuration-2026-11-07]] — 2026-02-25.clover reference. Dated Terminal cellular configuration read and write scope.

- [[source-stripe-api-charges-object#February 2026 Clover Terminal reader and location details]] — 2026-02-25.clover reference. Dated Terminal Charge reader and location fields and method scope.

- [[raw/stripe-changelog-clover-2026-02-25-terminal-wifi-certificates-and-private-keys-2026-11-07]] — 2026-02-25.clover reference. Dated Terminal EAP-TLS File purposes and related configuration.

- [[source-stripe-ach-direct-debit#February 2026 Clover ACH transaction purpose]] — 2026-02-25.clover reference. Dated PaymentIntent US bank account transaction purpose and bounded operation coverage.

### 2026-02-25.preview change notes

- [[source-stripe-api-v2-core-accounts-object#February 2026 preview Global Payouts recipient expansion]] — 2026-02-25.preview reference. Dated February recipient-country expansion and readback scope.

- [[source-stripe-managed-payments-changelog#February 25, 2026 — Managed Payments API preview]] — 2026-02-25.preview reference. Dated Managed Payments API preview and separate GA release.

- [[source-stripe-api-v2-money-management-outbound-payments-create#February 2026 preview Outbound Payment purpose]] — 2026-02-25.preview reference. Dated optional Outbound Payment purpose and distinct readback scope.

- [[source-stripe-api-changelog#February 2026 preview Payout Method bank account identification]] — 2026-02-25.preview reference. Dated Payout Method bank account identification response.

- [[source-stripe-api-changelog#February 2026 preview Money Management Transaction flow nullability]] — 2026-02-25.preview reference. Dated nullable Money Management Transaction flow readback.

### 2026-03-25.dahlia change notes

- [[source-stripe-adaptive-pricing#March 2026 Dahlia Adaptive Pricing Subscription currency]] — 2026-03-25.dahlia reference. Dated Subscription currency and presentment reporting.

- [[raw/stripe-changelog-dahlia-2026-03-25-adds-crypto-fingerprint-support-to-radar-value-list-items-2026-11-07]] — 2026-03-25.dahlia reference. Dated Radar crypto wallet fingerprint list item enum.

- [[source-stripe-api-checkout-sessions-create#March 2026 Dahlia Checkout integration identifier]] — 2026-03-25.dahlia reference. Dated Checkout Session integration identifier request and readback.

- [[source-stripe-api-credit-notes-line-item#March 2026 Dahlia Credit Note line item metadata]] — 2026-03-25.dahlia reference. Dated Credit Note line item metadata and exact limits.

- [[source-stripe-api-subscriptions-object#March 2026 Dahlia test subscription retention cancellation reason]] — 2026-03-25.dahlia reference. Dated test-mode subscription retention cancellation reason.

- [[source-stripe-api-checkout-sessions-create#March 2026 Dahlia Checkout pending invoice item interval]] — 2026-03-25.dahlia reference. Dated subscription-mode Checkout pending invoice item interval.

- [[source-stripe-upi#March 2026 Dahlia UPI payment method API support]] — 2026-03-25.dahlia reference. Dated UPI schema and next-action routes for one-time and recurring payments.

- [[source-stripe-api-charges-object#March 2026 Dahlia Tempo crypto network]] — 2026-03-25.dahlia reference. Dated Tempo enum on Charge and external payment record readback.

- [[source-stripe-api-capabilities-object#March 2026 Dahlia Capability risk requirements]] — 2026-03-25.dahlia reference. Dated Capabilities risk requirements and separately scoped Accounts v2 payouts.

- [[source-stripe-api-checkout-sessions-create#March 2026 Dahlia Checkout crypto future usage override]] — 2026-03-25.dahlia reference. Dated Checkout crypto future-usage override and separate product scope.

- [[source-stripe-api-invoiceitems-object#March 2026 Dahlia Invoice Item decimal quantity]] — 2026-03-25.dahlia reference. Dated Invoice Item decimal-quantity inputs and readback compatibility.

- [[source-stripe-api-issuing-cards-object#March 2026 Dahlia Issuing Card lifecycle controls]] — 2026-03-25.dahlia reference. Dated Issuing lifecycle trigger and card creation limits.

- [[raw/stripe-changelog-dahlia-2026-03-25-marine-carbon-removal-pathway-2026-11-07]] — 2026-03-25.dahlia reference. Dated Marine Carbon Removal enum on Climate Product suppliers.

- [[source-stripe-api-payment-record-object#March 2026 Dahlia Payment Record card nullability and 3D Secure]] — 2026-03-25.dahlia reference. Dated Payment Record and attempt card fields and 3D Secure readback.

- [[source-stripe-api-account-sessions-object#March 2026 Dahlia embedded account onboarding external-account collection]] — 2026-03-25.dahlia reference. Dated embedded onboarding authentication condition and external-account collection.

- [[raw/stripe-changelog-dahlia-2026-03-25-updates-available-checkout-session-ui-modes-2026-11-07]] — 2026-03-25.dahlia reference. Dated Checkout UI mode names and separate migration scope.

- [[source-stripe-api-v2-core-event-destinations-object#March 2026 Dahlia event-source migration]] — 2026-03-25.dahlia reference. Dated event-source migration and separate Event Destination schema routes.

- [[source-stripe-api-issuing-tokens-object#March 2026 Dahlia Issuing Token Visa card reference ID]] — 2026-03-25.dahlia reference. Dated Visa Token card reference ID nullability and separate Mastercard scope.

#### 2026-03-25.dahlia Stripe.js change notes

- [[source-stripe-collect-addresses#March 2026 Dahlia Stripe.js address value formats]] — 2026-03-25.dahlia Stripe.js release. Dated Latin defaults and explicit browser-localized retrieval.

- [[source-stripe-payment-element#March 2026 Dahlia Stripe.js Payment Element radio values]] — 2026-03-25.dahlia Stripe.js release. Dated Payment Element layout radio enum and integration error.

- [[source-stripe-api-changelog#March 2026 Dahlia Stripe.js Elements update completion]] — 2026-03-25.dahlia Stripe.js release. Dated hosted Elements update Promise, event compatibility and TypeScript annotations.

- [[source-stripe-legacy-apis#March 2026 Dahlia Stripe.js legacy method removals]] — 2026-03-25.dahlia Stripe.js release. Dated Stripe.js methods removed and client or API migration routes.

- [[source-github-stripe-js#March 2026 Dahlia Stripe.js Checkout initialization migration]] — 2026-03-25.dahlia Stripe.js release. Dated hosted Elements and Form initialization and React providers.

- [[source-stripe-checkout-quickstart#March 2026 Dahlia Stripe.js Embedded Checkout initialization]] — 2026-03-25.dahlia Stripe.js release. Dated hosted Embedded Checkout rename, compatibility and integration error.

### 2026-03-25.preview change notes

- [[source-stripe-api-v2-core-accounts-update#March 2026 preview Global Payouts identity field restrictions]] — 2026-03-25.preview reference. Dated Accounts v2 recipient identity field restriction and readback context.

- [[raw/stripe-changelog-dahlia-2026-03-25-accounts-v2-time-zone-support-2026-11-07]] — 2026-03-25.preview reference. Dated optional Accounts v2 defaults.timezone and IANA format.

- [[source-stripe-api-changelog#March 2026 preview Transaction context]] — 2026-03-25.preview reference. Dated Money Management Transaction descriptive and counterparty response context.

- [[source-stripe-api-checkout-sessions-update#March 2026 preview Checkout pending invoice item interval update]] — 2026-03-25.preview reference. Dated preview pending invoice item interval on Checkout Session Update.

- [[source-stripe-api-balance-balance-object#March 2026 preview risk-reserved balances]] — 2026-03-25.preview reference. Dated Balance risk reserves response and separate Reserves API.

- [[source-stripe-api-v2-core-event-destinations-object#March 2026 preview Azure Event Grid destinations]] — 2026-03-25.preview reference. Dated Azure Event Grid destination configuration, readback and disabled reason.

- [[raw/stripe-changelog-dahlia-2026-03-25-adds-support-for-managed-payments-on-payment-links-2026-11-07]] — 2026-03-25.preview reference. Dated preview Managed Payments activation on Payment Links.

- [[raw/stripe-changelog-dahlia-2026-03-25-batch-jobs-v2-api-2026-11-07]] — 2026-03-25.preview reference. Dated preview v2 Batch Jobs input, lifecycle and correlation.

- [[raw/stripe-changelog-dahlia-2026-03-25-card-not-present-payments-surcharge-configuration-options-2026-11-07]] — 2026-03-25.preview reference. Dated preview card-not-present surcharge configuration.

- [[source-stripe-api-v2-core-accounts-object#March 2026 preview Global Payouts recipient expansion]] — 2026-03-25.preview reference. Dated March recipient-country expansion and readback scope.

- [[source-stripe-api-financial-connections-sessions-create#March 2026 preview Financial Connections hosted relink]] — 2026-03-25.preview reference. Dated hosted Financial Connections relink inputs and returned fields.

- [[source-stripe-api-changelog#March 2026 preview Money Management v2 multicurrency credentials]] — 2026-03-25.preview reference. Dated multicurrency Money Management v2 payout credentials.

- [[source-stripe-api-changelog#March 2026 preview Payout Method restricted property]] — 2026-03-25.preview reference. Dated Payout Method restricted response property.

- [[source-stripe-api-payment-methods-object#March 2026 preview Stripe Balance PaymentMethod source type]] — 2026-03-25.preview reference. Dated Stripe Balance PaymentMethod source-type semantics and separate January precedent.

- [[source-stripe-api-tax-calculations-create#March 2026 preview Tax Calculation event location]] — 2026-03-25.preview reference. Dated Tax Calculation event location for ticket sales.

- [[source-stripe-subscriptions-trial-offers#March 2026 preview subscription item trial offers]] — 2026-03-25.preview reference. Dated trial offer fields across named subscription, invoice and schedule operations.

### 2026-04-22.dahlia change notes

- [[source-stripe-api-invoices-object#April 2026 Dahlia expandable invoicing Tax Rates]] — 2026-04-22.dahlia reference. Dated expandable tax rate on invoicing and Credit Note tax details.

- [[source-stripe-api-capabilities#April 2026 Dahlia app distribution capability]] — 2026-04-22.dahlia reference. Dated app distribution capability and exact Account coverage.

- [[source-stripe-api-v2-core-event-destinations-object#April 2026 Dahlia Azure Event Grid destinations]] — 2026-04-22.dahlia reference. Dated Dahlia Azure event destination and disabled reason.

- [[source-stripe-api-account-sessions-object#April 2026 Dahlia embedded reconciliation reports]] — 2026-04-22.dahlia reference. Dated embedded balance and payout reconciliation component API surface.

- [[source-stripe-api-issuing-cards-object#April 2026 Dahlia Issuing Card fulfillment failure]] — 2026-04-22.dahlia reference. Dated Issuing Card fulfillment cancellation and replacement references.

- [[source-stripe-api-balance-transactions-object#April 2026 Dahlia inbound Transfer balance transaction types]] — 2026-04-22.dahlia reference. Dated inbound-transfer type mapping and separate lifecycle scope.

- [[source-stripe-agentic-commerce-sellers-use-cases-retail-checkout#April 2026 Dahlia Product Catalog Import v2]] — 2026-04-22.dahlia reference. Dated product catalog import v2 inputs and errors.

- [[source-stripe-api-issuing-cards-object#April 2026 Dahlia Issuing card presence spending controls]] — 2026-04-22.dahlia reference. Dated Card and Cardholder controls and Authorization readback.

- [[source-stripe-terminal-additional-payment-methods#April 2026 Dahlia Terminal Klarna QR support]] — 2026-04-22.dahlia reference. Dated Klarna QR payment support on Terminal readers and exact API routes.

- [[source-stripe-managed-payments-changelog#April 2026 Dahlia Managed Payments API surface]] — 2026-04-22.dahlia reference. Dated Managed Payments Checkout and Payment Link activation and object surfaces.

- [[raw/stripe-changelog-dahlia-2026-04-22-new-tax-id-types-support-2026-11-07]] — 2026-04-22.dahlia reference. Dated additional Tax ID type values.

- [[source-stripe-pix-automatico#April 2026 Dahlia Pix recurring payments]] — 2026-04-22.dahlia reference. Dated Pix recurring request and response support and distinct earlier Checkout restrictions.

- [[raw/stripe-changelog-dahlia-2026-04-22-radar-value-lists-account-item-type-2026-11-07]] — 2026-04-22.dahlia reference. Dated Radar list item type for Stripe Account IDs.

- [[source-stripe-api-setup-attempts-object#April 2026 Dahlia Setup Attempt card MOTO readback]] — 2026-04-22.dahlia reference. Dated card MOTO field on the Setup Attempt response.

- [[raw/stripe-changelog-dahlia-2026-04-22-stablecoin-payments-phantom-cash-and-usdt-2026-11-07]] — 2026-04-22.dahlia reference. Dated Phantom Cash and USDT Charge and external payment record readback.

- [[raw/stripe-changelog-dahlia-2026-04-22-sunbit-buy-now-pay-later-support-2026-11-07]] — 2026-04-22.dahlia reference. Dated Sunbit rollout and versioned schema coverage.

### 2026-04-22.preview change notes

- [[raw/stripe-changelog-dahlia-2026-04-22-accounts-v2-expanded-availability-2026-11-07]] — 2026-04-22.preview reference. Dated Accounts v2 public preview expansion and dated eligibility scope.

- [[source-stripe-api-changelog#April 2026 preview Workflows API invocation]] — 2026-04-22.preview reference. Dated programmatic workflow invocation and exact preview scope.

- [[source-stripe-api-payment-intents-confirm#April 2026 preview PaymentIntent confirmation amount]] — 2026-04-22.preview reference. Dated PaymentIntent Confirm amount input and separate surcharge lifecycle.

- [[raw/stripe-changelog-dahlia-2026-04-22-batch-api-delete-method-2026-11-07]] — 2026-04-22.preview reference. Dated Batch API support for DELETE request rows.

- [[source-stripe-usage-based-billing-recording-usage-api#April 2026 preview Billing Meter event value precision]] — 2026-04-22.preview reference. Dated meter event precision and validation error scopes.

- [[source-stripe-api-checkout-sessions-create#April 2026 preview Checkout automatic surcharge]] — 2026-04-22.preview reference. Dated automatic surcharge on Checkout request and response surfaces.

- [[source-stripe-accounts-v2-use-accounts-as-customers#April 2026 preview Accounts v2 payment credential reuse]] — 2026-04-22.preview reference. Dated preview PayoutMethod reuse for the same recipient Account.

- [[source-stripe-api-v2-core-accounts-object#April 2026 preview Global Payouts recipient expansion]] — 2026-04-22.preview reference. Dated recipient expansion and Japan bank-account enum compatibility.

- [[source-stripe-agentic-commerce-for-agents#April 2026 preview Orchestrated Commerce Agreements API]] — 2026-04-22.preview reference. Dated OCA role-specific automatic creation and manual operations.

- [[source-stripe-radar-multiprocessor#April 2026 preview optional Radar Session for payment evaluations]] — 2026-04-22.preview reference. Dated optional Radar Session and exact payment evaluation scope.

- [[raw/stripe-changelog-dahlia-2026-04-22-programmatic-access-to-activity-logs-2026-11-07]] — 2026-04-22.preview reference. Dated Activity Logs API preview and separate operational routes.

- [[raw/stripe-changelog-dahlia-2026-04-22-redaction-job-validation-errors-property-2026-11-07]] — 2026-04-22.preview reference. Dated preview Privacy Redaction Job validation errors and list wrapper.

- [[source-stripe-api-v2-reporting-query-runs#April 2026 preview Reporting Query Runs API v2]] — 2026-04-22.preview reference. Dated SQL Query Run creation, retrieval and result URL scope.

- [[raw/stripe-changelog-dahlia-2026-04-22-shared-payment-granted-token-2026-11-07]] — 2026-04-22.preview reference. Dated preview Shared Payment Granted Token API.

- [[source-stripe-shared-payment-tokens#April 2026 preview Shared Payment Issued Token]] — 2026-04-22.preview reference. Dated Shared Payment Issued Token operations and actor scopes.

- [[source-stripe-blik#April 2026 preview BLIK recurring Billing payments]] — 2026-04-22.preview reference. Dated BLIK recurring support and exact Checkout, Subscription and Invoice settings.

- [[raw/stripe-changelog-dahlia-2026-04-22-stripe-fee-tax-transaction-category-2026-11-07]] — 2026-04-22.preview reference. Dated Stripe fee tax category and separate broader reversal release.

- [[source-stripe-agentic-commerce-for-agents#April 2026 Stripe Network Business Profiles API preview]] — 2026-04-22.preview reference. Dated Stripe Network Business Profiles requests and verification scope.

- [[source-stripe-api-tax-registrations-create#April 2026 preview ticket sales Tax Registration types]] — 2026-04-22.preview reference. Dated ticket-specific Tax Registration inputs and related Product readback.

- [[source-stripe-api-changelog#April 2026 preview Money Management transaction categories]] — 2026-04-22.preview reference. Dated Money Management transaction categories and reversal flows.

### 2026-05-27.dahlia change notes

- [[source-stripe-payment-links#May 2026 Dahlia Payment Link card brand restrictions]] — 2026-05-27.dahlia reference. Dated Payment Link card brand restriction inputs and readback.

- [[source-stripe-payouts#May 2026 Dahlia automatic transfer rules]] — 2026-05-27.dahlia reference. Dated automatic transfer rules in Balance Settings and separate payout timing.

- [[source-stripe-bizum#May 2026 Dahlia Bizum API support]] — 2026-05-27.dahlia reference. Dated Bizum API and separately documented integration scope.

- [[source-stripe-payouts-start-of-day#May 2026 Dahlia API custom start of day]] — 2026-05-27.dahlia reference. Dated Balance Settings setup and payout grouping.

- [[source-stripe-api-v2-core-accounts-create#May 2026 Dahlia Accounts v2 digital attestation]] — 2026-05-27.dahlia reference. Dated Account Create digital attestation and related evidence routes.

- [[raw/stripe-changelog-dahlia-2026-05-27-invoice-item-proration-credited-items-2026-11-07]] — 2026-05-27.dahlia reference. Dated read-only credit proration attribution for Invoice Item readback.

- [[source-stripe-subscriptions-schedules#May 2026 Dahlia add-on invoice item discount eligibility]] — 2026-05-27.dahlia reference. Dated add-on invoice item discounts across named request and readback surfaces.

- [[source-stripe-api-invoices-object#May 2026 Dahlia Invoice amount paid off Stripe]] — 2026-05-27.dahlia reference. Dated Invoice amount_paid_off_stripe readback and separate partial payment evidence.

- [[raw/stripe-changelog-dahlia-2026-05-27-payment-method-configurations-active-status-filtering-2026-11-07]] — 2026-05-27.dahlia reference. Dated Payment Method Configurations active-status list filter.

- [[source-stripe-subscriptions-pending-updates#May 2026 Dahlia pending subscription update metadata]] — 2026-05-27.dahlia reference. Dated pending update metadata and separate application boundary.

- [[source-stripe-subscriptions-pending-updates#May 2026 Dahlia pending subscription update discounts]] — 2026-05-27.dahlia reference. Dated pending discount fields and readback scope.

- [[source-stripe-twint#May 2026 Dahlia recurring TWINT API support]] — 2026-05-27.dahlia reference. Dated TWINT mandate and recurring API scope.

- [[source-stripe-scalapay#May 2026 Dahlia Scalapay API support]] — 2026-05-27.dahlia reference. Dated Scalapay API surfaces and capture boundaries.

- [[raw/stripe-changelog-dahlia-2026-05-27-subscriptions-billing-schedules-2026-11-07]] — 2026-05-27.dahlia reference. Dated subscription billing schedules and prebilling reference.

- [[source-stripe-api-terminal-readers-object#May 2026 Dahlia Terminal Reader failure error details]] — 2026-05-27.dahlia reference. Dated Terminal Reader action failure details and separate handling.

- [[raw/stripe-changelog-dahlia-2026-05-27-terminal-reader-print-action-2026-11-07]] — 2026-05-27.dahlia reference. Dated Terminal Reader print content action reference.

- [[raw/stripe-changelog-dahlia-2026-05-27-test-clock-creation-customer-parameter-2026-11-07]] — 2026-05-27.dahlia reference. Dated Test Clock Create customer field.

- [[source-stripe-payment-intents#May 2026 Dahlia destination payment description and metadata]] — 2026-05-27.dahlia reference. Dated destination payment description and metadata across named surfaces.

- [[source-stripe-api-terminal-readers-object#May 2026 Dahlia Terminal Verifone third-party reader types]] — 2026-05-27.dahlia reference. Dated Verifone reader, configuration and device app scopes.

#### 2026-05-27.dahlia Checkout and Elements announcements

- [[raw/stripe-changelog-dahlia-2026-05-27-add-contact-details-element-to-checkout-2026-11-07]] — May 2026 Dahlia Checkout and Elements announcement. Dated Checkout Sessions Contact Details email collection and Link sign-in.

- [[raw/stripe-changelog-dahlia-2026-05-27-link-authentication-element-rename-2026-11-07]] — May 2026 Dahlia Checkout and Elements announcement. Dated standard Link Authentication and Contact Details Element creation aliases.

### 2026-05-27.preview change notes

- [[raw/stripe-changelog-dahlia-2026-05-27-activity-logs-api-retrieve-endpoint-2026-11-07]] — 2026-05-27.preview reference. Dated Activity Logs Retrieve introduction preview.

- [[source-stripe-api-v2-money-management-received-credits-object#May 2026 preview CHAPS financial addresses and received credits]] — 2026-05-27.preview reference. Dated CHAPS Received Credit and Financial Address sandbox test scope.

- [[source-stripe-api-v2-core-accounts-object#May 2026 preview Global Payouts recipient expansion]] — 2026-05-27.preview reference. Dated recipient market and bank account type additions.

- [[source-stripe-api-issuing-settlements-object#May 2026 preview Issuing Settlement Mastercard network]] — 2026-05-27.preview reference. Dated external Issuer Processor Settlement network and parser compatibility.

- [[raw/stripe-changelog-dahlia-2026-05-27-pause-subscriptions-2026-11-07]] — 2026-05-27.preview reference. Dated subscription Pause and Resume preview.

- [[source-stripe-api-subscription-items-object#May 2026 preview Subscription Item billed_until expansion]] — 2026-05-27.preview reference. Dated opt-in billed_until response and later type qualification.

- [[source-stripe-subscriptions-trial-offers#May 2026 preview Trial Offer phase Prices]] — 2026-05-27.preview reference. Dated Trial Offer phase Price expansion and readback.

### 2026-06-24.dahlia change notes

- [[source-stripe-bizum#June 2026 Dahlia Bizum buyer ID]] — 2026-06-24.dahlia reference. Dated Bizum buyer ID collection and readback.

- [[source-stripe-api-payment-methods-object#June 2026 Dahlia BLIK buyer ID]] — 2026-06-24.dahlia reference. Dated BLIK merchant-scoped identifier and separately named response surfaces.

- [[source-stripe-api-charges-object#June 2026 Dahlia Mastercard and Maestro Charge transaction link ID]] — 2026-06-24.dahlia reference. Dated Charge transaction link ID and separate network transaction ID.

- [[raw/stripe-changelog-dahlia-2026-06-24-checkout-session-response-wechat-pay-payment-method-options-2026-11-07]] — 2026-06-24.dahlia reference. Dated WeChat Pay options on Checkout Session readback.

- [[raw/stripe-changelog-dahlia-2026-06-24-checkout-sessions-billing-cycle-anchor-config-2026-11-07]] — 2026-06-24.dahlia reference. Dated Checkout billing cycle anchor configuration.

- [[source-stripe-sunbit#June 2026 Dahlia Sunbit manual capture]] — 2026-06-24.dahlia reference. Dated Sunbit PaymentIntent manual capture and separate Checkout guidance.

- [[source-stripe-api-financial-connections-accounts-object#June 2026 Dahlia upcoming Financial Connections deactivations]] — 2026-06-24.dahlia reference. Dated upcoming deactivation readback and lifecycle boundary.

- [[source-stripe-subscriptions-invoices#June 2026 Dahlia subscription invoice descriptions, footers and custom fields]] — 2026-06-24.dahlia reference. Dated Subscription settings for invoice presentation.

- [[source-stripe-disputes-responding#June 2026 Dahlia Mastercard compliance dispute API]] — 2026-06-24.dahlia reference. Dated Mastercard compliance classification, options and fee scope.

- [[source-stripe-pix#June 2026 Dahlia Pix fingerprint readback]] — 2026-06-24.dahlia reference. Dated Pix fingerprint on payment-method details within named response resources.

- [[source-stripe-agentic-commerce-sellers-use-cases-retail-checkout#June 2026 Dahlia Product Catalog Import v2 improvements]] — 2026-06-24.dahlia reference. Dated Product Catalog Import changes and separate promotion support.

- [[source-stripe-api-privacy-redaction-job-object#June 2026 Dahlia validated redaction status discrepancy]] — 2026-06-24.dahlia reference. Dated mismatch between the release prose and REST resource.

- [[raw/stripe-changelog-dahlia-2026-06-24-reserve-hold-reserve-release-details-2026-11-07]] — 2026-06-24.dahlia reference. Dated Reserve Hold release details.

- [[raw/stripe-changelog-dahlia-2026-06-24-satispay-recurring-payments-2026-11-07]] — 2026-06-24.dahlia reference. Dated Satispay recurring payments and mandate reference.

- [[raw/stripe-changelog-dahlia-2026-06-24-sui-network-and-usdsui-token-support-2026-11-07]] — 2026-06-24.dahlia reference. Dated Sui network and USDsui token schema reference for Charge and Records.

- [[source-stripe-sunbit#June 2026 Dahlia Checkout Sunbit method options]] — 2026-06-24.dahlia reference. Dated Sunbit Checkout manual capture and no-future-use overrides.

- [[raw/stripe-changelog-dahlia-2026-06-24-top-ups-payment-method-support-for-us-bank-accounts-2026-11-07]] — 2026-06-24.dahlia reference. Dated US bank account PaymentMethod funding on Top-up Create.

### 2026-06-24.preview change notes

- [[source-stripe-api-payouts-create#June 2026 preview Financial Account capability error codes]] — 2026-06-24.preview reference. Dated Financial Account capability errors on named payment operations.

- [[raw/stripe-changelog-dahlia-2026-06-24-batch-job-creation-optional-metadata-2026-11-07]] — 2026-06-24.preview reference. Dated Batch Job Create job-level metadata omission.

- [[source-stripe-batch-api-create#June 2026 preview Batch Job rate limit parameter removal]] — 2026-06-24.preview reference. Dated Batch Job rate-limit removal and request migration.

- [[source-stripe-api-customers-object#June 2026 preview Customer redaction details]] — 2026-06-24.preview reference. Dated Customer readback and distinct Privacy Redaction Job.

- [[source-stripe-api-accounts-create#June 2026 preview Express Accounts v1 pricing and loss responsibility]] — 2026-06-24.preview reference. Dated Express Accounts v1 configuration pairs.

- [[source-stripe-api-v2-core-accounts-create#June 2026 preview Express Accounts v2 pricing and loss responsibility]] — 2026-06-24.preview reference. Dated Express Accounts v2 configuration pairs and separate closure scope.

- [[source-stripe-api-v2-money-management-financial-addresses#June 2026 preview Financial Address SWIFT to BIC migration]] — 2026-06-24.preview reference. Dated Financial Address readback rename and separate request warning.

- [[raw/stripe-changelog-dahlia-2026-06-24-preview-invoices-before-pausing-subscription-2026-11-07]] — 2026-06-24.preview reference. Dated preview invoice input for planned subscription Pause.

- [[source-stripe-api-v2-money-management-received-credits-object#June 2026 preview Received Credit bank account holder name]] — 2026-06-24.preview reference. Dated Received Credit originating bank account holder name readback.

- [[source-stripe-api-changelog#June 2026 preview Received Debit inactive capability]] — 2026-06-24.preview reference. Dated Money Management v2 Received Debit failure reason and separate Treasury v1 scope.

- [[source-stripe-api-privacy-redaction-job#June 2026 preview resource redaction details]] — 2026-06-24.preview reference. Dated listed resource redaction details and distinct Job lifecycle.

- [[source-stripe-sunbit#June 2026 preview Sunbit Accounts v2 capability]] — 2026-06-24.preview reference. Dated Sunbit Accounts v2 Merchant capability request.

- [[source-stripe-api-changelog#June 2026 preview outbound internal review]] — 2026-06-24.preview reference. Dated Outbound Payment and Outbound Transfer internal review holds and failure reasons.

- [[source-stripe-api-treasury-financial-accounts#June 2026 preview Financial Accounts status filter]] — 2026-06-24.preview reference. Dated Money Management v2 Financial Accounts status filter.

### 2026-07-29.dahlia change notes

- [[source-stripe-api-account-sessions-object#July 2026 Dahlia embedded smart disputes management]] — 2026-07-29.dahlia reference. Dated Account Session component controls for smart disputes management.

- [[source-stripe-api-accounts-object#July 2026 Dahlia Singapore Accounts v1 company addresses]] — 2026-07-29.dahlia reference. Dated Singapore Accounts v1 company address fields and API scopes.

- [[source-stripe-api-v2-core-accounts-object#July 2026 Dahlia Singapore Accounts v2 additional addresses]] — 2026-07-29.dahlia reference. Dated Singapore onboarding additional address fields.

- [[raw/stripe-changelog-dahlia-2026-07-29-adds-correos-as-an-issuing-card-shipping-carrier-in-the-eu-2026-11-07]] — 2026-07-29.dahlia reference. Dated Issuing Card Correos shipping carrier reference.

- [[source-stripe-api-refunds-object#July 2026 Dahlia Refund customer and payment method details]] — 2026-07-29.dahlia reference. Dated Refund readback and expansion scope.

- [[raw/stripe-changelog-dahlia-2026-07-29-adds-payment-method-support-to-top-ups-2026-11-07]] — 2026-07-29.dahlia reference. Dated PaymentMethod funding scope for top-ups.

- [[raw/stripe-changelog-dahlia-2026-07-29-adds-subscription-metadata-support-to-invoice-preview-2026-11-07]] — 2026-07-29.dahlia reference. Dated invoice preview input for Subscription metadata.

- [[source-stripe-alipay#July 2026 Dahlia Alipay send_invoice support]] — 2026-07-29.dahlia reference. Dated Alipay payment method settings for send_invoice collection.

- [[raw/stripe-changelog-dahlia-2026-07-29-allowed-payment-method-types-parameter-2026-11-07]] — 2026-07-29.dahlia reference. Dated allowed payment method types request parameters.

- [[source-stripe-billing-customer-tax-ids#July 2026 Dahlia Canary Islands customer tax ID]] — 2026-07-29.dahlia reference. Dated Canary Islands customer tax ID enum and exact API scopes.

- [[raw/stripe-changelog-dahlia-2026-07-29-chaps-as-supported-networks-2026-11-07]] — 2026-07-29.dahlia reference. Dated CHAPS enum for customer balance funding instructions and separate sort-code guidance.

- [[raw/stripe-changelog-dahlia-2026-07-29-dispute-payment-method-details-card-network-2026-11-07]] — 2026-07-29.dahlia reference. Dated Dispute card network readback reference.

- [[source-stripe-api-financial-connections-sessions-create#July 2026 Dahlia Financial Connections advanced session configuration]] — 2026-07-29.dahlia reference. Dated explicit Session configuration switches and associated readback routes.

- [[source-stripe-api-financial-connections-accounts#July 2026 Dahlia Financial Connections deactivation notifications]] — 2026-07-29.dahlia reference. Dated Financial Connections deactivation and event scope.

- [[source-stripe-fpx#July 2026 Dahlia FPX bank additions]] — 2026-07-29.dahlia reference. Dated FPX bank additions and distinct older bank list.

- [[raw/stripe-changelog-dahlia-2026-07-29-hosted-invoice-page-mb-way-support-2026-11-07]] — 2026-07-29.dahlia reference. Dated MB WAY Hosted Invoice Page support.

- [[source-stripe-subscriptions-schedules#July 2026 Dahlia invoice customization and schedule phases]] — 2026-07-29.dahlia reference. Dated invoice descriptions, footers and custom fields across named inputs.

- [[source-stripe-api-issuing-cards-create#July 2026 Dahlia Issuing shipping business name]] — 2026-07-29.dahlia reference. Dated Issuing Card shipping address business name input and readback.

- [[source-stripe-subscriptions-pending-updates#July 2026 Dahlia pending update item-level discounts]] — 2026-07-29.dahlia reference. Dated pending update item discounts and separate expiration behavior.

- [[source-stripe-payment-records#July 2026 Dahlia Payment Records merchant listing]] — 2026-07-29.dahlia reference. Dated list filters and ordering, with later snapshot discrepancy.

- [[source-stripe-payment-links#July 2026 Dahlia Payment Link Update parameters]] — 2026-07-29.dahlia reference. Dated Payment Link Update field expansion and shipping scope.

- [[source-stripe-radar-sessions#July 2026 Dahlia Radar referrer input]] — 2026-07-29.dahlia reference. Dated Radar referrer input and request boundary.

- [[source-stripe-api-account-reject#July 2026 Dahlia connected account rejection with nonzero balances]] — 2026-07-29.dahlia reference. Dated account rejection balance requirements and separate unreject.

- [[raw/stripe-changelog-dahlia-2026-07-29-samsung-pay-and-payco-setup-future-usage-none-only-2026-11-07]] — 2026-07-29.dahlia reference. Dated Samsung Pay and PAYCO no-future-use option.

- [[source-stripe-subscriptions-schedules#July 2026 Dahlia subscription schedule phase trial]] — 2026-07-29.dahlia reference. Dated trial property and phase lifecycle scope.

- [[raw/stripe-changelog-dahlia-2026-07-29-top-up-initiated-by-property-2026-11-07]] — 2026-07-29.dahlia reference. Dated Top-up initiated_by readback.

- [[raw/stripe-changelog-dahlia-2026-07-29-unreject-connected-account-endpoint-2026-11-07]] — 2026-07-29.dahlia reference. Dated Accounts v1 Unreject introduction.

- [[source-stripe-api-tax-registrations-create#July 2026 Dahlia US parking Tax Registration types]] — 2026-07-29.dahlia reference. Dated US parking registration types and jurisdiction scope.

### 2026-07-29.preview change notes

- [[source-stripe-activity-logs#July 2026 preview Activity Logs SCIM and SSO role actions]] — 2026-07-29.preview reference. Dated webhook and response action labels for role change origin.

- [[raw/stripe-changelog-dahlia-2026-07-29-adds-list-and-retrieve-api-methods-for-trial-offers-2026-11-07]] — 2026-07-29.preview reference. Dated preview Trial Offer List and Retrieve operations.

- [[source-stripe-api-changelog#July 2026 preview Received Debit bank transfer credential compatibility]] — 2026-07-29.preview reference. Dated Money Management v2 Received Debit optional US bank account readback.

- [[source-stripe-api-checkout-sessions-object#July 2026 preview Checkout collected tax ID singular field]] — 2026-07-29.preview reference. Dated Checkout collected information tax ID readback rename.

- [[source-stripe-industry-metadata#July 2026 preview industry metadata tax item rename]] — 2026-07-29.preview reference. Dated tax_items rename, compatibility boundary and exact error.

- [[source-stripe-api-issuing-cardholders-update#July 2026 preview Issuing Cardholder name updates]] — 2026-07-29.preview reference. Dated Cardholder name input and records scope.

- [[source-stripe-api-v2-money-management-received-credits-object#July 2026 preview Received Credit payout field deprecation]] — 2026-07-29.preview reference. Dated Received Credit originating payout field migration.

- [[source-stripe-api-accounts-object#July 2026 preview eventually due requirement errors]] — 2026-07-29.preview reference. Dated eventually due validation and verification errors in object and webhook payloads.

- [[source-stripe-shared-payment-tokens#July 2026 preview Shared Payment Issued Token next actions]] — 2026-07-29.preview reference. Dated Issued Token next actions and separate granted token scope.

- [[raw/stripe-changelog-dahlia-2026-07-29-tax-location-live-mode-indicator-2026-11-07]] — 2026-07-29.preview reference. Dated Tax Location livemode response indicator.

### 2026-08-26.dahlia change notes

- [[source-stripe-api-customer-portal-sessions-create#August 2026 Dahlia customer update deep link]] — 2026-08-26.dahlia reference. Dated Billing Portal Session customer update deep link.

- [[source-stripe-api-checkout-sessions-create#August 2026 Dahlia Checkout card funding type restrictions]] — 2026-08-26.dahlia reference. Dated Checkout Session Create funding type restrictions and separate client-side filters.

- [[source-stripe-payment-links#August 2026 Dahlia Payment Link Connect settings update]] — 2026-08-26.dahlia reference. Dated Connect fields accepted on Payment Link Update.

- [[source-stripe-api-invoiceitems-object#August 2026 Dahlia Invoice Item frozen fields]] — 2026-08-26.dahlia reference. Dated Invoice Item frozen-field readback and update failure boundaries.

- [[raw/stripe-changelog-dahlia-2026-08-26-adds-funding-source-group-property-for-link-payments-2026-11-07]] — 2026-08-26.dahlia reference. Dated Link Charge funding source group readback.

- [[raw/stripe-changelog-dahlia-2026-08-26-adds-funding-source-group-property-to-link-wallet-payments-on-card-charges-2026-11-07]] — 2026-08-26.dahlia reference. Dated Link wallet funding source group on card Charges.

- [[source-stripe-two-step-confirmation#August 2026 Dahlia Confirmation Token metadata]] — 2026-08-26.dahlia reference. Dated Confirmation Token metadata and handoff scope.

- [[source-stripe-api-errors#August 2026 Dahlia payment method error codes]] — 2026-08-26.dahlia reference. Dated payment method error code additions and diagnostic scope.

- [[source-stripe-billie#August 2026 Dahlia Billie send_invoice support]] — 2026-08-26.dahlia reference. Dated Billie payment settings for Invoices and Subscriptions.

- [[source-stripe-api-customer-sessions-create#August 2026 Dahlia Customer Session portal and entitlements components]] — 2026-08-26.dahlia reference. Dated Customer Session component inputs, readback and Payment Element boundary.

- [[source-stripe-billing-subscriptions-quantities#August 2026 Dahlia flexible subscription item limits]] — 2026-08-26.dahlia reference. Dated subscription item limits and conflicting earlier guidance.

### 2026-08-26.preview change notes

- [[source-stripe-api-accounts#August 2026 preview unsupported legacy Connect integration patterns]] — 2026-08-26.preview reference. Dated new-platform integration errors and separate existing-platform scope.

- [[source-stripe-radar-account-risk-signals#August 2026 preview Account Signals, Evaluations and Activity]] — 2026-08-26.preview reference. Dated public preview and three Account API surfaces.

- [[source-stripe-api-v2-core-accounts-update#August 2026 preview Accounts v2 default payout methods]] — 2026-08-26.preview reference. Dated default payout method configuration and associated readback.

- [[source-stripe-api-changelog#August 2026 preview Payout Method disable and re-enable]] — 2026-08-26.preview reference. Dated Payout Method status transition and filters.

- [[source-stripe-account-approvals#August 2026 preview Approval Requests API]] — 2026-08-26.preview reference. Dated Approval Requests API operations and authorization outcomes.

- [[source-stripe-api-account-sessions-object#August 2026 preview Payment Method Settings authentication control]] — 2026-08-26.preview reference. Dated embedded component authentication control and separate session workflow.

- [[raw/stripe-changelog-dahlia-2026-08-26-removes-payment-method-types-parameter-from-payment-intents-setup-intents-2026-11-07]] — 2026-08-26.preview reference. Dated August preview writable Intent payment method types removal.

- [[source-stripe-subscriptions-trial-offers#August 2026 preview Trial Offer deleted Price expansion]] — 2026-08-26.preview reference. Dated deleted Price readback when expanding Trial Offer phases.

- [[source-stripe-api-changelog#August 2026 preview Payout Method and Vault bank credentials]] — 2026-08-26.preview reference. Dated Payout Method and Core Vault bank account migration.

### 2026-09-30.endive change notes

- [[source-stripe-api-payment-record-object#September 2026 Endive 3D Secure versions on Payment Records]] — 2026-09-30.endive reference. Dated Payment Record and Payment Attempt Record 3D Secure versions.

- [[source-stripe-api-customers-object#September 2026 Endive additional shared Customer fields]] — 2026-09-30.endive reference. Dated cross-account Customer fields with separate update and readback scope.

- [[source-stripe-api-accounts-object#September 2026 Endive Accounts address diagnostics]] — 2026-09-30.endive reference. Dated address validation diagnostics for Accounts v1 and v2.

- [[raw/stripe-changelog-endive-2026-09-30-adds-a-new-outcome-type-for-rerouted-bank-payments-to-payment-evaluations-2026-11-07]] — 2026-09-30.endive reference. Dated Payment Evaluation rerouted outcome for bank payments.

- [[source-stripe-api-payment-record-object#September 2026 Endive Link card wallet details on Payment Records]] — 2026-09-30.endive reference. Dated Link wallet details on card payment records.

- [[source-stripe-api-payment-record-object#September 2026 Endive MoMo payment record details]] — 2026-09-30.endive reference. Dated MoMo PaymentRecord and PaymentAttemptRecord details.

- [[source-stripe-bancontact#September 2026 Endive Bancontact Checkout off-session reuse]] — 2026-09-30.endive reference. Dated Checkout setup and separate generated SEPA Direct Debit.

- [[source-stripe-decline-codes#September 2026 Endive granular BLIK decline codes]] — 2026-09-30.endive reference. Dated BLIK decline descriptions and API evidence.

- [[source-stripe-blik#September 2026 Endive BLIK recurring off-session payments]] — 2026-09-30.endive reference. Dated BLIK mandate and off-session readback and input boundaries.

- [[raw/stripe-changelog-endive-2026-09-30-card-present-and-interac-present-enum-values-for-allowed-payment-method-types-2026-11-07]] — 2026-09-30.endive reference. Dated card_present and interac_present allowlist enum support.

- [[source-stripe-subscriptions-invoices#September 2026 Endive Invoice Item invoicing rules clearing]] — 2026-09-30.endive reference. Dated Invoice Item Update clearing and separate deferred credit behavior.

- [[source-stripe-api-charges-object#September 2026 Endive Data Share Only authentication result]] — 2026-09-30.endive reference. Dated Data Share Only response scope and transaction date boundary.

- [[source-stripe-payment-intents#September 2026 Endive India pending mandate duplicate references]] — 2026-09-30.endive reference. Dated duplicate reference validation for pending India card mandates.

- [[source-stripe-api-charges-object#September 2026 Endive card Charge mandate expansion]] — 2026-09-30.endive reference. Dated Charge card-payment mandate expansion.

- [[source-stripe-swish-accept-payment#September 2026 Endive Swish QR expiry timestamp]] — 2026-09-30.endive reference. Dated Swish PaymentIntent QR display expiry and separate payment state.

- [[source-stripe-api-errors#September 2026 Endive failed Tax Calculation error]] — 2026-09-30.endive reference. Dated diagnostic error for named Tax Calculation request scopes.

- [[source-stripe-api-customer-portal-configurations-object#September 2026 Endive portal cancellation feedback options]] — 2026-09-30.endive reference. Dated cancellation feedback options and separate SDK scope.

- [[source-stripe-api-financial-connections-sessions-create#September 2026 Endive Financial Connections Session defaults]] — 2026-09-30.endive reference. Dated Financial Connections Session default settings.

- [[source-stripe-api-mandates-object#September 2026 Endive India card mandate details]] — 2026-09-30.endive reference. Dated India card mandate inactive reason readback.

- [[source-stripe-api-apps-installs#September 2026 Endive Apps Install API]] — 2026-09-30.endive reference. Dated App Install operations, filters and events.

- [[raw/stripe-changelog-endive-2026-09-30-invoice-items-proration-details-2026-11-07]] — 2026-09-30.endive reference. Dated Invoice Item credit proration attribution.

- [[source-stripe-api-invoices-object#September 2026 Endive Invoice uncollectible status detail]] — 2026-09-30.endive reference. Dated Invoice uncollectible response detail.

- [[raw/stripe-changelog-endive-2026-09-30-invoicing-rules-for-invoice-items-2026-11-07]] — 2026-09-30.endive reference. Dated Invoice Item invoicing rules and credit timing.

- [[source-stripe-api-payment-record-object#September 2026 Endive Link funding source groups on Payment Records]] — 2026-09-30.endive reference. Dated Link funding source group on Payment Record response resources.

- [[raw/stripe-changelog-endive-2026-09-30-new-radar-signals-for-payment-evaluations-2026-11-07]] — 2026-09-30.endive reference. Dated Radar signals for Payment Evaluations.

- [[raw/stripe-changelog-endive-2026-09-30-page-limit-validation-dispute-evidence-2026-11-07]] — 2026-09-30.endive reference. Dated API dispute evidence page-limit handling.

- [[raw/stripe-changelog-endive-2026-09-30-pause-on-payment-failure-2026-11-07]] — 2026-09-30.endive reference. Dated pause on payment failure and separate resume outcome.

- [[raw/stripe-changelog-endive-2026-09-30-pause-subscription-2026-11-07]] — 2026-09-30.endive reference. Dated subscription Pause release and separate Resume and Schedule Update routes.

- [[source-stripe-radar-multiprocessor#September 2026 Endive nullable Payment Evaluation scores]] — 2026-09-30.endive reference. Dated nullable Evaluation response score and scope.

- [[source-stripe-api-payment-intents-object#September 2026 Endive payment method type on payment failures]] — 2026-09-30.endive reference. Dated payment failure method-type readback and version scope.

- [[raw/stripe-changelog-endive-2026-09-30-payment-records-on-payment-intents-2026-11-07]] — 2026-09-30.endive reference. Dated PaymentIntent Payment Record response reference.

- [[source-stripe-paypay#September 2026 Endive PayPay API support]] — 2026-09-30.endive reference. Dated PayPay API and separately scoped Connect capabilities.

- [[source-stripe-api-financial-connections-accounts-object#September 2026 Endive account number pending and expired states]] — 2026-09-30.endive reference. Dated tokenized account-number status and separate account link scope.

- [[source-stripe-api-accounts-object#September 2026 Endive platform account rejection reasons]] — 2026-09-30.endive reference. Dated distinction between platform and Stripe account rejection.

- [[source-stripe-subscriptions-billing-cycle#September 2026 Endive polymorphic subscription billing cycle anchor]] — 2026-09-30.endive reference. Dated subscription Update and Invoice Preview billing cycle anchor inputs.

- [[source-stripe-api-balance-transactions-object#September 2026 Endive Issuing dispute provisional credit transaction types]] — 2026-09-30.endive reference. Dated balance transaction types for Issuing dispute provisional credits.

- [[source-stripe-billie#September 2026 Endive Billie reference and company details]] — 2026-09-30.endive reference. Dated Billie reference and company details API scope.

- [[source-stripe-api-v2-core-accounts-object#September 2026 Endive Accounts v2 rejected capability status]] — 2026-09-30.endive reference. Dated stable Accounts v2 capability status, rejection details and listed events.

- [[raw/stripe-changelog-endive-2026-09-30-remove-payment-method-types-checkout-sessions-2026-11-07]] — 2026-09-30.endive reference. Dated Checkout Session payment method types migration.

- [[source-stripe-payto#September 2026 Endive removed PayTo fields]] — 2026-09-30.endive reference. Dated PayTo field removal and migration scope.

- [[source-stripe-api-v2-core-account-links-create#September 2026 Endive Account Link configurations removal]] — 2026-09-30.endive reference. Dated Account Link configurations migration and separate errors.

- [[raw/stripe-changelog-endive-2026-09-30-removes-the-payment-method-types-parameter-from-payment-intents-and-setup-intents-2026-11-07]] — 2026-09-30.endive reference. Dated PaymentIntent and SetupIntent payment method types migration.

- [[source-stripe-api-financial-connections-sessions-create#September 2026 Endive Financial Connections country filter rename]] — 2026-09-30.endive reference. Dated Financial Connections Session country filter request and object coverage.

- [[source-stripe-payment-records#September 2026 Endive canceled payment reporting]] — 2026-09-30.endive reference. Dated cancellation reporting scopes and nested canceled timestamp.

- [[source-stripe-api-reserve-release-object#September 2026 Endive Reserve Release reason]] — 2026-09-30.endive reference. Dated Reserve Release reason readback.

- [[source-stripe-api-treasury-received-credits-object#September 2026 Endive Treasury Received Credit RTP network]] — 2026-09-30.endive reference. Dated Treasury v1 RTP network readback and separate simulator scope.

- [[source-stripe-satispay#September 2026 Endive Satispay Accounts v2 capability]] — 2026-09-30.endive reference. Dated Satispay Accounts v2 capability input, readback and events.

- [[source-stripe-subscriptions-pending-updates#September 2026 Endive scheduled subscription cancellation]] — 2026-09-30.endive reference. Dated scheduled cancellation and pending update boundaries.

- [[source-stripe-sepa-debit#September 2026 Endive SEPA Debit Accounts settings]] — 2026-09-30.endive reference. Dated SEPA Debit Accounts v1 and v2 settings mapping.

- [[source-stripe-sequra#September 2026 Endive SeQura API support]] — 2026-09-30.endive reference. Dated SeQura API support and separate eligibility.

- [[source-stripe-api-reserve-plan-object#September 2026 Endive settlement reserves]] — 2026-09-30.endive reference. Dated settlement Reserve Plan, Hold and Release resource changes.

- [[source-stripe-api-accounts-object#September 2026 Endive eventually due requirement errors]] — 2026-09-30.endive reference. Dated Account, Person and Capability requirement errors.

- [[raw/stripe-changelog-endive-2026-09-30-standalone-3ds-2026-11-07]] — 2026-09-30.endive reference. Dated Standalone 3DS release and separate payment boundary.

- [[source-stripe-api-tax-rates-object#September 2026 Endive new Stripe Tax types]] — 2026-09-30.endive reference. Dated tax type enum additions across listed resources.

- [[source-stripe-api-tax-location-object#September 2026 Endive ticket sales Tax Location]] — 2026-09-30.endive reference. Dated ticket-sales Tax Location and separate line and registration fields.

- [[source-stripe-api-mandates-object#September 2026 Endive inactive India card mandate readback]] — 2026-09-30.endive reference. Dated India card mandate visibility with inactive status.

- [[source-stripe-api-v2-core-events-event-types#September 2026 Endive thin events for v1 resources]] — 2026-09-30.endive reference. Dated general availability and named v1 resource thin events.

- [[source-stripe-subscriptions-trial-offers#September 2026 Endive Trial Offers general availability]] — 2026-09-30.endive reference. Dated Trial Offers API scope and separate subscription behavior.

- [[source-stripe-api-account-reject#September 2026 Endive Account Reject reason migration]] — 2026-09-30.endive reference. Versioned Account Reject request reasons and their related Account object history.

- [[source-stripe-api-treasury-inbound-transfers-object#September 2026 Endive Treasury ACH return codes]] — 2026-09-30.endive reference. Dated v1 Treasury ACH return-code fields across inbound and outbound object types.

- [[source-stripe-api-charges-object#September 2026 Endive card Charge network response ECI]] — 2026-09-30.endive reference. Versioned card Charge network ECI response path and network boundary.

#### 2026-09-30.endive Stripe.js change notes

- [[source-stripe-checkout-elements-quickstart#September 2026 Endive Stripe.js Checkout canConfirm during updates]] — 2026-09-30.endive Stripe.js release. Dated hosted Checkout confirmation gating during pending updates.

- [[raw/stripe-changelog-endive-2026-09-30-deprecate-payment-request-button-2026-11-07]] — 2026-09-30.endive Stripe.js release. Dated hosted Payment Request Button deprecation and migration.

- [[source-stripe-finalize-payments-server#September 2026 Endive Stripe.js pending authorization UI]] — 2026-09-30.endive Stripe.js release. Dated hosted next-action authorization UI for MB WAY, Bizum and BLIK.

- [[raw/stripe-changelog-endive-2026-09-30-remove-elements-deferred-intent-payment-method-types-2026-11-07]] — 2026-09-30.endive Stripe.js release. Dated deferred-intent Elements payment method type option migration.

- [[source-stripe-collect-addresses#September 2026 Endive Stripe.js optional Checkout address validation]] — 2026-09-30.endive Stripe.js release. Dated empty versus provided optional Checkout address field validation.

- [[source-stripe-payment-element-billing-details#September 2026 Endive Stripe.js required billing details]] — 2026-09-30.endive Stripe.js release. Dated hosted Checkout confirmation billing-details validation.

### 2026-09-30.preview change notes

- [[source-stripe-payment-intents#September 2026 preview card-on-file usage indicators]] — 2026-09-30.preview reference. Dated card-on-file input and response evidence scopes.

- [[source-stripe-activity-logs#September 2026 preview Activity Logs authentication and money movement actions]] — 2026-09-30.preview reference. Dated Activity Logs action additions and separate access conditions.

- [[raw/stripe-changelog-endive-2026-09-30-adds-billing-evaluations-for-assessing-non-payment-abuse-risk-2026-11-07]] — 2026-09-30.preview reference. Dated Billing Evaluation preview and non-payment abuse assessment.

- [[source-stripe-api-changelog#September 2026 preview Global Payouts estimated network fee details]] — 2026-09-30.preview reference. Dated estimated network fees and separate settlement scope.

- [[raw/stripe-changelog-endive-2026-09-30-adds-reference-and-company-details-payment-method-options-for-billie-2026-11-07]] — 2026-09-30.preview reference. Dated preview Billie reference and company details options.

- [[source-stripe-api-customer-portal-sessions#September 2026 preview Customer Portal Session recovery]] — 2026-09-30.preview reference. Dated expired Customer Portal Session recovery and creation scope.

- [[raw/stripe-changelog-endive-2026-09-30-canada-financing-disclaimer-variant-for-capital-for-platforms-2026-11-07]] — 2026-09-30.preview reference. Dated Canadian Fundbox financing disclaimer discriminator.

- [[source-stripe-api-reserve-plan#September 2026 preview Reserve Plan listing access]] — 2026-09-30.preview reference. Dated Reserve Plan List access and scope.

- [[source-stripe-api-v2-money-management-financial-addresses#September 2026 preview Financial Address and Received Credit shapes]] — 2026-09-30.preview reference. Dated request and response shape migrations for two v2 resources.

- [[source-stripe-radar-account-risk-signals#September 2026 preview merchant and website Account Signals]] — 2026-09-30.preview reference. Dated Account Signal notification and retrieval scope.

- [[source-stripe-api-treasury-financial-accounts#September 2026 preview Financial Account insurance eligibility readback]] — 2026-09-30.preview reference. Dated opt-in Financial Account insurance eligibility response.

- [[raw/stripe-changelog-endive-2026-09-30-live-mode-indicator-for-fx-quotes-2026-11-07]] — 2026-09-30.preview reference. Dated FX Quote livemode on Create, Retrieve and List responses.

- [[source-stripe-api-v2-money-management-financial-addresses-credit#September 2026 preview Financial Address test-helper namespace migration]] — 2026-09-30.preview reference. Dated Financial Address sandbox test-helper namespace migration.

- [[source-stripe-api-changelog#September 2026 preview Adjustment flow and Money Management date filters]] — 2026-09-30.preview reference. Dated Adjustment flow enum and Money Management list date filters.

- [[raw/stripe-changelog-endive-2026-09-30-page-limit-validation-for-dispute-evidence-2026-11-07]] — 2026-09-30.preview reference. Dated preview dispute evidence page-limit validation.

- [[source-stripe-api-changelog#September 2026 preview Payout Method usage eligibility and Vault errors]] — 2026-09-30.preview reference. Dated Payout Method usage flags, archival migration and Vault errors.

- [[source-stripe-api-v2-core-accounts-object#September 2026 preview Accounts v2 rejected capability status]] — 2026-09-30.preview reference. Dated preview Accounts v2 capability status, rejection details and listed events.

- [[source-stripe-paypay#September 2026 preview PayPay capture method parameter removal]] — 2026-09-30.preview reference. Dated PayPay capture-method request migration.

- [[source-stripe-api-tax-registrations-create#September 2026 preview IGIC registration outside Spain]] — 2026-09-30.preview reference. Dated registration type removal for non-Spain EU countries.

- [[source-stripe-api-v2-money-management-inbound-transfers-list#September 2026 preview Inbound Transfer history and list date filters]] — 2026-09-30.preview reference. Dated history readback and Inbound Transfer and Received Credit List filter changes.

- [[source-stripe-disputes-responding#September 2026 preview dispute appeals]] — 2026-09-30.preview reference. Dated dispute appeal evidence, response and outcome scope.

- [[source-stripe-api-v2-core-events-event-types#September 2026 preview Treasury transaction pointer on Money Management events]] — 2026-09-30.preview reference. Dated Treasury v1 pointer on named Money Management v2 event payloads.

- [[source-stripe-subscriptions-trial-offers#September 2026 preview Trial Offer archiving and trial-end behavior]] — 2026-09-30.preview reference. Dated Trial Offer lifecycle and parser migration.

- [[source-stripe-api-checkout-sessions-update#September 2026 preview Checkout PaymentIntent data updates]] — 2026-09-30.preview reference. Dated Checkout Session Update PaymentIntent fields and state boundary.

- [[raw/stripe-changelog-endive-2026-09-30-updating-financial-address-request-and-response-structure-2026-11-07]] — 2026-09-30.preview reference. Exact narrower Financial Address Create request and binding reference.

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

- [[source-stripe-api-checkout-sessions-object#August 2022 Checkout PaymentIntent creation timing]] — 2022-08-01 reference. August 2022 payment-mode Checkout PaymentIntent creation timing.

- [[source-stripe-api-issuing-cards#August 2022 physical Issuing Card shipping test helpers]] — 2022-08-01 reference. August 2022 test-mode physical Issuing shipping status endpoints.

- [[source-stripe-api-accounts-object#August 2022 invalid terms acceptance error]] — 2022-08-01 reference. Historical Account terms-acceptance error code.

- [[raw/stripe-changelog-2022-08-01-removes-default-currency-customer-object-2026-11-07]] — 2022-08-01 reference. Historical removal of Customer default currency.

- [[raw/stripe-changelog-2022-08-01-removes-include-require-value-invoices-2026-11-07]] — 2022-08-01 reference. Create Invoice pending item enum removal and historical exclude default.

- [[raw/stripe-changelog-2022-08-01-removes-setupintent-checkout-session-2026-11-07]] — 2022-08-01 reference. Historical Checkout Session SetupIntent timing.

- [[source-stripe-api-checkout-sessions-create#August 2022 Checkout shipping rates parameter migration]] — 2022-08-01 reference. August 2022 Create Checkout Session shipping_rates to shipping_options migration.

- [[source-stripe-api-checkout-sessions-create#August 2022 Checkout coupon parameter migration]] — 2022-08-01 reference. Historical Checkout coupon location migration.

- [[raw/stripe-changelog-2022-08-01-replaces-line-item-create-checkout-session-2026-11-07]] — 2022-08-01 reference. Checkout Session line item creation.

- [[raw/stripe-changelog-2022-08-01-updates-shipping-property-checkout-session-2026-11-07]] — 2022-08-01 reference. Checkout Session shipping property migration.

- [[raw/stripe-changelog-2022-11-15-2026-11-07]] — 2022-11-15 reference. Release navigation and dated change classifications.

- [[source-stripe-api-errors#November 2022 PaymentIntent and PaymentMethod failure codes]] — 2022-11-15 reference. November 2022 payment-method-specific decline codes.

- [[raw/stripe-changelog-2022-11-15-adds-decline-codes-setupintent-2026-11-07]] — 2022-11-15 reference. Archived change note on adds new decline codes to the SetupIntent API.

- [[source-stripe-api-accounts-object#November 2022 legal entity structure mismatch diagnostic]] — 2022-11-15 reference. November 2022 Account requirements legal entity structure diagnostic.

- [[raw/stripe-changelog-2022-11-15-deprecates-charges-auto-expand-2026-11-07]] — 2022-11-15 reference. Historical Charge refund automatic expansion.

- [[source-stripe-api-payment-intents-object#November 2022 PaymentIntent charges field removal]] — 2022-11-15 reference. November 2022 PaymentIntent charges and latest_charge field migration.

### 2023

- [[raw/stripe-changelog-2023-08-16-2026-11-07]] — 2023-08-16 reference. Release navigation and dated change classifications.

- [[source-stripe-api-accounts-object#August 2023 Account director verification error]] — 2023-08-16 reference. August 2023 director-verification requirements error.

- [[source-stripe-automatic-payment-methods#August 16, 2023 automatic payment methods changelog]] — 2023-08-16 reference. August 2023 automatic payment methods, redirect and confirmation conditions.

- [[raw/stripe-changelog-2023-08-16-klarna-payment-failure-error-code-2026-11-07]] — 2023-08-16 reference. Archived change note on adds specific error codes for failed Klarna payments.

- [[raw/stripe-changelog-2023-08-16-no-cost-orders-checkout-session-2026-11-07]] — 2023-08-16 reference. No-cost Checkout orders and version scope.

- [[source-stripe-api-payment-methods-object#August 2023 platform-scoped bank PaymentMethod fingerprints]] — 2023-08-16 reference. August 2023 platform-viewer fingerprint scope for five bank PaymentMethods.

- [[raw/stripe-changelog-2023-10-16-2026-11-07]] — 2023-10-16 reference. Release navigation and dated change classifications.

- [[raw/stripe-changelog-2023-10-16-adds-account-requirement-error-accounts-2026-11-07]] — 2023-10-16 reference. Historical Account requirement error.

- [[source-stripe-api-accounts-update#October 2023 Account statement descriptor defaults]] — 2023-10-16 reference. October 2023 Account descriptor and card prefix defaulting.

### 2024

- [[raw/stripe-changelog-2024-04-10-2026-11-07]] — 2024-04-10 reference. Release navigation and dated change classifications.

- [[raw/stripe-changelog-2024-04-10-automatic-sync-default-paymentintents-2026-11-07]] — 2024-04-10 reference. Historical PaymentIntent automatic_async default.

- [[raw/stripe-changelog-2024-04-10-renames-features-attribute-product-object-2026-11-07]] — 2024-04-10 reference. Archived change note on renames the features attribute of the Product object.

- [[source-stripe-api-invoices-object#April 2024 Invoice rendering field migration]] — 2024-04-10 reference. April 2024 Invoice rendering field rename.

- [[raw/stripe-changelog-2024-06-20-2026-11-07]] — 2024-06-20 reference. Release navigation and dated change classifications.

- [[source-stripe-api-capabilities-object#June 2024 Capability disabled reason additions]] — 2024-06-20 reference. June 2024 Capability requirements disabled_reason enum additions.

- [[raw/stripe-changelog-2024-06-20-adds-enum-fuel-units-issuing-2026-11-07]] — 2024-06-20 reference. Archived change note on adds enum values for fuel units.

- [[raw/stripe-changelog-2024-06-20-adds-enum-request-history-reasons-issuing-2026-11-07]] — 2024-06-20 reference. Archived change note on adds new enum values for request history reasons.

- [[raw/stripe-changelog-2024-06-20-deprecates-alphanumeric-id-issuing-2026-11-07]] — June 2024 archived Issuing Authorization `alphanumeric_id` deprecation and alternative identifier fields.

- [[source-stripe-api-capabilities#June 2024 bank transfer capability migration]] — 2024-06-20 reference. June 2024 Connect bank transfer capability migration.

- [[raw/stripe-changelog-2024-06-20-removes-undocumented-fleet-fields-issuing-2026-11-07]] — 2024-06-20 reference. Issuing Transaction purchase-details fleet fields.

- [[raw/stripe-changelog-2024-06-20-removes-undocumented-fuel-fields-issuing-2026-11-07]] — June 2024 archived Issuing fuel-field removals. The prose points to `_decimal` replacements, while the REST table also lists `volume_decimal` as removed.

- [[raw/stripe-changelog-2024-06-20-renames-fuel-attribute-authorization-object-2026-11-07]] — 2024-06-20 reference. Archived change note on renames a fuel attribute of the Authorization object.

- [[source-stripe-api-issuing-transactions-object#June 2024 Issuing Transaction purchase details]] — 2024-06-20 reference. June 2024 Issuing Transaction purchase-details field migration.

## Related Pages

- [[stripe|Stripe]]
- [[source-stripe-api-versions|How API versioning works]]
- [[source-stripe-api-versioning|November 2026 Stripe API Versioning by Client]]
- [[source-stripe-api-tour|Stripe API Tour for operation evidence]]
- [[source-stripe-payment-element|Stripe Payment Element for browser Stripe.js integration]]
- [[stripe-node-sdk|Stripe Node SDK package history]]
- [[stripe-subscriptions-trial-offers|Stripe Trial Offers]]

## Raw Sources

- [[raw/stripe-changelog-dahlia-2026-08-26-disable-payout-methods-2026-11-07|August 26, 2026 preview Payout Method disable and re-enable changelog]]
- [[raw/stripe-changelog-dahlia-2026-08-26-updates-v2-payout-method-and-vault-bank-account-resources-2026-11-07|August 2026 preview Payout Method and Vault bank credentials]]
- [[raw/stripe-changelog-endive-2026-09-30-adds-network-fee-details-to-estimated-fees-2026-11-07|September 2026 preview Global Payouts estimated network fee details]]
- [[raw/stripe-changelog-endive-2026-09-30-opens-adjusted-flow-type-enum-and-changes-date-filtering-syntax-2026-11-07|September 2026 preview Adjustment flow and Money Management date filters]]
- [[raw/stripe-changelog-endive-2026-09-30-pre-ga-upgrades-v2-poms-2026-11-07|September 2026 preview Payout Method usage eligibility and Vault errors]]
- [[raw/stripe-changelog-dahlia-2026-06-24-received-debits-failure-reason-enum-capability-inactive-2026-11-07|June 2026 preview Received Debit inactive capability changelog]]
- [[raw/stripe-changelog-dahlia-2026-06-24-under-review-status-events-for-outbound-payments-and-transfers-2026-11-07|June 2026 preview outbound internal review changelog]]
- [[raw/stripe-changelog-dahlia-2026-07-29-change-us-bank-account-to-optional-on-received-debit-bank-transfer-to-enable-additional-bank-transfer-types-2026-11-07|July 2026 preview Received Debit bank transfer credential compatibility changelog]]
- [[raw/stripe-changelog-clover-2026-02-25-payout-method-bank-account-identification-2026-11-07|February 25, 2026 preview Payout Method bank account identification changelog]]
- [[raw/stripe-changelog-clover-2026-02-25-transaction-flow-nullable-2026-11-07|February 25, 2026 preview Money Management Transaction flow nullability changelog]]
- [[raw/stripe-changelog-dahlia-2026-03-25-adds-description-and-counterparty-to-transactions-2026-11-07|March 25, 2026 preview Money Management Transaction description and counterparty changelog]]
- [[raw/stripe-changelog-dahlia-2026-03-25-elements-update-returns-promise-2026-11-07|March 2026 Dahlia Stripe.js Elements update changelog]]
- [[raw/stripe-changelog-dahlia-2026-03-25-multicurrency-v2-payout-methods-2026-11-07|March 2026 preview multicurrency v2 Payout Methods changelog]]
- [[raw/stripe-changelog-dahlia-2026-03-25-payout-method-restricted-property-2026-11-07|March 2026 preview Payout Method restricted property changelog]]
- [[raw/stripe-changelog-dahlia-2026-04-22-adds-workflows-api-with-programmatic-invocation-2026-11-07|April 2026 preview Workflows API invocation changelog]]
- [[raw/stripe-changelog-dahlia-2026-04-22-transaction-categories-flow-specific-reversal-types-2026-11-07|April 2026 Money Management transaction categories changelog]]
- [[raw/stripe-changelog-clover-2025-10-29-crypto-wallet-errors-2026-11-07|October 29, 2025 preview Outbound Setup Intent crypto wallet errors changelog]]
- [[raw/stripe-changelog-clover-2025-10-29-list-bank-accounts-2026-11-07|October 29, 2025 preview Core Vault bank account listing changelog]]
- [[raw/stripe-changelog-clover-2025-10-29-microdeposits-us-bank-accounts-2026-11-07|October 29, 2025 preview Core Vault US Bank Account microdeposits changelog]]
- [[raw/stripe-changelog-clover-2025-12-15-cross-border-payouts-new-countries-2026-11-07|December 15, 2025 preview Global Payouts cross-border recipient countries changelog]]
- [[raw/stripe-changelog-clover-2025-12-15-generic-error-types-payout-methods-2026-11-07|December 15, 2025 preview Payout Method errors changelog]]
- [[raw/stripe-changelog-clover-2026-01-28-alternative-reference-field-2026-11-07|January 28, 2026 preview external credential references changelog]]
- [[raw/stripe-changelog-clover-2026-01-28-card-payout-methods-fingerprint-property-2026-11-07|January 28, 2026 preview card Payout Method fingerprint changelog]]
- [[raw/stripe-changelog-clover-2026-01-28-outbound-setup-intents-error-codes-2026-11-07|January 2026 preview Outbound Setup Intent error codes changelog]]
- [[raw/stripe-changelog-basil-2025-04-30-adds-support-for-global-payouts-2026-11-07|April 30, 2025 Global Payouts preview launch changelog]]
- [[raw/stripe-changelog-basil-2025-06-30-enhance-money-management-apis-2026-11-07|June 30, 2025 Money Management v2 preview migration changelog]]
- [[raw/stripe-changelog-basil-2025-07-30-add-financial-address-requirement-2026-11-07|July 30, 2025 Money Management v2 financial address requirement changelog]]
- [[raw/stripe-changelog-2026-11-07|Stripe API Changelog, captured November 7, 2026]]

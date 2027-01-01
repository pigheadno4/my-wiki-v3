---
title: "Stripe API: Charge Object"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/api/charges/object"
raw_files:
  - "stripe-changelog-endive-2026-09-30-view-network-response-eci-on-card-charges-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-data-share-only-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-expand-mandate-on-card-payments-details-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-06-24-card-payment-method-details-transaction-link-id-2026-11-07.md"
  - "stripe-changelog-clover-2026-02-25-terminal-reader-and-location-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-03-25-adds-tempo-network-enum-for-crypto-payments-2026-11-07.md"
  - "stripe-changelog-basil-2025-08-27-terminal-paynow-api-2026-11-07.md"
  - "stripe-changelog-basil-2025-08-27-transaction-id-2026-11-07.md"
  - "stripe-changelog-clover-2025-10-29-crypto-network-solana-2026-11-07.md"
  - "stripe-changelog-basil-2025-07-30-add-cashapp-transaction-id-to-charges-2026-11-07.md"
  - "stripe-changelog-acacia-2024-12-18-charge-display-network-transaction-id-2026-11-07.md"
  - "stripe-changelog-acacia-2024-12-18-charge-pm-details-2026-11-07.md"
  - "stripe-changelog-acacia-2025-01-27-charge-outcome-advice-code-2026-11-07.md"
  - "stripe-changelog-acacia-2025-01-27-paypal-country-2026-11-07.md"
  - "stripe-changelog-acacia-2024-09-30-buyer-id-blik-2026-11-07.md"
  - "stripe-api-charges-object-2026-11-07.md"
tags: [stripe, charges, payment-intents, refunds, connect]
---

## Overview

The November 7, 2026 [[stripe]] API reference documents the `charge` object. Its nullable `payment_intent` field identifies the associated PaymentIntent when one exists. Charge `status` can be `succeeded`, `pending` or `failed` (raw lines 95–104, 172–182 and 222–227). See [[stripe-payment-intents]] for the associated Intent and [[source-stripe-legacy-apis|Stripe Legacy APIs]] for the migration and Charge-reader routes.

## Authorization, capture, refunds and balance

- `paid: true` can mean successful authorization for later capture as well as a successful charge. For a Charge created without capture, `captured` shows whether it has since been captured. The intended `amount`, `amount_captured` and `amount_refunded` are separate minor-unit fields. Partial capture or refund can yield a smaller captured or refunded amount (raw lines 103–110, 130–131 and 172–173).
- `refunded` becomes true for a full refund and stays false for a partial refund. Request the refund list with `expand`. The nullable Charge `balance_transaction` describes the Charge's account-balance impact excluding refunds and disputes. `failure_balance_transaction` describes a reversal due to payment failure (raw lines 121–122, 148–149 and 199–203). See [[stripe-refunds]].

> [!warning] Contradiction
> The [November Charge object reference](../../raw/stripe-api-charges-object-2026-11-07.md#L202) describes `refunds` as an includable field omitted by default. The [November Refunds List description](../../raw/stripe-api-refunds-list-2026-11-07.md#L7) says the 10 most recent refunds are always available by default on a Charge. The captured descriptions conflict and leave default response behavior unresolved. See [[source-stripe-refunds#November 2026 List Refunds API]].

- Nullable `failure_code`, `failure_message` and `outcome` cover failure or acceptance diagnostics (raw lines 151–155 and 169–170). See [[stripe-declines]] for interpretation.

- [[source-stripe-api-refunds-object]] — Refund object semantics and the dedicated API routes for refund enumeration.

- [[raw/stripe-changelog-2013-02-13-disputes-tracked-stripe-fee-field-fee-total-2026-11-07]] — 2013-02-13 historical Stripe API change. Disputes on charges are now tracked through the stripe_fee field and included in the fee total.

- [[raw/stripe-changelog-2014-06-17-invoices-include-refunds-sublist-refunds-field-2026-11-07]] — 2014-06-17 historical Stripe API change. Charges now include a sublist of refunds through the refunds field.

- [[raw/stripe-changelog-2012-11-07-2026-11-07]] — Historical 2012-11-07 release navigator and linked change notes.

- [[raw/stripe-changelog-2014-06-17-2026-11-07]] — Historical 2014-06-17 release navigator and linked change notes.

- [[raw/stripe-changelog-2012-11-07-renames-disputed-field-charges-dispute-2026-11-07]] — The November Charge capture lists a `disputed` boolean (raw lines 145–146). This historical 2012 note names a `disputed` to `dispute` change (raw lines 9–13).

- [[source-stripe-disputes-api#Dispute object API reference]] — Separate November Dispute object reference.

- [[raw/stripe-changelog-2015-02-18-charges-have-source-field-accepts-source-card-2026-11-07]] — 2015-02-18 historical Stripe API note. Charges now have a source field that accepts a source or card.

- [[raw/stripe-changelog-2015-02-18-charges-succeed-have-succeeded-status-2026-11-07]] — 2015-02-18 historical Stripe API note. Charges that succeed now have a succeeded status.

- [[raw/stripe-changelog-2015-09-23-charges-support-offset-list-pagination-source-2026-11-07]] — September 2015 archived List Charges rule requiring a source-type filter when using the deprecated `offset` parameter.

- [[raw/stripe-changelog-2015-09-23-listing-charges-includes-payments-funding-sources-2026-11-07]] — 2015-09-23 historical Stripe API note. Listing all charges now includes payments from all funding sources.

- [[raw/stripe-changelog-2017-02-14-charges-specify-dispute-associated-transaction-2026-11-07]] — 2017-02-14 historical Stripe API note. Charges now specify the ID for the dispute associated with a transaction, which can be expanded.

- [[raw/stripe-changelog-2017-02-14-charges-specify-rule-blocking-transaction-2026-11-07]] — 2017-02-14 historical Stripe API note. Charges now specify the ID for the rule blocking a transaction, which can be expanded.

- [[raw/stripe-changelog-2019-02-19-changes-statement-descriptor-behaviors-charges-2026-11-07]] — 2019-02-19 archived Stripe API reference. Charge statement descriptor composition.

- [[raw/stripe-changelog-2020-08-27-updates-3d-scure-charge-object-2026-11-07]] — 2020-08-27 archived Stripe API reference. Historical removal of old Charge and SetupAttempt 3D Secure fields.

- [[raw/stripe-changelog-2022-08-01-adds-3d-secure-exemption-charges-2026-11-07]] — 2022-08-01 archived Stripe API reference. Charge 3D Secure exemption evidence.

- [[raw/stripe-changelog-2022-11-15-deprecates-charges-auto-expand-2026-11-07]] — 2022-11-15 reference. Historical Charge refund automatic expansion.

- [[source-stripe-refunds#March 2025 Basil partial capture and cancellation refund changes]] — 2025-03-31.basil reference. Partial capture and cancellation Refund, Charge, balance and event changes.

### January 2025 Acacia Charge outcome and error advice codes

The `2025-01-27.acacia` changelog adds an enumerated `advice_code` to `Charge.outcome` to help integrations decide how to proceed after an unsuccessful transaction. The REST table also adds `advice_code` to `Invoice.last_finalization_error`, `PaymentIntent.last_payment_error`, `SetupAttempt.setup_error`, `SetupIntent.last_setup_error` and `StripeError` (changelog raw lines 5–22, 71–78).

See [[source-stripe-api-errors#Declines and diagnostic fields|REST API Errors]] for separately documented error fields and the [[source-stripe-api-errors#December 2024 Acacia network advice and decline codes|December network-code change]] for the two network fields. Python and PHP list different binding surfaces. The January note does not enumerate advice values or give a retry schedule or field-population guarantee (changelog raw lines 24–67).

## Detail locators

- Connect application fees, behalf-of account, transfer references and grouping appear on raw lines 112–119, 166–167, 211–212 and 229–236.
- The test-mode card example shows a captured, successful Charge with no associated PaymentIntent (raw lines 9–93).

- [[raw/stripe-changelog-acacia-2024-09-30-card-interac-present-support-2026-11-07]] — 2024-09-30.acacia reference. Acacia card-present Interac branch.

- [[raw/stripe-changelog-acacia-2024-09-30-charges-klarna-payer-details-country-2026-11-07]] — 2024-09-30.acacia reference. Acacia Klarna payer country on Charge.

- [[raw/stripe-changelog-acacia-2024-09-30-displays-authorization-code-for-charges-2026-11-07]] — Acacia archived card-only Charge `payment_method_details.card.authorization_code` path.

- [[raw/stripe-changelog-acacia-2024-09-30-adds-offline-details-card-present-paymentmethods-2026-11-07]] — Acacia card_present wallet-detail note behind an offline-themed URL. The REST rows cover Charge, PaymentMethod, and ConfirmationToken.

- [[raw/stripe-changelog-clover-2025-09-30-crypto-cash-value-2026-11-07]] — 2025-09-30.clover reference. The dated Charge payment_method_details.crypto.token_currency enum adds cash.

- [[source-stripe-ideal#November 2025 Clover iDEAL transaction ID]] — 2025-11-17.clover reference. Dated iDEAL transaction ID readback and operation matrix.

- [[source-stripe-industry-metadata#November 2025 preview industry fields for cards and Klarna]] — 2025-11-17.preview reference. Dated industry metadata request and response scope for cards and Klarna.

- [[source-stripe-bank-debits#December 2025 Clover expected bank debit date fields]] — 2025-12-15.clover reference. Dated expected debit date readback for supported bank debits.

- [[raw/stripe-changelog-dahlia-2026-08-26-adds-funding-source-group-property-for-link-payments-2026-11-07]] — 2026-08-26.dahlia reference. Dated Link Charge funding source group readback.

- [[raw/stripe-changelog-dahlia-2026-08-26-adds-funding-source-group-property-to-link-wallet-payments-on-card-charges-2026-11-07]] — 2026-08-26.dahlia reference. Dated Link wallet funding source group on card Charges.

- [[source-stripe-payment-intents#September 2026 preview card-on-file usage indicators]] — 2026-09-30.preview reference. Dated card-on-file input and response evidence scopes.

- [[source-stripe-api-mandates-object#September 2026 Endive inactive India card mandate readback]] — 2026-09-30.endive reference. Dated India card mandate visibility with inactive status.

### September 2024 Acacia BLIK buyer ID

The `2024-09-30.acacia` changelog adds `buyer_id` to `Charge.payment_method_details.blik` as a returned field for tracking or identifying the payer of a BLIK payment. The REST change points to the Charge object. The note gives no request parameter, identifier format or uniqueness scope across accounts or merchants (Changelog raw lines 5–17 and 59–66).

Python, Java, Node.js, Go and .NET list binding additions. Ruby and PHP list no binding change, with package upgrade instructions given separately (Changelog raw lines 19–55 and 70–143). See [[source-stripe-blik#Customer payment and eligibility|BLIK payment and eligibility]] for the separate payment flow.

### December 2024 Acacia Charge network transaction ID

The `2024-12-18.acacia` changelog adds `network_transaction_id` to Charge to match a Stripe transaction to its card-network identifier. The Impact section says successful Visa, Mastercard, Amex, Discover and Cartes Bancaires transactions have the identifier. Declined transactions and card validations omit the property. Successful transactions for other card brands return it as `null` (changelog raw lines 5–21, 65–72).

The property link in the prose points to the `interac_present` detail anchor, while the REST table names Charge without a nested path. This release note leaves the exact common JSON location for all named brands unresolved. See the [[source-stripe-api-changelog#Named release families and preview companions|API changelog]] for version navigation.

### June 2026 Dahlia Mastercard and Maestro Charge transaction link ID

The June 24, 2026 Dahlia changelog adds `Charge.payment_method_details.card.transaction_link_id` for Mastercard and Maestro. These networks assign the identifier to link related transactions. When the financial network supplies it in the authorization response, Stripe returns it as a string of up to 22 characters. Otherwise the field returns `null`. The REST change table names the Charge object and the direct REST upgrade uses `Stripe-Version: 2026-06-24.dahlia` (changelog raw lines 9–21 and 67–74).

Stripe describes using the field alongside the [[#December 2024 Acacia Charge network transaction ID|existing network transaction ID]] for reconciliation or linking. This change documents returned data and leaves write inputs, historical backfill and cross-merchant uniqueness unspecified. See [[source-stripe-mastercard-tlid#Key Details|Mastercard TLID guide]] and [[cit-mit#Mastercard TLID (2026)|CIT/MIT Mastercard TLID]] for the separate network guidance and [[source-stripe-api-changelog#Named release families and preview companions|API changelog]] for version navigation.

### December 2024 Acacia Amazon Pay and Revolut Pay funding details

The `2024-12-18.acacia` changelog adds `funding` to `Charge.payment_method_details.amazon_pay` and `.revolut_pay`. The Impact section scopes the underlying card details to payments funded with a card. Stripe points to Dashboard **Events and logs** or the [[source-stripe-api-payment-intents-object#State and diagnostics|expanded `latest_charge` on the PaymentIntent]] to view them (changelog raw lines 5–21, 63–70).

The added field belongs to Charge payment-method details. The note does not specify its nested card field list or details for other funding sources (changelog raw lines 9–21).

### January 2025 Acacia PayPal buyer country

The `2025-01-27.acacia` changelog adds PayPal buyer country to the returned Charge `payment_method_details.paypal.country` and [[source-stripe-api-payment-methods-object#Overview|PaymentMethod]] `paypal.country`. PayPal supplies it where supported at authorization or settlement. The merchant cannot set or mutate it. Stripe describes reading it from a customer’s PayPal PaymentMethod or a transaction paid with PayPal. (Changelog raw lines 5–19 and 67–76.)

The REST change table additionally lists ConfirmationToken `payment_method_preview.paypal.country`; the overview’s retrieval examples are limited to PaymentMethod and Charge. The note gives no universal availability or guarantee of which lifecycle moment supplies the value. See the [[source-stripe-paypal-accept-payment|PayPal acceptance guide]] for the payment flow and the [[source-stripe-api-changelog#Named release families and preview companions|Stripe API Changelog]] for release navigation. (Changelog raw lines 14–27.)

### July 2025 Basil Cash App Charge transaction ID

The `2025-07-30.basil` changelog adds `payment_method_details.cashapp.transaction_id` to the Charge response. Cash App assigns the identifier and Stripe exposes it to help match and reconcile transactions made through [[source-stripe-cash-app-pay#Overview|Cash App Pay]]. The note gives no format, nullability or population rules, backfill, or reconciliation procedure. (July raw lines 7–21.)

Ruby, Python, Java, Node.js, Go and .NET list an addition on their Cash App Charge details binding. The PHP section lists no SDK change. The direct REST upgrade used `Stripe-Version: 2025-07-30.basil`. (July raw lines 23–72.)

### August 2025 Basil Terminal PayNow Charge details

The August 27, 2025 Basil release adds returned `location` and `reader` fields under `Charge.payment_method_details.paynow`. The Impact section describes in-person PayNow on Terminal smart readers, and the REST table places the addition on the Charge object. See [[source-stripe-terminal-additional-payment-methods#Supported methods and readers|Terminal’s supported methods and readers]] for the separate acceptance guide.

Ruby, Python, Java, Node.js, Go, and .NET list corresponding Charge detail fields. The PHP SDK is marked unaffected in the Changes section. The direct API upgrade uses `Stripe-Version: 2025-08-27.basil`. The change note leaves field types, nullability, population rules, and which merchant or device can accept PayNow unspecified.

### February 2026 Clover Terminal reader and location details

The February 25, 2026 Clover changelog adds returned `location` and `reader` fields to Charge `payment_method_details.card_present` and `.interac_present`. The REST table also lists both branches on Payment Record and Payment Attempt Record. It lists only `card_present` in the generated-card details on PaymentMethod (`card.generated_from.payment_method_details.card_present`) and in the ConfirmationToken payment-method preview (`payment_method_preview.card.generated_from.payment_method_details.card_present`) (changelog raw lines 9–21).

The direct REST upgrade specifies `Stripe-Version: 2026-02-25.clover`. The change describes a transaction’s associated reader and location, with field types, expansion and population rules unspecified. See [[source-stripe-terminal-save-payment-details#Key Takeaways|Terminal saved payment details]] for the generated-card workflow and [[source-stripe-api-changelog#Named release families and preview companions|API changelog]] for version navigation (changelog raw lines 65–74).

### August 2025 Basil Charge payment-method transaction IDs

The August 27, 2025 Basil release adds `transaction_id` to the returned Charge under `payment_method_details.<method>`. The REST table names [[source-stripe-alma|Alma]] (`alma`), [[source-stripe-amazon-pay|Amazon Pay]] (`amazon_pay`), [[source-stripe-billie|Billie]] (`billie`), Kakao Pay (`kakao_pay`), Korean Cards (`kr_card`), Naver Pay (`naver_pay`), Payco (`payco`), Revolut Pay (`revolut_pay`), Samsung Pay (`samsung_pay`), and [[source-stripe-satispay|Satispay]] (`satispay`).

Each identifier comes from the payment method. Customers might see it and pass it to the merchant, who can use the Charge field to match the payment. Cash App is covered by the July change above. The August note leaves format, uniqueness, nullability, per-method population, backfill, and lookup endpoints unspecified.

Ruby, Python, Java, Node.js, Go, and .NET list the corresponding additions. The PHP SDK is marked unaffected in Changes. The direct API upgrade uses `Stripe-Version: 2025-08-27.basil`.

### October 2025 Clover Solana Charge network

The October 29, 2025 Clover changelog adds `solana` to the `Charge.payment_method_details.crypto.network` enum. The impact section describes accepting a payment originating from a Solana wallet through a PaymentMethod with `type=crypto`, and says the network field on a Charge created via Solana is `solana`. The REST change table places the value on the Charge response. The upgrade instructions pin `Stripe-Version: 2025-10-29.clover`.

The change describes a payment origin and a reported network. For supported tokens, network coverage and integration entry points in the separate guide capture, see [[source-stripe-stablecoin-payments|stablecoin payments]].

### March 2026 Dahlia Tempo crypto network

The March 25, 2026 Dahlia changelog adds `tempo` to the read-only `Charge.payment_method_details.crypto.network` enum. After a crypto payment completes, this value can indicate that the customer chose the Tempo blockchain. Stripe asks integrations that read payment method details to handle the added value. The direct REST upgrade uses `Stripe-Version: 2026-03-25.dahlia`.

The REST row also names `payment_method_details.crypto` on [[source-stripe-api-payment-record-object#Amounts and reporting|PaymentRecord]] and [[source-stripe-api-payment-attempt-record-object#Overview|PaymentAttemptRecord]]. All three resource labels in that row link to the Charge network fragment. The release leaves the two Record schemas and field-population timing unspecified, as well as request-side network selection and eligibility. See [[source-stripe-stablecoin-payments#Direct checkout tokens and networks|direct Checkout token and network coverage]] for the separate guide and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

### September 2026 Endive Data Share Only authentication result

The September 30, 2026 Endive changelog adds `data_share_only` to `payment_method_details.card.three_d_secure.result` on Charge, SetupAttempt, PaymentRecord, and PaymentAttemptRecord. Stripe describes the result as an issuer using 3D Secure Data Share Only mode, where cardholder data goes to the issuer to help inform its authorization decision (changelog raw lines 9–11 and 27–31).

For those transactions, Charge events such as `charge.succeeded` and `charge.captured` now include the `three_d_secure` object. Previously that object was `null` both for Data Share Only and for charges without 3DS. Update readers that branch on object presence or the enum value. Stripe limits the new readback to Data Share Only transactions **after September 30, 2026** (raw lines 13–23).

The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive` (raw lines 71–78). The capture gives no liability rule, authorization guarantee or complete event inventory. See [[source-stripe-sca-exemptions#Data Only|the separate Data Only guide]] and [[source-stripe-api-payment-record-object#March 2026 Dahlia Payment Record card nullability and 3D Secure|Payment Record 3DS readback]].

- [[source-stripe-api-charges-object#September 2026 Endive card Charge network response ECI]] — 2026-09-30.endive reference. Versioned card Charge network ECI response path and network boundary.

### September 2026 Endive card Charge network response ECI

The September 30, 2026 Endive REST changelog adds `payment_method_details.card.electronic_commerce_indicator` to the Charge (raw line 27). It holds the final ECI the network returned for supported Visa and Mastercard authorizations and is `null` when the network returns no ECI (line 9). Data is available for Charges starting June 10, 2026 (line 19). The direct REST upgrade instructions for requests without an SDK specify `Stripe-Version: 2026-09-30.endive` (lines 73–80, header at line 77).

The existing `payment_method_details.card.three_d_secure.electronic_commerce_indicator` reflects the 3D Secure data used in the authorization request. The final network value can differ from the request value, and interpretation varies by network. An authenticated ECI alone does not determine [[stripe-3d-secure#Liability Shift]] (lines 11–17). See also [[#September 2026 Endive Data Share Only authentication result]] for the separately documented authentication result.

### September 2026 Endive card Charge mandate expansion

In the September 30, 2026 Endive release, request `expand[]=payment_method_details.card.mandate` to return the full [[source-stripe-api-mandates-object#Payment permission and status|Mandate]] inline when a card Charge has an associated mandate. Without expansion, the field still returns the mandate ID when present or `null` otherwise. The REST table changes this Charge field from string to expandable Mandate (changelog raw lines 9–23).

The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive` (raw lines 69–76). The note gives no exact eligible operation list or result when expansion is requested without an association. It covers Charge card details. See [[source-stripe-api-expanding-objects#Paths and limits|general expansion paths and limits]].

## Raw Sources

- [[raw/stripe-changelog-endive-2026-09-30-view-network-response-eci-on-card-charges-2026-11-07|September 2026 Endive network response ECI changelog]]
- [[raw/stripe-changelog-endive-2026-09-30-data-share-only-2026-11-07|September 2026 Endive Data Share Only authentication result]]
- [[raw/stripe-changelog-endive-2026-09-30-expand-mandate-on-card-payments-details-2026-11-07|September 2026 Endive card Charge mandate expansion]]
- [[raw/stripe-changelog-dahlia-2026-06-24-card-payment-method-details-transaction-link-id-2026-11-07|June 2026 Dahlia Mastercard and Maestro Charge transaction link ID changelog]]
- [[raw/stripe-changelog-clover-2026-02-25-terminal-reader-and-location-2026-11-07|February 25, 2026 Clover Terminal reader and location readback changelog]]
- [[raw/stripe-changelog-dahlia-2026-03-25-adds-tempo-network-enum-for-crypto-payments-2026-11-07|March 2026 Dahlia Tempo crypto network changelog]]
- [[raw/stripe-changelog-basil-2025-08-27-terminal-paynow-api-2026-11-07|August 27, 2025 Basil Terminal PayNow Charge changelog]]
- [[raw/stripe-changelog-basil-2025-08-27-transaction-id-2026-11-07|August 27, 2025 Basil Charge payment-method transaction IDs changelog]]
- [[raw/stripe-changelog-clover-2025-10-29-crypto-network-solana-2026-11-07|October 29, 2025 Clover changelog for Solana stablecoin payments]]
- [[raw/stripe-changelog-basil-2025-07-30-add-cashapp-transaction-id-to-charges-2026-11-07|July 30, 2025 Basil Cash App Charge transaction ID changelog]]
- [[raw/stripe-changelog-acacia-2024-12-18-charge-display-network-transaction-id-2026-11-07|Charge network transaction ID, 2024-12-18.acacia]]
- [[raw/stripe-changelog-acacia-2024-12-18-charge-pm-details-2026-11-07|Amazon Pay and Revolut Pay Charge funding details, 2024-12-18.acacia]]
- [[raw/stripe-changelog-acacia-2025-01-27-charge-outcome-advice-code-2026-11-07|Charge outcome and error advice codes, 2025-01-27.acacia]]
- [[raw/stripe-changelog-acacia-2025-01-27-paypal-country-2026-11-07|January 2025 Acacia PayPal buyer country changelog]]
- [[raw/stripe-changelog-acacia-2024-09-30-buyer-id-blik-2026-11-07|BLIK payer identifier on Charge, API 2024-09-30.acacia]]
- [[raw/stripe-api-charges-object-2026-11-07|Charge object reference, 2026-11-07]]

---
title: "Stripe: PayTo Payments"
type: source
date_ingested: 2026-05-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/payto"
raw_files:
  - "stripe-payments-payto-2026-12-29.md"
  - "stripe-changelog-endive-2026-09-30-removed-payto-fields-2026-11-07.md"
  - "stripe-changelog-clover-2025-12-15-payto-2026-11-07.md"
  - "stripe-payments-payto-2026-11-07.md"
  - "stripe-payto-2025.md"
tags: [stripe, real-time-payments, payto, australia, aud, mandates, recurring, billing, connect, disputes]
---

## December 29, 2026 · PayTo payments

Stripe documents optional automatic retries for Australian PayTo payments that fail because of insufficient funds. Enable retries for recurring subscription invoices, one-off invoices or both, with up to 4 retries per failed payment within 30 calendar days of the original attempt.

- Check the seven prohibited MCCs and 15 prohibited terms-of-service categories alongside Stripe’s general business restrictions. Request access in Payment methods settings and complete additional identity verification before accepting payments.
- The profile lists Subscriptions, Setup Intents and Payment Intents with `setup_future_usage` as supported. It marks off-session payments unsupported with a private preview label. The retry instructions do not establish general off-session access or a Billing collection method.

On November 7, 2026, Stripe listed seven prohibited MCCs, named merchants and Connect platforms or marketplaces as account types, and marked off-session payments unsupported without a preview label or Billing retry instructions (lines 27–51, 176–191). On December 29, 2026, Stripe retained the seven codes, added 15 prohibited business-category rows, omitted the account-type row, explicitly listed Subscriptions, added the private preview label and documented insufficient-funds retries (lines 27–67, 192–213). Both captures retain the same domestic AUD limits and mandate requirements (November lines 61–75, 130–148 and December lines 77–91, 146–164).

Evidence — [[raw/stripe-payments-payto-2026-12-29|PayTo payments, December 29]] · December 29, 2026 lines 27–67 for eligibility, 77–91 for transaction limits, 146–180 for mandates and 192–213 for API support and Billing retries.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

PayTo (`payto`) is a real-time Australian payment method for one-time and recurring AUD payments. The November 7, 2026 overview specifies domestic coverage, Australian businesses and customers, and approval for eligible merchants and Connect platforms or marketplaces serving B2B or B2C. Request access in Payment methods settings and complete additional identity verification before accepting payments. Stripe can review an account after activation. The November **Account eligibility** and **Verification requirements** sections list the qualifications and seven prohibited merchant category codes.

A customer gives a PayID or their BSB and bank account number. Their bank typically sends a push notification or email to request mandate authorization. The customer authenticates and approves via mobile or online banking. Both dated overviews say Stripe typically reports the final payment status within 60 seconds after authorization. Confirm actual payment success from that result. Settlement follows the standard payout schedule.

## Transaction and bank limits

The November method minimum is AUD 0.50. The default per-transaction account limit is AUD 10,000. Approved accounts may accept up to the AUD 100,000 method maximum. The customer's bank can also apply its own mandate limits.

Both dated bank tables list 43 institutions. ANZ, CBA, Westpac and Macquarie reject mandates over AUD 25,000 and mandates with no maximum amount. Westpac separately declines ad hoc payments over AUD 1,000 for high-risk merchants. CBA may require call-center approval for high-risk mandates. PayTo tends to perform best with recurring payments and payments under AUD 1,000, with performance varying by bank, account type and payment frequency. Business bank account coverage is lower than individual-account coverage. See the dated raw tables for bank-specific details.

## Mandates

The customer authorizes the required mandate through their bank. The November overview says merchants need no separate legal mandate text for this method. Stripe automatically configures a one-off mandate for a fixed payment amount, `adhoc` cadence and one payment, starting at confirmation with no end date. Merchants can override the inferred `purpose` with a valid value.

For recurring collection, use the least permissive terms under `payment_method_options.payto.mandate_options`. The documented fields are `amount`, `amount_type`, `payment_schedule`, `purpose`, `start_date`, `end_date` and `payments_per_period`. A `fixed` mandate requires an amount the charge must equal. The default `maximum` allows charges at or below the stated amount. Set a ceiling because several banks reject mandates without one. The recurring cadence defaults to `adhoc`, the end date defaults to none, and the default is one payment per period except for an ad hoc cadence, where the default is no count limit. See the November **Mandate options** table for field-specific detail.

Retrieve the Mandate and inspect `payment_method_details.payto`. Detaching the PaymentMethod cancels the mandate. Customers can also revoke it using mobile banking or by contacting their bank.

- [[source-stripe-billing-subscriptions-payto-hosted-checkout]] — November hosted subscription mandate and separate sandbox payment and mandate outcomes.

## Refunds and disputes

Request full or partial refunds in the Dashboard or Refunds API within two years of the original payment. Multiple partial refunds can total up to the original payment. Customers typically receive funds in minutes, but some banks take several days. For payments made with PayID, `payment_method.billing_details.name` must match the bank-account name. A mismatch can cause the refund to fail. Check the refund in the Dashboard or retrieve the Refund and inspect its status.

The November profile supports full disputes only. Stripe deducts the disputed amount and associated fee from the Stripe balance and sends `charge.dispute.created` and `charge.dispute.closed`. Verify event signatures. PayTo disputes are final, with no merchant evidence or appeal path. If a customer agrees to return the funds after resolving the dispute with the merchant, the customer must make a new payment.

## Product support and off-session qualification

The May 6, 2026 guide documents Checkout Sessions, Payment Element or Direct API acceptance, Billing and Payment Links. In November, the PayTo profile lists full-page or embedded Checkout, Payment Links, Payment Element, Billing, Invoicing, Customer Portal, Radar and Connect. It marks Express Checkout Element, Payment Method Messaging Element, in-app payments, Managed Payments and Terminal unsupported. It marks manual, partial, multi- and over-capture unsupported. Enable PayTo in Payment methods settings for automatic front-end selection, or follow the separate acceptance guide when manually listing methods.

The November PayTo profile lists recurring payments, SetupIntents and Payment Intents with `setup_future_usage` as supported, with Off-session payments marked unsupported. The separate November [[source-stripe-payment-method-support|payment method support matrix]] lists PayTo future usage as supported. Its footnote says non-card and non-bank-debit methods that support `setup_future_usage` support `off_session` only. These dated entries leave the concrete off-session flow and Billing `charge_automatically` unresolved. Mandate authorization and the Billing product label alone establish neither outcome. See [[source-stripe-billing-subscriptions-payto-setup-intents#Subscription payment and the off-session boundary]] for the November subscription fixture with two explicit off-session request settings. The method profile above and the fixture leave general support and the actual Billing collection method unresolved.

- [[raw/stripe-billing-subscriptions-payto-2026-11-07]] — November PayTo subscription implementation selector.

- [[raw/stripe-billing-subscriptions-payto-variant-9d45a6ebe3-2026-11-07]] — PayTo Payment Intents variant navigator with alternate integration links.

- [[source-stripe-billing-subscriptions-payto-hosted-checkout]] — PayTo subscription guidance for hosted Checkout.

- [[raw/stripe-js-payment-intents-confirm-payto-payment-2026-11-07]] — November 2026 raw reference — Confirm a PayTo payment.

### December 2025 Clover PayTo API support

The December 15, 2025 Clover changelog calls PayTo a real-time method for one-time and recurring payments by Australian buyers to businesses in Australia. The REST table adds `payto_payments` on Accounts v1 Create, Update and returned `capabilities`. See [[#Connect and reconciliation|Connect and reconciliation]] for the separately captured capability-request guidance. The release does not establish a particular account's approval, a mandate result, automatic Billing collection or any off-session outcome. The later product and fixture qualifications above retain their own scope. (December changelog lines 9–21.)

The REST change table separately lists `payto` across these surfaces. (Lines 22–24.)

- PaymentIntent and SetupIntent Create, Update and Confirm `payment_method_data` and `payment_method_options`, and returned object options. PaymentMethod and PaymentMethodConfiguration have Create, Update and object entries. Charge, Mandate, Payment Attempt Record, Payment Record and Setup Attempt are readback entries. ConfirmationToken lists preview data and a test-helper creation input.
- Checkout Session Create method types and options and returned Session options. The same row groups PaymentIntent and SetupIntent exclusion labels and Payment Link Create, Update and object type labels. Several Intent labels share a Checkout Session Create exclusion anchor, and the Payment Link labels share a Create anchor.
- Invoice and Subscription Create, Update and object `payment_settings` options and method-type entries. The method-type labels all link to Invoice Update. The first `payto` row also reuses ConfirmationToken test-create and Customer payment-method List anchors for several differently labeled type entries. These labels and link destinations give a dated schema inventory without independent per-operation contracts.

The SDK tables map language-specific bindings and vary by surface. The direct REST upgrade uses `Stripe-Version: 2025-12-15.clover`. For navigation see [[stripe-real-time-payments#PayTo Details|PayTo in real-time payments]] and [[stripe-index#Stripe API changelog navigation|Stripe API changelog navigation]]. (Lines 26–98.)

### September 2026 Endive removed PayTo fields

The September 30, 2026 Endive changelog removes the `payto` request parameter and its `account_number`, `bsb_number`, and `pay_id` subfields from PaymentMethod Update. Previously the API accepted these fields with HTTP `200` and discarded the values. On the changed version, sending `payto` or any of `payto[account_number]`, `payto[bsb_number]`, or `payto[pay_id]` in an update to a PayTo PaymentMethod produces an error. Remove those inputs from update requests. `billing_details` and `metadata` remain editable, and the earlier non-persistence means this removal affects no stored values for those inputs (changelog raw lines 9–25).

The REST row names PaymentMethod Update, and the SDK tables list the corresponding update bindings. Direct REST requests use `Stripe-Version: 2026-09-30.endive` for the upgrade. The note leaves the error status and code unspecified. The December Clover inventory above describes the earlier API surface. Create, retrieval, and mandate behavior fall outside this removal (changelog raw lines 21–78).

## Connect and reconciliation

May lists direct charges, destination charges, and separate charges and transfers. Both overviews direct platforms to request the connected account's `payto_payments` capability through the Capabilities API for Express or non-Stripe-hosted dashboards.

In November, the customer’s bank statement includes the business name and payment reference. Text, order and truncation depend on the bank. For destination charges, the statement uses the platform identity if `on_behalf_of` is omitted and the connected account identity if it is set. Stripe provides no separate PayTo network transaction ID.

- [[source-stripe-payto#December 2025 Clover PayTo API support]] — 2025-12-15.clover reference. Dated PayTo API support and separate off-session and Connect scope.

## Related

- [[stripe-real-time-payments]] — Stripe real-time payment methods and dated product comparisons
- [[stripe]] — Stripe company page

## Raw Sources

- [[raw/stripe-payments-payto-2026-12-29|December 29, 2026 · PayTo payments]]

- [[raw/stripe-changelog-endive-2026-09-30-removed-payto-fields-2026-11-07|September 30, 2026 Endive PayTo field removal changelog]]
- [[raw/stripe-changelog-clover-2025-12-15-payto-2026-11-07|December 15, 2025 Clover PayTo API support changelog]]
- [[raw/stripe-payments-payto-2026-11-07|November 7, 2026 PayTo product overview]] — full capture, including eligibility, limits, bank directory, refunds, mandates and Connect statement details.
- [[raw/stripe-payto-2025|May 6, 2026 PayTo product overview]] — earlier merchant, bank, transaction and Connect documentation.

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-payments-payto-accept-a-payment-2026-11-07|November 7, 2026 PayTo acceptance index]] — navigation to Checkout, Elements and Direct API. Accepting PayTo payments with Checkout, Elements or Direct API
  - Checkout `?payment-ui=checkout` (uncollected)
  - Elements `?payment-ui=elements` (uncollected)
  - Direct API `?payment-ui=direct-api` (uncollected)
- [[raw/stripe-payments-payto-save-during-payment-2026-11-07|November 7, 2026 PayTo pay and save index]] — navigation to Checkout, Elements and Direct API. Accept a PayTo payment and save a mandate for future payments with Checkout, Elements or Direct API.
  - Checkout `?payment-ui=checkout` (uncollected)
  - Elements `?payment-ui=elements` (uncollected)
  - Direct API `?payment-ui=direct-api` (uncollected)
- [[raw/stripe-payments-payto-set-up-payment-2026-11-07|November 7, 2026 PayTo setup index]] — navigation to Checkout, Elements and Direct API. Set up future PayTo payments with Checkout, Elements or Direct API
  - Checkout `?payment-ui=checkout` (uncollected)
  - Elements `?payment-ui=elements` (uncollected)
  - Direct API `?payment-ui=direct-api` (uncollected)

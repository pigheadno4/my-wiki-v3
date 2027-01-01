---
title: "Stripe: UPI Payments"
type: source
date_ingested: 2026-05-06
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/upi"
raw_files:
  - "stripe-changelog-dahlia-2026-03-25-adds-support-for-the-upi-payment-method-2026-11-07.md"
  - "stripe-payments-upi-2026-11-07.md"
  - "stripe-upi-2025.md"
tags: [stripe, real-time-payments, upi, india, inr, qr-code, recurring, e-mandate, connect, disputes]
---

## Overview

The May 6 and November 7, 2026 direct UPI method guides describe NPCI's real-time transfer system for India customers in INR. Customers approve through a participating banking or wallet app. On desktop they scan a QR code in the UPI app, and on mobile they are redirected to that app. Recurring UPI AutoPay payments require customer authorization of an e-mandate in the app, enabling later automatic charges within its terms. See [[source-stripe-upi-autopay]] for the separate recurring flow. The overviews describe standard payout timing. See May lines 8–42 and November lines 9–43.

## Business locations, product scope and limits

Both captures list the same 35 Stripe account countries, separately from the India customer location. They list AT, AU, BE, BG, CA, CH, CY, CZ, DE, DK, EE, ES, FI, FR, GB, GR, HR, HU, IE, IT, LI, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SG, SI, SK and US. The range is INR 1–100,000 per payment, with a recurring maximum of INR 15,000. Connect is supported, and manual capture is unsupported. See May lines 40–94 and 121–123 and November lines 41–95 and 122–124.

The guides describe Dashboard enablement for Stripe front ends, list Invoicing, Payment Links and Subscriptions and link a separate manual integration. They do not specify the Billing collection mode. The November cross-method matrix identifies `upi` and lists PaymentIntents, SetupIntents and `setup_future_usage` as supported. Its non-card/non-bank-debit footnote limits supported future usage to `off_session`. It marks Mobile Payment Element unsupported, separately from the mobile browser/app redirect in the direct UPI guide. The November acceptance capture is a variant index. See May lines 96–111, November lines 97–112, [[source-stripe-payment-method-support]] and [[source-stripe-upi-accept-payment]].

The May real-time payments hub invites UPI beta participation. The separate [March 25 Dahlia changelog](https://docs.stripe.com/changelog/dahlia/2026-03-25/adds-support-for-the-upi-payment-method) adds a versioned UPI API contract and its Impact text mentions Indian customers outside India. The dated direct overview and support matrix separately list India customer location. These records leave general availability and eligibility for a particular account unresolved. UPI as a funding source through Link has a separate eligibility and limit scope. See [[source-stripe-real-time-payments]] and [[source-stripe-link-payment-methods]].

- [[source-stripe-india-recurring-payments#November 2026 Stripe India recurring payments]] — Dated India recurring payment and mandate workflows.

### March 2026 Dahlia UPI payment method API support

The March 25, 2026 Dahlia changelog announces UPI for one-time and recurring payments. Its Impact section names customers in India and Indian customers outside India. The separately dated direct guides above list India as the customer location. The changelog leaves precise eligibility, account enablement, and presentment currency unspecified.

The REST table lists `upi` under Checkout Session Create and returned Checkout Session `payment_method_options`. For PaymentIntent and SetupIntent it lists `upi` within `payment_method_data` and `payment_method_options` on Create, Update, and Confirm, and within `payment_method_options` on the returned objects. It adds `upi_handle_redirect_or_display_qr_code` to both objects’ `next_action`. The table also lists UPI fields for PaymentMethod, PaymentMethodConfiguration, Mandate, Charge, ConfirmationToken, PaymentRecord, PaymentAttemptRecord, and SetupAttempt.

The separate REST enum row names `upi` for Checkout Session Create `payment_method_types`, among other surfaces. Its PaymentLink Create, Update, and object labels all point to the same PaymentLink Create `payment_method_types` fragment. That shared locator leaves the exact Update and object enum contracts unverified here. Some PaymentIntent and SetupIntent labels likewise point to Checkout exclusion fields or ConfirmationToken anchors, leaving their exact enum scope unresolved. The language binding tables have narrower coverage in places. For example, the Go parameter row omits Intent Update, and the .NET parameter row lists Intent Create and object fields without the separate Confirm and Update bindings listed in REST. The direct REST upgrade uses `Stripe-Version: 2026-03-25.dahlia`. See [[source-stripe-upi-accept-payment#May integration paths|May UPI integration paths]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

## Refunds and disputes

Full and partial refunds are available up to 60 days after the original payment. Refunds are asynchronous and can take up to seven business days. Stripe sends `refund.updated` or `refund.failed` for the final state. The Refund object transitions to `succeeded` or `failed`. If it fails, Stripe returns the amount to the merchant's Stripe balance, and the merchant arranges an alternative refund. See May lines 44–50 and 113–115 and November lines 45–51 and 114–116.

The customer can dispute a charge through their bank or payment service provider. If the bank or provider accepts, the dispute cannot be contested and Stripe immediately removes funds from the merchant's Stripe account. See May lines 117–119 and November lines 118–120.

## Related Pages

- [[stripe-real-time-payments#UPI Details|UPI in Stripe Real-Time Payments]]
- [[source-stripe-upi-accept-payment]] — UPI acceptance variants
- [[source-stripe-upi-set-up-future-payments]] — Setup and saving paths
- [[source-stripe-upi-autopay]] — UPI AutoPay e-mandates and payment flows
- [[stripe]] — Stripe company page

## Raw Sources

- [[raw/stripe-changelog-dahlia-2026-03-25-adds-support-for-the-upi-payment-method-2026-11-07|March 2026 Dahlia UPI payment method changelog]]
- [[raw/stripe-payments-upi-2026-11-07|November 7, 2026 UPI payments]] — Full direct method overview
- [[raw/stripe-upi-2025|May 6, 2026 UPI payments]] — Earlier full direct method overview

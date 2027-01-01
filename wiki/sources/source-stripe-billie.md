---
title: "Stripe: Billie Payments"
type: source
date_ingested: 2026-05-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/billie"
raw_files:
  - "stripe-payments-billie-2026-12-29.md"
  - "stripe-changelog-dahlia-2026-08-26-billie-support-for-invoices-and-subscriptions-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-reference-and-company-details-billie-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-add-billie-2026-11-07.md"
  - "stripe-payments-billie-2026-11-07.md"
  - "stripe-billie-2025.md"
tags: [stripe, bnpl, billie, buy-now-pay-later, b2b, europe, connect, disputes]
---

## December 29, 2026 · Billie payments

Offer business customers single-use Billie invoice payments for domestic purchases. Stripe describes activation as immediate subject to review and confirms success or failure after the customer returns from Billie.

- The minimum is 0.01 EUR. Maximums are 25,000 EUR or GBP and 250,000 NOK, DKK or SEK. CHF is listed for presentment and Swiss settlement, but the guide gives no CHF maximum.
- Billing subscriptions support only `send_invoice`. Recurring payments, Checkout subscription and setup modes, and off-session payments marked private preview remain unsupported. Connect requires `billie_payments` to be `active` on the platform and each connected account enabled for Billie.

On 2026-11-07, Stripe described instant provisional access, said maximums varied by country and currency, and listed Billing and Invoicing without clearly attaching the `send_invoice` footnote (lines 13–16, 54–59, 154–170). On 2026-12-29, it describes immediate activation subject to review, gives five currency-specific maximums and explicitly attaches the footnote to Subscriptions. Off-session payments now carry a private preview label but remain marked unsupported (lines 13–16, 53–60, 155–173).

Evidence — [[raw/stripe-payments-billie-2026-12-29|Billie payments, December 29]] · 2026-12-29 lines 13–27, 45–71, 145–187, 215–229

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

Billie is a **B2B, single-use, Pay in 30** buy now, pay later method. A business customer selects it at checkout, is redirected to Billie to authorize, and returns to the merchant site or app. The 2026-11-07 page describes immediate payment confirmation and immediate merchant payment, but labels access **instant provisional** and settlement **standard payout schedule**. Stripe separately notifies success or failure after the return; the redirect or authorization alone does not prove payment success or an instant external payout. See [[stripe]], [[stripe-bnpl]] and [[source-stripe-billie-accept-payment]] for the separate integration guide (new raw lines 5-16, 200-220; old raw lines 4-40).

## Eligibility and payment scope

- The November capture lists Billie for merchant and business-customer locations AT, CH, DE, DK, ES, FI, FR, GB, NL, NO and SE, marks B2B supported and B2C unsupported, and marks domestic but not cross-border coverage. Presentment currencies are CHF, DKK, EUR, GBP, NOK and SEK. Its account-country settlement table maps EUR/SEK/NOK/DKK to DE/FR/NL/SE/NO/FI/AT/ES/DK, GBP to GB, and CHF to CH (new raw lines 18-67). The May capture also lists the eleven account countries and six currencies (old raw lines 8-20, 54-68, 178-187). A listed country/currency is not proof of a particular account's enabled capability.
- The November minimum is **0.01 EUR** and it says maximum amounts **vary by country and currency** (new raw lines 54-67). The May page stated a 0.01 EUR or equivalent minimum without giving a maximum (old raw lines 105-107); that omission did not establish an unlimited maximum.
- November has a 13-row prohibited MCC table, including construction, car rental, real-estate rental and tax-payment entries, alongside previously named gambling, adult content, financial institutions and crypto categories. It distinguishes prohibited MCCs from restricted categories that may require more account information (new raw lines 24-44). Consult the full table for a category decision; the capture does not prove merchant approval.
- November marks manual and partial capture supported, but multicapture, overcapture, extended/incremental/decremental/re-authorization, and recurring payments unsupported (new raw lines 69-83). The May Billie page also said recurring payments were not supported and manual capture was supported (old raw lines 30-48).

## Refunds and disputes: dated change

- **Refunds:** November requires refund submission within **365 days of the original payment**, replacing the May guide's **up-to-180-day** statement (new raw lines 85-109; old raw lines 147-154). Full and partial refunds are supported and processed asynchronously, up to five minutes. The November guide says Billie refunds **cannot be canceled**. A full refund cancels the remaining Billie obligation; a partial one lowers it. Retrieve the Refund `status` or use `refund.updated`/`refund.failed` and verify webhook signatures. On failure the Refund status becomes `failed`, Stripe returns the amount to the merchant Stripe balance, and the merchant must refund the customer another way. Submission and an initial refund response are not completion.
- **Disputes:** November gives customers up to **365 calendar days from purchase** to file, merchants **35 calendar days from dispute creation** to submit evidence, and Billie seven calendar days after evidence submission to issue a decision (new raw lines 91-94, 111-142). May required merchant evidence within **12 calendar days** and named suspected fraud, double payment and order/amount discrepancy as examples (old raw lines 123-145). Stripe withholds the disputed amount while the case is open; a merchant win returns it to the Stripe balance, while a customer win makes the balance charge permanent. The Dashboard and Disputes API support responses; `evidence_details.due_by` is the dispute object's deadline locator (new raw lines 115-142).

## Product/API and cross-source conflicts

The November Billie-specific matrix marks Checkout full page and embedded form, Payment Links, Payment Element, in-app payments, Billing, Invoicing and Connect supported. It marks Express Checkout Element, Payment Method Messaging Element, Managed Payments, Customer Portal, Radar and Terminal unsupported; Checkout Sessions and PaymentIntents are listed APIs, while SetupIntents, off-session payments, and PaymentIntents with `setup_future_usage` are unsupported. Checkout subscription and setup modes are also excluded (new raw lines 144-176). A footnote says **only `send_invoice` collection method**, but its exact attachment within the text-captured matrix is unclear; verify the route-specific Billing/Invoicing integration. Product support does not imply automatic recurring charges or Checkout subscription-mode support.

> [!warning] Dated documentation conflicts
> The 2026-05-06 cross-BNPL overview marks Billie `setup_future_usage` **supported** (that raw's API table, line 63), whereas the November Billie-specific matrix marks PaymentIntents with it **unsupported** (new raw lines 163-168); both Billie overview captures say recurring payments are unsupported (old raw lines 30-32; new raw lines 69-70). The older cross-BNPL product table also marks Billie **Invoicing unsupported** (cross-BNPL raw lines 40-45), whereas the November Billie-specific table marks **Invoicing supported** with the `send_invoice` footnote below (new raw lines 154-170). The May Billie-specific product list merely omitted Invoicing (old raw lines 70-79). Keep the old matrix dated and verify the exact integration route; neither capture resolves account eligibility or turns invoice collection into off-session recurring Billie.

The May get-started section recommended `line_items` data for approval rates through early Payments line items access (old raw lines 86-103). Its absence from this November overview does not show that advice or the integration feature was removed.

- [[raw/stripe-changelog-basil-2025-04-30-billie-capture-method-option-2026-11-07]] — 2025-04-30.basil reference. Billie-specific PaymentIntent capture_method scope.

- [[raw/stripe-changelog-endive-2026-09-30-adds-reference-and-company-details-payment-method-options-for-billie-2026-11-07]] — 2026-09-30.preview reference. Dated preview Billie reference and company details options.

### March 2025 Basil Billie API support

The `2025-03-31.basil` changelog introduces Billie as a single-use B2B buy now, pay later payment method. The launch note names Austria, France, Germany, the Netherlands, Sweden and the UK for merchant locations, and says those merchants can accept Billie payments from buyers across the EU. That is the dated launch statement. The later eligibility and domestic/cross-border product descriptions are recorded separately above. (Changelog raw lines 5–13 and 112–119.)

The REST tables add `billie` to Checkout Session Create and Payment Link Create, Update and Object `payment_method_types`. They also list `Charge.payment_method_details`, ConfirmationToken payment-method preview and Test Create data, PaymentIntent Create/Confirm/Update payment-method data, PaymentMethod Create/Object and List-related type surfaces, and PaymentMethodConfiguration Create/Update/Object. SetupIntent Create, Update and Confirm gain schema rows for `payment_method_data.billie` and its `type` enum. The changelog describes a single-use launch and gives no reusable SetupIntent flow. Keep those schema rows distinct from the later eligibility matrix and its SetupIntent, reuse and recurring-payment restrictions. (Changelog raw lines 17–30.)

The [[raw/stripe-changelog-basil-2025-03-31-add-billie-2026-11-07|binding-specific change tables]] list the affected fields for Python, PHP, Java, Node.js, Go and .NET. The Ruby Changes section reports no binding change. SDK upgrade guidance is separate (changelog raw lines 32–108).

For Connect, the exact Accounts v1 Create/Update/Object capability is `billie_payments`. See [[#Connect and identifier|Connect and identifier]] for the separate activation and transaction identifier evidence. The [[source-stripe-api-changelog#Named release families and preview companions|Stripe API Changelog]] provides release navigation. (Changelog raw line 21.)

### August 2026 Dahlia Billie send_invoice support

The August 26, 2026 Dahlia changelog adds `billie` to `payment_settings.payment_method_types` on Invoice and Subscription Create and Update when `collection_method=send_invoice`. Customers can pay with Billie on the Hosted Invoice page of the customer portal. Billie is unsupported for these resources with `charge_automatically`. This release specifies the Hosted Invoice route for both resources and leaves standalone Customer Portal, Checkout subscription mode and `setup_future_usage` to their separate evidence above. (Changelog raw lines 9–21.)

The REST table lists both request and response enums. PHP and Go list the object bindings, Java lists Create and Update, and the Ruby and .NET change sections report no SDK change. Direct REST uses `Stripe-Version: 2026-08-26.dahlia`. The note gives no account-specific eligibility, error response or resulting payment or webhook sequence. See [Configure payment methods for invoices](https://docs.stripe.com/invoicing/payment-methods) for separate enablement guidance. (Changelog raw lines 13–70.)

### September 2026 Endive Billie reference and company details

The September 30, 2026 Endive release adds two optional Billie options. `reference` is a caller-supplied string identifying the transaction. `company_details` contains `registered_name`, `registration_type`, `registration_number`, `vat`, and `registered_address`. Stripe says providing the data can improve authorization rates and gives no measured result (changelog raw lines 9–20).

| Resource | Billie options in the REST table |
| --- | --- |
| PaymentIntent | `company_details` and `reference` under `payment_method_options.billie` on Create, Confirm and Update and the returned object. |
| Invoice | Both fields under `payment_settings.payment_method_options.billie` on Create and Update and the returned object. |
| Subscription | `company_details` only under `payment_settings.payment_method_options.billie` on Create and Update and the returned object. `reference` is unsupported. |

The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive` (raw lines 24–29 and 82–89). The changelog leaves validation, required subfields and response population unspecified. The Subscription schema row gives no automatic recurring payment authorization. For the separate post-success `transaction_id`, see [[#Connect and identifier]]. See [[stripe-bnpl#Billie Details|Billie payment scope]].

## Connect and identifier

Both captures require `billie_payments` capability `active` on the platform and on connected accounts enabled for Billie. Direct charges derive the descriptor from the connected account; destination and separate-charge-and-transfer payments use the platform unless `on_behalf_of` selects the connected account (new raw lines 178-198; old raw lines 156-176). After a Billie **payment succeeds**, expanding `latest_charge` on the PaymentIntent yields `latest_charge.payment_method_details.billie.transaction_id` for Billie support (new raw lines 218-220); it is not a request-time or authorization-return identifier.

- [[source-stripe-billie#March 2025 Basil Billie API support]] — Historical Accounts v1 capability and single-use release scope.

## Detail locators

- November eligibility, MCCs, country/currency, amount and capture: new raw lines 18-83; May comparison: old raw lines 12-79, 105-121, 178-187.
- November refund and dispute lifecycle: new raw lines 85-142; May prior windows: old raw lines 123-154.
- November product/API matrix and Connect: new raw lines 144-198; May product and Connect: old raw lines 70-79, 156-176.

## Raw Sources

- [[raw/stripe-payments-billie-2026-12-29|December 29, 2026 · Billie payments]]

- [[raw/stripe-changelog-dahlia-2026-08-26-billie-support-for-invoices-and-subscriptions-2026-11-07|August 26, 2026 Dahlia Billie send_invoice support changelog]]
- [[raw/stripe-changelog-endive-2026-09-30-reference-and-company-details-billie-2026-11-07|September 2026 Endive Billie reference and company details]]
- [[raw/stripe-changelog-basil-2025-03-31-add-billie-2026-11-07|March 2025 Basil Billie API support changelog]]
- [[raw/stripe-payments-billie-2026-11-07|Billie overview — 2026-11-07 full capture]]
- [[raw/stripe-billie-2025|Billie overview — 2026-05-06 full capture (historical filename)]]

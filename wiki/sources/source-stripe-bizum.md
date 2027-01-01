---
title: "Stripe: Bizum Payments"
type: source
date_ingested: 2026-05-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/bizum"
raw_files:
  - "stripe-payments-bizum-2026-12-29.md"
  - "stripe-changelog-dahlia-2026-06-24-bizum-payments-buyer-id-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-05-27-bizum-payments-2026-11-07.md"
  - "stripe-payments-bizum-2026-11-07.md"
  - "stripe-bizum-2025.md"
tags: [stripe, real-time, bizum, spain, eur, phone-authentication, connect]
---

## December 29, 2026 · Bizum payments

Stripe’s December 29, 2026 guide covers accepting single-use Bizum payments of 0.50–5,000 EUR from buyers in Spain, including cross-border payments to eligible businesses. It lists B2C businesses only and requires onboarding approval before acceptance.

- Before requesting access, set `business_type` and provide `company.tax_id` or `company.vat_id` for companies, or `individual.id_number` for individuals and sole proprietors. Check the prohibited merchant category codes and display the business registration number on the website. The capability stays `pending` until verification, and Stripe may review eligibility after activation (lines 18–68).
- The buyer has 4 minutes to approve in their banking app. Confirmation is immediate after approval. On mobile the buyer must return manually. Stripe lists Checkout Sessions and Payment Intents, excludes `setup_future_usage`, Setup Intents, recurring payments and manual capture, and still lists Connect (lines 91–105, 174–213).
- Submit full or partial refunds within 395 days of payment. They cannot be canceled and take up to 5 minutes. Check the Refund status and use another method if it reaches `failed`. Buyers have 120 calendar days from purchase to dispute. Handle each dispute separately and submit all evidence once within 40 calendar days of dispute creation. A decision follows within 90 calendar days of evidence submission (lines 107–172).

On November 7, 2026, Stripe listed eligible business locations, prohibited categories and identity checks without a B2C-only designation or website registration-number requirement (lines 53–84, 118–154). On December 29, 2026, it explicitly excludes B2B, requires the number on the website and lists money orders and wire transfers under MCC `4829` and government tax payments under MCC `9311` as prohibited (lines 18–68). November specified active `bizum_payments` on the platform and each accepting connected account and mapped default descriptors by charge type (lines 189–209). December retains Connect and charge-dependent descriptor selection but omits those detailed instructions (lines 196–200, 215–219). Their omission does not establish that the requirements changed.

Evidence — [[raw/stripe-payments-bizum-2026-12-29|Bizum payments, December 29]] · December 29, 2026, lines 16–89 for eligibility and payment limits, 91–172 for capabilities and dispute deadlines, and 174–227 for product support, buyer approval, transaction identifiers and enablement.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Bizum is a customer-initiated, real-time payment method for customers in Spain: the customer enters a Bizum-registered phone number and approves the payment in their bank app. The 2026-11-07 page changes the 2026-05-06 guide's **Connect support: No** to **Yes**, lists Connect as a supported product, and adds platform/connected-account capability and statement-descriptor guidance (new raw lines 9-51, 86-95, 189-209; old raw lines 8-50, 85-93). This is a documented support change, not proof that any particular account's capability is active or a payment has succeeded.

## Payment scope and UI boundaries

- **Customer and currency**: customers are in Spain; Bizum payments are presentment and supported-currency `eur` only. The page lists 28 eligible Stripe business locations, a separate merchant-account dimension from customer location (new raw lines 13-19, 53-84, 211-221).
- **Confirmation and capture**: customer-initiated bank-app approval; no recurring payments and no manual capture. Payout timing is listed as Standard (new raw lines 9-47).
- **Product support**: Connect, Payment Links, Checkout and Elements are listed. Checkout excludes subscription and setup modes; Express Checkout Element does not support Bizum. The overview routes to Checkout and Elements guides but does not specify a client/server confirmation sequence (new raw lines 86-110).
- **Amount**: 0.50–5,000 EUR per charge (new raw lines 112-116). Both captures add “or the equivalent for other supported currencies” to the limits, yet both supported-currency sections say Bizum only supports `eur` (old raw lines 112-114, 187-197; new raw lines 114-116, 211-221). Do not infer any additional currency from that boilerplate.

### May 2026 Dahlia Bizum API support

The May 27, 2026 Dahlia release describes payments in Spain using the customer's Bizum-registered phone number and bank-app approval. Its impact section describes authorization on the merchant's site without depending on external redirects. The separately captured acceptance guide discusses possible redirects by integration path. The changelog also links to sandbox phone numbers for simulated outcomes and supplies no test values itself.

The REST table adds the `bizum` field in these paths:

- PaymentIntent and SetupIntent: `payment_method_data` and `payment_method_options` on Create, Update and Confirm, plus `payment_method_options` on the returned objects.
- Charge, PaymentAttemptRecord and PaymentRecord: `payment_method_details`. ConfirmationToken: `payment_method_preview` on the object and `payment_method_data` on the test helper's Create request.
- PaymentMethod Create and object. PaymentMethodConfiguration Create, Update and object.

The separate REST enum row adds `bizum` to `payment_method_types` on ordinary Payment Link Create, Update and the object. SDK tables list their language-specific bindings. The direct REST upgrade uses `Stripe-Version: 2026-05-27.dahlia`. The SetupIntent schema rows leave recurring payment support and Checkout setup-mode eligibility to product documentation. They supply no evidence of account enablement or payment outcomes.

See [[source-stripe-bizum-accept-payment#Key takeaways from the 2026-05-06 detailed capture|the dated Bizum integration guide]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

- [[source-stripe-bizum#June 2026 Dahlia Bizum buyer ID]] — 2026-06-24.dahlia reference. Dated Bizum buyer ID collection and readback.

### June 2026 Dahlia Bizum buyer ID

The June 24, 2026 Dahlia release adds `buyer_id`, a unique buyer identifier assigned by Bizum. Stripe describes returning it on successful payments in `payment_method_details.bizum` on Charge, PaymentAttemptRecord and PaymentRecord, and in `bizum` on PaymentMethod. Stripe suggests using the identifier in fraud and risk workflows.

The REST table also lists `ConfirmationToken.payment_method_preview.bizum.buyer_id`. The changelog leaves its population timing unspecified. The note gives no request input, identifier format or uniqueness namespace, cross-payment stability or backfill rule. The direct REST upgrade uses `Stripe-Version: 2026-06-24.dahlia`. See [[#May 2026 Dahlia Bizum API support|the May method release]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

## Onboarding and capability state

Before requesting Bizum access, companies supply a valid `company.tax_id` or `company.vat_id`; individuals or sole proprietors supply `individual.id_number` (DNI/NIE for Spain, standard personal ID elsewhere). Set `business_type` on the account. The page lists prohibited categories, including gambling, crypto, charities, financial institutions, jewelry/precious metals and political organizations (new raw lines 118-150).

The Bizum payments capability remains `pending` until onboarding compliance is verified; requesting it or entering identity data is not activation (new raw lines 141-154). For Connect, the November guide says to set `bizum_payments` to `active` on the platform account **and** on each connected account that will accept Bizum. The old May guide stated Connect support “No” and had no Connect product entry. Preserve those as dated snapshots rather than treating the May claim as current (old raw lines 36-38, 85-93; new raw lines 37-39, 86-95, 189-195).

## Connect merchant-name and descriptor routing

The November Connect section says charge type can change the default statement descriptor and merchant name shown in the bank app and confirmation email. Direct charges take the descriptor from the connected account. Destination charges and separate charges/transfers take it from the platform unless `on_behalf_of` selects the connected account (new raw lines 197-209). This is a routing rule for the documented charge types, not evidence that a given connected account has active Bizum capability.

## Disputes and refunds

- Customers can initiate a Bizum dispute within 120 calendar days for suspected fraud, double payment or amount mismatch. Stripe holds back the disputed amount pending resolution and can notify through email, Dashboard or `charge.dispute.created`. Submit requested evidence within 40 calendar days; Bizum gives a decision within 90 calendar days. A submitted evidence packet does not settle the dispute (new raw lines 156-178).
- Full and partial refunds are supported up to 395 days after purchase. Refunds are asynchronous and can take up to five minutes. Final state arrives through `refund.updated` or `refund.failed`; a successful Refund reaches `succeeded`, while a failed one reaches `failed`, returns the amount to Stripe balance and requires an alternative customer refund arrangement (new raw lines 180-187). A refund request alone is not a completed return.

## Related Pages

- [[stripe-real-time-payments]] — real-time methods concept and dated Connect correction
- [[source-stripe-bizum-accept-payment]] — Bizum integration paths and payment flow
- [[stripe]] — Stripe company page

## Raw Sources

- [[raw/stripe-payments-bizum-2026-12-29|December 29, 2026 · Bizum payments]]

- [[raw/stripe-changelog-dahlia-2026-06-24-bizum-payments-buyer-id-2026-11-07|June 2026 Bizum buyer ID changelog]]
- [[raw/stripe-changelog-dahlia-2026-05-27-bizum-payments-2026-11-07|May 2026 Bizum payments changelog]]
- [[raw/stripe-payments-bizum-2026-11-07|Bizum overview, captured 2026-11-07]] — current pinned full page with Connect support and capability guidance
- [[raw/stripe-bizum-2025|Bizum overview, captured 2026-05-06]] — historical full page stating Connect support No

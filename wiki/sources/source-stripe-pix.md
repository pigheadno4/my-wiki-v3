---
title: "Stripe: Pix Payments"
type: source
date_ingested: 2026-05-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/pix"
raw_files:
  - "stripe-payments-pix-2026-12-29.md"
  - "stripe-changelog-dahlia-2026-06-24-pix-fingerprint-payment-method-details-2026-11-07.md"
  - "stripe-changelog-basil-2025-08-27-pix-payments-iof-tax-2026-11-07.md"
  - "stripe-changelog-basil-2025-04-30-pix-cross-border-in-public-preview-2026-11-07.md"
  - "stripe-payments-pix-2026-11-07.md"
  - "stripe-pix-2025.md"
tags: [stripe, real-time-payments, pix, brazil, brl, qr-code, iof, ebanx, recurring, pix-automatico, connect, disputes]
---

## December 29, 2026 · Pix payments

For a new domestic Brazilian one-time BRL Pix payment, use Checkout or Payment Links. The hosted invoice page excludes Pix even when the account and invoice enable it, and creating a separate Checkout Session or payment link leaves the existing invoice unsettled.

- Check account eligibility in Payment methods settings. Activation is immediate subject to review. For Connect direct charges or charges using `on_behalf_of`, the connected account needs a supported country and active Pix. Request `pix_payments` for Express accounts or those without a Stripe-hosted Dashboard. Full Dashboard accounts can activate Pix themselves.
- Checkout subscriptions use Pix Automático with bank-app authorization of the mandate amount and billing cycle. Charges above the authorized amount fail. The API matrix labels off-session payments private preview.

On November 7, 2026, Stripe listed Invoicing and off-session payments without the hosted invoice exception or preview label and explicitly excluded Brazil-domiciled businesses from Pix Automático (lines 61, 148, 176–190, 200). On December 29, 2026, Stripe added the domestic one-time hosted invoice restriction and private preview label and omitted the Brazil exclusion (lines 56–59, 145, 178–194, 205). The omission does not establish Brazilian recurring eligibility. Both captures retain the same transaction limits and recurring pre-debit timing (November lines 79–83, 200 and December lines 76–80, 205).

Evidence — [[raw/stripe-payments-pix-2026-12-29|Pix payments, December 29]] · December 29, 2026, Transaction limits, lines 74–80, Stripe product support and Hosted invoice page, lines 163–194, Integration guides, line 205, and Enable Pix, lines 281–287.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

Pix (`pix`) is Brazil’s real-time bank-to-bank payment system. Customers in Brazil pay in BRL by reviewing and approving a QR code or Pix string in their bank app. The November 7, 2026 overview labels payment confirmation immediate and settlement up to two business days (T+2), in the currency mapped to the Stripe account country. Customer authorization time depends on when the customer approves. The May 6, 2026 overview described standard payout timing.

During authorization, the checkout page stays open. The bank app has no return redirect. Checkout or Elements handles the configured `return_url` at a terminal intent state. Check the status for payment success before fulfillment.

## Eligibility and limits

The November overview lists instant provisional access for eligible merchants and Connect platforms or marketplaces, with B2B and B2C and both domestic and cross-border coverage. It groups supported business locations across AMER, EMEA and APAC and maps settlement to BRL, USD, EUR, GBP, CAD, AUD or SGD by account country. Brazil-domiciled Stripe accounts have one-time Pix with BRL settlement. Eligible businesses outside Brazil can accept one-time Pix from buyers in Brazil and use Pix Automático for recurring payments. The May guide qualified Brazilian one-time acceptance as invite-only. Check account eligibility in Payment methods settings.

The November **Account eligibility** and **Settlement currencies** tables give the exact country and currency rows and list 12 prohibited merchant category codes. The November overview also excludes other crypto businesses and telehealth or medicine vendors, and identifies the nonprofit and charity exclusion in Singapore. The May guide listed crypto businesses, insurance companies, telehealth or medicine vendors, and nonprofits or charities as broader categories in addition to Stripe’s restrictions.

| Limit | November 7, 2026 documentation |
| --- | --- |
| Minimum | BRL 0.50 per payment |
| Default maximum | BRL equivalent of USD 3,000 per payment, including for Brazilian businesses. Accounts enabled for a higher limit may accept larger amounts. |
| Brazilian customer paying a business outside Brazil | USD 3,000 per day and USD 10,000 per month, per customer per business. |
| Recurring | The customer-authorized mandate amount caps a charge. A charge above that amount fails. |

The May guide already gave the BRL 0.50 minimum, a USD 3,000 per-payment maximum and a USD 10,000 monthly buyer limit per business. It did not specify the November account overrides or the same cross-border and daily scope.

### April 2025 Pix cross-border preview

The April 30, 2025 public preview added acceptance of Pix payments by US sellers from Brazilian buyers. Stripe’s recommendation at the time addressed US-based sellers with potential customers in Brazil. For the later account locations, settlement currencies, and recurring payment documentation, use the eligibility and Pix Automático sections of this guide. (April raw lines 5–13.)

The REST change in `2025-04-30.preview` added `pix` to PaymentMethodConfiguration Create and Update requests and to the returned configuration object. The PHP table lists only the object for that row. The release’s direct REST upgrade used `Stripe-Version: 2025-04-30.preview`. See [[source-stripe-api-payment-method-configurations-object#Child links and payment methods|Payment Method Configuration object]] for the object route. (April raw lines 17–39 and 65–74.)

## Refunds and disputes

Request a full or partial refund within 90 days. Pix refunds return to the original bank account and cannot be canceled. November describes bank credit as generally occurring in minutes, with no guaranteed maximum. Check the Refund status in the Dashboard or through the API. A successful request or early status update leaves actual bank credit unconfirmed.

Under the Special Refund Mechanism (MED), customers raise eligible disputes such as fraud or account takeover with their bank and provide evidence. Stripe notifies the merchant by email, Dashboard and `charge.dispute.created`. The Dashboard and Dispute object provide the reason. The partner decision is final and the merchant has no route through Stripe to contest it or submit evidence. Stripe debits the merchant’s Stripe account after receiving notice that the partner accepted the return of funds. The November matrix supports full disputes and excludes partial disputes, manual capture, partial capture, multi-capture and over-capture.

## Pix Automático

Use [[source-stripe-pix-automatico|Pix Automático]] for eligible recurring payments and Checkout subscription mode. The customer must approve the amount and billing cycle in their bank app. A checkout consent checkbox alone is insufficient. A SetupIntent creates a mandate without an initial charge. A PaymentIntent takes an initial payment and establishes the mandate. Subsequent charges follow a bank pre-debit notice and a three-day wait. The PaymentIntent is `processing` during that period and confirmation can take up to seven days with retries.

When a Charge exists, read `payment_method_details.pix.mandate` to retrieve the mandate via the API. Saved methods in the Dashboard provide context, while the API provides mandate details. Detaching the saved PaymentMethod revokes the mandate and prevents reuse. Customer revocation in the banking app sends `mandate.updated`. Collect a new mandate on-session before taking later payments.

- [[source-stripe-pix-automatico#April 2026 Dahlia Pix recurring payments]] — 2026-04-22.dahlia reference. Dated Pix recurring request and response support and distinct earlier Checkout restrictions.

## IOF, customer emails and statement descriptors

Both captures document 3.5% IOF on applicable foreign-exchange purchases by Brazilian customers from businesses domiciled outside Brazil, with a rate subject to change. Stripe and its partner collect and remit the tax. The default Pix `payment_method_options` choice `amount_includes_iof: never` passes the tax to the customer as a markup in their banking app. With `always`, the business absorbs the tax and Stripe deducts it from settlement. Stripe provides Checkout and Elements disclosures. Direct API merchants display the appropriate IOF and Ebanx terms for the selected option, with English and Brazilian Portuguese examples in the November guide.

Ebanx sends receipts by default. Merchants who disable them and send their own receipts include an IOF line item. The guide recommends itemizing IOF when the merchant absorbs it. Optional completion reminders containing a Pix QR code and key are off by default. Both settings are under Customer emails. Ebanx appears as recipient and statement descriptor. The merchant name appears in the `identifier` field. Pix ignores custom `statement_descriptor` and supports no dynamic or account-level descriptor override.

### August 2025 Basil Pix IOF tax fields

The August 27, 2025 Basil changelog introduces `payment_method_options.pix.amount_includes_iof`. With `always`, the specified PaymentIntent amount includes the IOF tax. With `never`, the specified amount excludes IOF and the customer pays more than that amount. The REST map lists Checkout Session Create and the Checkout Session object, plus PaymentIntent Create, Confirm, Update, and the PaymentIntent object.

The PHP SDK is unaffected. The Go SDK table omits PaymentIntent Update, and the .NET table omits PaymentIntent Confirm and Update. The Ruby, Python, Java, and Node.js tables list all six locations. The direct API upgrade procedure uses `Stripe-Version: 2025-08-27.basil`.

This release records the option and its endpoint and SDK scope. The dated Pix product guide above supplies the separate default, tax rate, eligibility, and settlement descriptions.

## June 2026 Dahlia Pix fingerprint readback

The June 24, 2026 Dahlia changelog adds `fingerprint` to Pix payment-method details. Stripe describes it as a privacy-preserving hash for identifying whether two Pix transactions involve the same underlying Pix account. The Impact section describes readback on successful payments and SetupIntents. The REST table lists these precise response fields (changelog raw lines 9–28).

- `Charge.payment_method_details.pix.fingerprint`
- `ConfirmationToken.payment_method_preview.pix.fingerprint`
- `PaymentMethod.pix.fingerprint`
- `SetupAttempt.payment_method_details.pix.fingerprint`

The setup object row is SetupAttempt. The direct REST upgrade uses `Stripe-Version: 2026-06-24.dahlia`. The note gives no nullability or failed-flow behavior, stability across merchants or environments, or basis for proving customer identity (changelog raw lines 20–28 and 74–81). See [[stripe-pix#Sources|Pix sources]] and [[source-stripe-api-changelog#Named release families and preview companions|API changelog navigation]].

## Stripe products and Connect

Enable Pix in Payment methods settings for Stripe front-end products. See [[source-stripe-pix-accept-payment]] for the separate one-time guide for manually listed methods. The November product matrix lists full-page and embedded Checkout, Payment Links, Payment Element, in-app payments, Managed Payments, Billing, Invoicing, Customer Portal, Radar and Connect. It lists Checkout Sessions, Payment Intents, Payment Intents with `setup_future_usage`, Setup Intents and off-session payments. Use the Pix Automático route above for mandate-based usage. The matrix marks Express Checkout Element, Payment Method Messaging Element and Terminal unsupported.

For Connect direct charges or charges using `on_behalf_of`, the November guide requires an eligible connected account in a supported country with Pix activated. Full Stripe Dashboard accounts activate Pix in their settings. For Express or a non-Stripe-hosted Dashboard, the platform requests the connected account’s `pix_payments` capability. The May guide also described destination charges and separate charges and transfers. It tied supported business geography to the merchant of record, including to the platform when the platform is the merchant of record.

- [[raw/stripe-changelog-basil-2025-04-30-add-pix-to-payment-method-configuration-2026-11-07]] — 2025-04-30.basil reference. Basil Pix Configuration Create, Update and object option for dynamic payment methods.

- [[raw/stripe-changelog-basil-2025-05-28-adds-pix-capability-for-us-sellers-2026-11-07]] — 2025-05-28.basil reference. Historical US Connect Pix capability request for Brazilian buyer coverage.

## Related

- [[stripe-pix]] — Stripe Pix concept and subscription guide
- [[stripe-real-time-payments]] — Stripe real-time payment methods
- [[source-stripe-subscriptions-pix]] — separate Pix subscription integration and its November variant index
- [[stripe]] — Stripe company page

## Raw Sources

- [[raw/stripe-payments-pix-2026-12-29|December 29, 2026 · Pix payments]]

- [[raw/stripe-changelog-dahlia-2026-06-24-pix-fingerprint-payment-method-details-2026-11-07|June 2026 Dahlia Pix fingerprint changelog]]
- [[raw/stripe-changelog-basil-2025-08-27-pix-payments-iof-tax-2026-11-07|August 27, 2025 Basil Pix IOF tax changelog]]
- [[raw/stripe-changelog-basil-2025-04-30-pix-cross-border-in-public-preview-2026-11-07|April 30, 2025 Pix cross-border preview changelog]]
- [[raw/stripe-payments-pix-2026-11-07|November 7, 2026 Pix product overview]] — full capture with eligibility, payment flow, product support, dispute and mandate conditions.
- [[raw/stripe-pix-2025|May 6, 2026 Pix product overview]] — earlier eligibility, payout, payment and Connect wording with the retained flow diagrams.

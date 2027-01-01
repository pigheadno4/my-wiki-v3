---
title: "Managed Payments Changelog"
type: source
date_ingested: 2026-04-23
date_updated: 2026-12-29
canonical_url: "https://docs.stripe.com/payments/managed-payments/changelog"
original_format: webpage
raw_files:
  - "stripe-payments-managed-payments-changelog-2026-12-29.md"
  - "stripe-changelog-clover-2026-02-25-managed-payments-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-04-22-managed-payments-2026-11-07.md"
  - "stripe-payments-managed-payments-changelog-2026-11-07.md"
  - "stripe-managed-payments-changelog-2026.md"
tags: [stripe, managed-payments, merchant-of-record, changelog, timeline]
---

## December 29, 2026 · Managed Payments changelog

Use `managed_payments_enabled` in Stripe Sigma’s `payment_intents`, `setup_intents`, `checkout_sessions`, and `subscriptions` tables to identify Managed Payments transactions and subscriptions. The December capture corrects the documented Checkout table name to `checkout_sessions`.

- When creating a Managed Payments Checkout Session, use `payment_intent_data.setup_future_usage` for general future usage or `payment_method_options.{payment_method}.setup_future_usage` for individual payment methods.
- Pay Invoice finalizes and attempts payment on a Managed Payments invoice using its associated payment method. You can’t override it or supply other payment-related parameters. The attempt does not establish payment success.

The 2026-11-07 capture names `checkout_session` in Sigma (lines 61–63). The 2026-12-29 capture names `checkout_sessions` in Stripe Sigma, retaining the same field and three other tables (lines 61–63). December clarifies the two future-usage options without changing the documented parameters (both captures, line 19). Managed Payments invoice payment restrictions are unchanged (both captures, line 13).

Evidence — [[raw/stripe-payments-managed-payments-changelog-2026-12-29|Managed Payments changelog, December 29]] · October 5, 2026, lines 9–13 · September 3, 2026, lines 15–19 · April 22, 2026, Managed Payments data in Stripe Sigma, lines 61–63

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The April 23 and November 7, 2026 captures track Managed Payments rollout dates. The November capture adds invoice payment attempts, two Checkout Session parameters for future usage, four Artificial Intelligence as a Service (AIaaS) product tax codes, and a Sigma reporting field under the April entry. Both captures retain the April 2026 general availability milestone, February Adaptive Pricing, the September 2025 one-time and mobile payment entries, and August 2025 Radar support.

## Timeline

- [[raw/stripe-changelog-dahlia-2026-03-25-adds-support-for-managed-payments-on-payment-links-2026-11-07]] — 2026-03-25.preview reference. Dated preview Managed Payments activation on Payment Links.

### October 5, 2026 — Pay an invoice

Use `POST /v1/invoices/{id}/pay` to finalize and attempt payment on a Managed Payments invoice. The endpoint uses the payment method already associated with the invoice. Managed Payments excludes payment-method overrides and other payment-related request parameters shown in the generic Invoice Pay reference, including `source` and `paid_out_of_band`. An attempt can precede a paid invoice and does not establish payment success, funds availability, or settlement. Paying an existing invoice is separate from generating a one-off invoice, which remains unsupported outside the Managed Payments subscription’s billing period.

- [[source-stripe-api-invoices-pay]] — Generic Invoice Pay API reference. Managed Payments restrictions have their own scope.

### September 3, 2026 — Checkout future usage

When creating a Managed Payments Checkout Session, the changelog permits `payment_intent_data.setup_future_usage` and per-method `payment_method_options.{payment_method}.setup_future_usage`. The older one-time payments table in the [[source-stripe-managed-payments-update-checkout|migration guide]] excludes both fields. The September entry documents support for these fields at Session creation. That request support does not establish a successful setup or payment. The November migration guide separately requires Dashboard enablement, hosted or embedded Checkout in `payment` or `subscription` mode, eligible products with eligible tax codes, and API version `2025-03-31.basil` or later. For subscriptions, Managed Payments can be enabled only for new subscriptions purchased through a Managed Payments Checkout Session. Existing subscriptions cannot be converted. The September entry does not identify its feature introduction version or supported values by payment method. Managed Payments subscription authorization covers Managed Payments charges. Charging outside Managed Payments requires appropriate customer consent.

### June 2, 2026 — AIaaS tax codes

| Code | Product classification |
| --- | --- |
| `txcd_10105001` | Cloud-based AIaaS for personal use |
| `txcd_10105002` | Cloud-based AIaaS for business use |
| `txcd_10105003` | Cloud-based and downloaded AIaaS for personal use |
| `txcd_10105004` | Cloud-based and downloaded AIaaS for business use |

The [[source-stripe-managed-payments-eligibility|eligibility guide]] separately requires direct sale, necessary distribution rights, and a fully automated digital product.

### April 22, 2026 — General Availability

- **39 countries** (Australia added)
- Payment Links support added
- Add eligible Invoice Items and Invoice Line Items to invoices for Managed Payments subscriptions, and eligible Subscription Items to the subscriptions themselves.
- Managed Payments invoices are now issued by **Sold through Link** and show the business name and product details.
- Trial subscription confirmation email added
- Additional digital product tax codes became eligible.
- The November capture adds a Sigma reporting note here. The `payment_intents`, `setup_intents`, `checkout_session`, and `subscriptions` Sigma tables include `managed_payments_enabled` to identify Managed Payments transactions and subscriptions. The April capture lacks this entry.

#### April 2026 Dahlia Managed Payments API surface

The April 22, 2026 Dahlia API changelog documents enabling Managed Payments for digital products with `managed_payments.enabled=true` on Checkout Session Create and Payment Link Create. Stripe acts as merchant of record and handles indirect tax compliance in more than 80 countries, fraud prevention, disputes, and transaction-level customer support. That country count describes indirect tax coverage. The rollout summary above separately describes availability.

The REST row lists `managed_payments` as readback on Checkout Session, Payment Link, PaymentIntent, SetupIntent, and Subscription. With Managed Payments enabled, Stripe manages certain Connect, tax, and shipping parameters that callers cannot supply manually. The release leaves their complete list, errors, and seller eligibility unspecified. See [[source-stripe-managed-payments-update-checkout#Steps to Migrate|Checkout migration]] and [[source-stripe-payment-links#Checkout customization and tax products|Payment Links tax products]] for separate integration details.

The direct REST upgrade uses `Stripe-Version: 2026-04-22.dahlia`. See [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

### February 25, 2026 — Managed Payments API preview

The February 25, 2026 preview says to accept the Managed Payments Terms of Service and set `managed_payments` when creating a Checkout Session. For digital product sales, Stripe describes its merchant-of-record responsibilities as indirect tax compliance, fraud prevention, customer transaction support and order management. See the separately dated setup guide’s [[source-stripe-managed-payments-setup#Prerequisites|prerequisites]] and [[source-stripe-managed-payments-setup#Create a hosted Checkout Session|hosted Checkout Session instructions]] (changelog raw lines 9–13).

The REST table lists the Checkout Session Create input and `managed_payments` on the Checkout Session, PaymentIntent, SetupIntent and Subscription objects. Only Checkout Session Create is identified as an opt-in request. The direct REST upgrade specifies `Stripe-Version: 2026-02-25.preview`. The preview entry leaves omission defaults and rollout scope open. See the April general availability milestone above for its separate timeline (changelog raw lines 17–21 and 67–74).

### February 9, 2026

- 15 payment methods supported
- Subscription schedules support
- Free trials without collecting payment method: `payment_method_collection: 'if_required'`; customer gets email with hosted form before trial ends
- Adaptive Pricing for one-time + subscription payments
- `payment_behavior` became available when updating Managed Payments subscriptions.
- `hosted_invoice_url` returned in Managed Payments Invoice objects.
- One-off invoices outside a Managed Payments subscription’s billing period remain unsupported.

### November 11, 2025

- New Dashboard Settings page: status, usage metrics, Tax settings

### October 7, 2025

- `saved_payment_method_options` parameter available

### September 22, 2025

- **One-time payments** supported (`mode: 'payment'`)
- **Mobile Checkout UI** via `origin_context: 'mobile_app'`. The historical entry describes keeping payment inside the app. The linked November [[source-stripe-managed-payments-mobile|iOS guide]] documents a different route for eligible external links. The server creates the Checkout Session and the client opens its URL in Safari. The parameter selects the mobile-oriented Checkout UI.
- **Link account no longer required** — guests can checkout; receipt email contains URL to link transaction to Link account; phone number no longer required
- The April 2026 capture lists 21 new tax codes under this entry, including codes for video games, audio and audiovisual works, artwork, Website Advertising (`txcd_10701000`), and bundles. The November capture omits Website Advertising from this historical list, and the November [[source-stripe-managed-payments-eligibility|eligibility guide]] no longer lists the code. The dated captures leave any withdrawal date or grandfathering rule unresolved.

### August 22, 2025

- `customer_update[address]` and `customer_update[name]` removed — Managed Payments always collects and updates customer name + billing address (needed for tax calculation)
- Website Information Services tax codes added (`txcd_10701400`, `txcd_10701401`)

### August 15, 2025

- **Radar for Fraud Teams** supported — custom fraud rules (country blocking, 3DS forcing) apply on top of Managed Payments default fraud prevention

### August 13, 2025

- Refunded sales tax clarification: Stripe only retains original tax where required (not all refunded transactions); Payment breakdown shows refunded tax amount

## Key Feature Rollout Dates

| Feature | Date |
| --- | --- |
| Pay Invoice for Managed Payments invoices | 2026-10-05 |
| Checkout Session future-usage parameters | 2026-09-03 |
| Four AIaaS tax codes | 2026-06-02 |
| GA (39 countries incl. Australia) | 2026-04-22 |
| Payment Links | 2026-04-22 |
| Subscription schedules | 2026-02-09 |
| Free trials without PM | 2026-02-09 |
| Adaptive Pricing | 2026-02-09 |
| One-time payments | 2025-09-22 |
| Mobile Checkout UI (historical in-app entry) | 2025-09-22 |
| Link account no longer required | 2025-09-22 |
| Radar for Fraud Teams | 2025-08-15 |

## Related Pages

- [[stripe]] — payment provider
- [[stripe-managed-payments]] — concept page
- [[source-stripe-managed-payments-overview]] — overview

## Raw Sources

- [[raw/stripe-payments-managed-payments-changelog-2026-12-29|December 29, 2026 · Managed Payments changelog]]

- [[raw/stripe-changelog-clover-2026-02-25-managed-payments-2026-11-07|February 25, 2026 Managed Payments API preview changelog]]
- [[raw/stripe-changelog-dahlia-2026-04-22-managed-payments-2026-11-07|April 2026 Dahlia Managed Payments API changelog]]
- [[raw/stripe-payments-managed-payments-changelog-2026-11-07|2026-11-07 Managed Payments changelog]] — full capture, 166 lines
- [[raw/stripe-managed-payments-changelog-2026|2026-04-23 Managed Payments changelog]] — verbatim changelog, 138 lines and one image

## Related raw API references

- [[raw/stripe-api-invoices-pay-2026-11-07|2026-11-07 generic Pay Invoice API reference]] — invoice-ID route and general request parameters

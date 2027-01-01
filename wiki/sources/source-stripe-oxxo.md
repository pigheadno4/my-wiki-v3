---
title: "Stripe: OXXO Payments"
type: source
date_ingested: 2026-05-07
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/oxxo"
raw_files:
  - "stripe-payments-oxxo-2026-12-29.md"
  - "stripe-payments-oxxo-2026-11-07.md"
  - "stripe-oxxo-2025.md"
tags: [stripe, vouchers, oxxo, mexico, mxn, cash, convenience-store, connect]
---

## December 29, 2026 · OXXO payments

Stripe’s OXXO vouchers let customers in Mexico pay 10–10,000 MXN in cash at an OXXO store. Voucher issuance triggers `payment_intent.requires_action`, and Stripe sends `payment_intent.succeeded` after the store payment is processed.

- Stripe lists accounts in CA, MX, SG and US. The EEA and UK are in private preview, and the preview table also includes Switzerland. Activation is immediate but subject to review. Prohibited merchant categories are ineligible, and restricted categories require additional information at account creation.
- Single-use vouchers expire after 5 days by default. Set `payment_method_options[oxxo][expires_after_days]` on the PaymentIntent for 1–7 days. Confirmation arrives by the next business day after payment, while settlement takes up to 4 business days. OXXO supports neither recurring payments nor refunds or standard chargebacks. Customer credits require a separate process.

On November 7, 2026, Stripe explicitly listed support for merchant and Connect platform or marketplace accounts and for domestic and cross-border payments (lines 27–33, 75–81). It separately marked Billing unsupported (lines 124–131). On December 29, 2026, Stripe omitted the account-type row and domestic label, retained cross-border and Connect support, and listed Subscriptions, Invoicing and Customer Portal as unsupported under Billing (lines 27–32, 74–80, 123–138). Neither omission establishes a loss of support. Both captures describe immediate activation subject to possible review and the same voucher and settlement terms (lines 13–23 in both, November line 33 and December line 32).

Evidence — [[raw/stripe-payments-oxxo-2026-12-29|OXXO payments, December 29]] · December 29, 2026 lines 9–23, 27–60, 74–112, 114–138 and 141–167.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Stripe documents OXXO (`oxxo`) as a single-use [[stripe-vouchers|cash voucher]] for customers in Mexico. Buyers present the voucher and pay cash in an OXXO convenience store. Both the May 7 and November 7, 2026 overviews list a range of 10–10,000 MXN and MXN presentment. The November overview adds merchant eligibility, voucher identifiers, status and settlement details. For implementation variants, see [[source-stripe-oxxo-accept-payment]].

## November 7, 2026 — Merchant and Customer Scope

The overview lists eligible Stripe accounts in CA, MX, SG and US, with domestic and cross-border coverage for customers located in Mexico. The headline calls out private preview in the EEA and UK. The named preview table includes Switzerland (CH) as well. See November lines 9, 27-38 and 63-81 for the two descriptions and the complete location list. The May overview listed Mexico accounts only. The May acceptance guide also lists MX businesses for Checkout and Elements with Checkout Sessions. The November acceptance index contains links to variants and no new compatibility instructions.

November lists B2B and B2C, merchant accounts and platforms or marketplaces using Connect. Access is instant and provisional. Stripe can review eligibility after activation. Normal Stripe account-activation website requirements apply. Prohibited merchant category codes are ineligible. Restricted codes may qualify after additional information at account creation. See November lines 27-61 for the exact MCC table. Product support and provisional access leave individual eligibility, continued approval and specific Connect charge types to account-level confirmation.

## Voucher and Payment Lifecycle

1. The buyer provides both name and email at checkout and gets a voucher with a 32-digit transaction reference. Desktop may use a modal or hosted voucher page, depending on integration. The overview describes an in-app webview for mobile using the hosted voucher URL. See November lines 140-146.
2. Checkout redirects to the Stripe-hosted voucher page. The May Checkout guide locates the URL at `payment_intent.next_action.oxxo_display_details.hosted_voucher_url`. An optional payment-instructions email can link to it. The hosted page and email display the OXXO transaction number and the merchant-of-record business name in place of a statement descriptor. In Connect that merchant of record can be the platform or a connected account. See November lines 156-160 and the documented Checkout variant in the acceptance guide. The Voucher hub’s method-level **Requires redirect: No** label and Checkout’s voucher-display redirect describe different scopes.
3. The customer pays cash at an OXXO store and gets a cashier receipt as immediate proof for the customer. Stripe sends `payment_intent.requires_action` upon voucher issuance and `payment_intent.succeeded` after the store payment is processed. November describes confirmation by the next business day. See November lines 13-23 and 148-154. The voucher and cashier receipt are distinct from the Stripe status used for fulfillment.
4. The May Checkout guide documents `checkout.session.completed` when Stripe generates the voucher, followed by `checkout.session.async_payment_succeeded` or `checkout.session.async_payment_failed` for the outcome. Its mobile and Direct API guides describe processing after expiry and later failure for an unpaid voucher, separately from simulated test fixtures. See the acceptance guide’s event tables.

## Settlement and Voucher Expiry

The November overview separates next-business-day confirmation from settlement up to four business days (T+4). It says payments made Tuesday through Thursday settle the following Monday, and payments made Friday through Monday settle the following Wednesday. The May overview paired next-business-day confirmation with “settled funds” and separately said standard payout timing applies. The May acceptance guide says funds are not immediately available and dates the success webhook to the next business day, Monday to Friday excluding Mexican holidays. Settlement, a merchant’s payout schedule and receipt in its bank account are distinct. See November lines 13-23, May overview lines 8-10 and 34-36, and May acceptance lines 1474-1487 and 2294-2307.

November documents a five-day voucher expiry default and a 1–7 day custom range using `payment_method_options[oxxo][expires_after_days]` on the PaymentIntent. The May acceptance guide lists three calendar days by default and the same custom range for both Checkout Sessions and PaymentIntent paths. It illustrates expiry at 23:59 America/Mexico_City and shows the separate `next_action.oxxo_display_details.expires_after` response timestamp. The November acceptance index adds no default or implementation details. The two dates leave the changeover and variant-specific defaults unresolved. See November lines 11-15 and the May acceptance expiry sections.

## Product and Integration Boundaries

November recommends full-page Checkout and the Checkout Sessions API and lists embedded Checkout, Payment Links, Payment Element, in-app payments, Payment Intents and Connect. The dated voucher hub specifies Checkout payment mode only and distinguishes Mobile Payment Element support from unsupported Express Checkout Element. The November overview also lists no recurring payments, SetupIntents, `setup_future_usage`, Managed Payments, Billing, Invoicing, Customer Portal, Radar or Terminal for OXXO. The authorization and capture restrictions are at lines 82-97, including no manual, partial, multi- or over-capture.

The May acceptance guide covers iOS, Android and React Native as well as Checkout, the two Elements API paths and Direct API. It labels the specific Direct API browser guide Legacy, describes it as still supported there and allows for possible future deprecation. That section uses `stripe.confirmOxxoPayment` with the PaymentIntent client secret to display a voucher modal. The separate November Stripe.js reference requires `name` and `email` when confirming with collected data. First and last name must each contain at least two characters. Alternatively, pass an existing PaymentMethod’s ID. If the PaymentMethod is already attached, the reference allows a call without additional data. See [[source-stripe-oxxo-accept-payment]] for the dated implementation and browser-reference locators.

The two overviews describe no native refunds or standard chargeback process. A merchant that chooses to offer a credit can create its own separate process. Customers with concerns contact the merchant directly.

## May 7, 2026 — Historical Overview

The May overview listed Mexico accounts, Mexico customers, MXN presentment, standard payout timing and Checkout payment mode. It named four unsupported categories at that date: Direct Marketing – Other, Direct Marketing – Subscription, Gift/Card/Novelty/Souvenir Shops, and Service Stations. Its four voucher-flow diagrams and quickstart and sample links remain available from the May raw capture. November reorganizes those sections and retains Dashboard enablement and the manual acceptance guide. See May lines 14-68, 70-96 and 110-117.

## Related Pages

- [[stripe]] — Stripe company page.
- [[stripe-vouchers]] — voucher payment and settlement concepts.
- [[source-stripe-vouchers]] — product and API support matrices.
- [[source-stripe-oxxo-accept-payment]] — detailed implementation, eligibility, expiry variants and status events.

## Raw Sources

- [[raw/stripe-payments-oxxo-2026-12-29|December 29, 2026 · OXXO payments]]

- [[raw/stripe-payments-oxxo-2026-11-07|Stripe’s November 7, 2026 OXXO overview]]
- [[raw/stripe-oxxo-2025|Stripe’s May 7, 2026 OXXO overview]] — verbatim webpage capture, 117 numbered lines, with no italic fixes and four SVG flow diagrams downloaded to `assets/`.

## Related raw API references

- [[raw/stripe-payments-oxxo-accept-a-payment-2026-11-07|OXXO acceptance variant index]] — November 7, 2026 capture, navigation for Checkout, two Elements APIs, Direct API and three mobile variants.
- [[raw/stripe-js-payment-intents-confirm-oxxo-payment-2026-11-07|Stripe.js confirmOxxoPayment reference]] — November 7, 2026 capture, lines 14-17, 41-53 and 61-79.

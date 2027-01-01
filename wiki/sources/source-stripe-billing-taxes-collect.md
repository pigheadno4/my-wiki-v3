---
title: "Stripe Billing — Collect Taxes for Recurring Payments"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/taxes/collect-taxes"
raw_files:
  - "stripe-tax-subscriptions-2026-12-29.md"
  - "stripe-tax-subscriptions-2026-11-07.md"
  - "stripe-changelog-basil-2025-04-30-taxprovider-2026-11-07.md"
  - "stripe-billing-taxes-collect-2026.md"
tags: [stripe, billing, subscriptions, tax, stripe-tax, tax-rates, invoices, automatic-tax]
---

## December 29, 2026 · Collect taxes for recurring payments

The December 29, 2026 guide adds an Accounts v2 path alongside Customer v1 for merchants setting up Stripe Tax and Billing for the first time. Merchants can preview recurring tax using the customer’s location, validate that location and create a subscription with `automatic_tax.enabled=true`.

- Register with each applicable government and add the registration to Stripe. Stripe Tax collects tax only in jurisdictions where the merchant has an active registration. Without registration in the customer’s jurisdiction, Stripe calculates and collects no tax and returns no error. Zero tax can also have other causes. (L64–80, L121–123)
- Preview the invoice on the server. Use IP location only for an initial estimate, then supply address or shipping details. Ask for corrections when `automatic_tax.status=requires_location_inputs`. Collect details through Elements without an Intent, throttle re-estimates and await `elements.submit()` before continuing. (L83–169)
- The Accounts v2 examples use `2025-11-17.preview` for Account creation and updates. On creation, request `configuration.customer.capabilities.automatic_indirect_tax.requested=true` and inspect the response. An invalid address produces `configuration.customer.automatic_indirect_tax.status=restricted` with validation details and blocks automatic-tax subscription creation. On update, set `configuration.customer.automatic_indirect_tax.validate_location=immediately`. Customer v1 uses `tax.validate_location=immediately` on creation or update. Failed immediate validation returns `customer_tax_location_invalid`. Address changes can alter future invoices on other automatic-tax subscriptions. (L209–328)
- The Accounts v2 subscription example uses `customer_account` on `2025-04-30.preview`. Customer v1 uses `customer`. Both expand `latest_invoice.confirmation_secret` and omit `payment_behavior`. With a default payment method, check `latest_invoice.status` for automatic first-invoice payment. To use newly collected details, set `payment_behavior=default_incomplete` at creation and confirm the first invoice’s PaymentIntent on the client with `stripe.confirmPayment()`. Never store or log the client secret, expose it only to the customer and use TLS on every page containing it. (L183–205, L330–363)
- Invoice payment refunds automatically reduce tax liability. A Credit Note with `refund_amount` generates a refund. For an existing refund, supply its ID and omit `refund_amount`. Preview line-item credits first and use the preview’s `total` for a manual refund. (L371–449)
- On `invoice.finalization_failed` with `automatic_tax.status=requires_location_inputs`, request an accurate address from the customer. Stripe cannot calculate tax, finalize the invoice or collect payment in that state. (L452–458)

November 7, 2026 documented Customer v1 location validation and subscription creation using `customer` (L20–42, L187–249). December 29, 2026 retains that path and adds Accounts v2 capability checks, separate Account update validation and a `customer_account` subscription example with different preview versions for Account and subscription requests (L20–64, L209–363). The full-invoice automatic refund example now includes `amount=1000` alongside `refund_amount=1000` (November L267–276, December L381–391). This example alone establishes no new required field. The invoice preview links and webhook definition changed while the estimation and failure-recovery instructions stayed the same (November L65–95, L337–343, December L87–117, L452–458).

Evidence — [[raw/stripe-tax-subscriptions-2026-12-29|Collect taxes for recurring payments, December 29]] · December 29, 2026 L20–80 for integration scope and registrations, L83–207 for previews and Elements, L209–328 for Account and Customer validation, L330–363 for subscription creation and payment, L365–369 for product and price settings, L371–449 for refunds and L452–458 for webhook recovery.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · tax/subscriptions

The November 7, 2026 Tax subscriptions guide documented first-time Stripe Tax and Billing setup using Customer v1 and Elements. It covered registration, invoice previews, subscription creation, first-invoice payment and refunds. Checkout, Payment Links and existing subscription updates had separate guides. The November Billing variant index remains navigation only, and the manual Tax Rates instructions remain dated May 2026 guidance.

- **Registration.** The guide required merchants to register with each country or state where they were required to collect tax, then add the registration to Stripe through the Dashboard or API. Collection required an active registration. Without registration in the customer’s jurisdiction, Stripe calculated and collected no tax and returned no error. Zero tax could also have other causes. (L44–58, L99–101)
- **Estimate and collect details.** The server previewed an invoice with `automatic_tax.enabled=true`. IP location was suitable only for an initial estimate. After address collection, the server supplied the address or shipping details and checked `automatic_tax.status`. The client collected address and payment details through Elements without an Intent, throttled requests for revised estimates and awaited `elements.submit()` before continuing. (L61–95, L103–168)
- **Validate location.** A valid tax location was required to enable automatic tax. The server examples used `tax.validate_location=immediately` when creating or updating the Customer. Failed validation returned `customer_tax_location_invalid`. Address changes could affect future invoice taxes and totals on the customer’s other automatic-tax subscriptions. (L187–227)
- **Create the subscription and check payment.** The server example enabled automatic tax on the subscription and expanded `latest_invoice.confirmation_secret`. It omitted `payment_behavior`. The guide described automatic first-invoice payment with an existing default payment method and directed readers to check `latest_invoice.status`. To use newly collected details, it instructed the server to set `payment_behavior=default_incomplete` at creation and the client to confirm the first invoice’s PaymentIntent with `stripe.confirmPayment()`. The example established no payment outcome. (L170–185, L229–249)
- **Protect the client secret.** The guide prohibited storing or logging `latest_invoice.confirmation_secret.client_secret` or exposing it to anyone other than the customer. Every page containing the secret required TLS. (L245–247)
- **Handle refunds.** Refunding an invoice payment automatically reduced tax liability. Stripe Tax allocated the total refund between tax and the net amount. Credit Notes could document the decrease for customers. Setting `refund_amount` generated a refund automatically. For an existing refund, the Credit Note referenced its ID and omitted `refund_amount`. Line-item refunds required a Credit Note preview first, with the preview’s `total` used for a manual refund. (L257–295, L306–335)
- **Recover from location failures.** A preview with `requires_location_inputs` called for address correction. On `invoice.finalization_failed` with that same `automatic_tax.status`, Stripe could not calculate tax, finalize the invoice or collect payment. The guide instructed merchants to request an accurate address from the customer. (L95, L337–343)

## Overview

The 2026-05-13 capture of this Stripe Billing guide contains two complete variants for recurring-payment tax collection: Stripe Tax, an automated paid product, and manually defined Tax Rates, a free feature. It also names native third-party tax integrations including Avalara, Anrok, and Sphere. All mechanics below are **dated May 2026 guidance**, not behavior reverified by the 2026-11-07 same-URL capture. The November capture is a short index linking to the Stripe Tax and Tax Rates variants; those variant URLs were not read for this update.

- [[raw/stripe-changelog-2020-08-27-removes-tax-percent-attribute-2026-11-07]] — 2020-08-27 archived Stripe API reference. Historic tax_percent attribute removal.

### April 2025 preview automatic tax providers

The April 30, 2025 preview announced native third-party providers for automatic tax integrations. The rollout instructions were to install the required third-party tax application, then enable it in automatic tax settings. (April raw lines 7–13.)

The REST table added `provider` under `automatic_tax` on the Checkout Session, Invoice, and Quote objects. It describes where the provider appears on those objects. Provider selection in this release is described in settings. The PHP SDK section says this change did not affect that SDK. The direct REST instructions used `Stripe-Version: 2025-04-30.preview`. (April raw lines 17–37 and 63–72.) See [[stripe-tax#How It Works|Stripe Tax]] for the tax collection routes.

- [[raw/stripe-changelog-clover-2025-10-29-automatic-tax-provider-2026-11-07]] — 2025-10-29.clover reference. Dated automatic tax provider fields following the separate April preview.

## Stripe Tax — Customer v1 subscription flow in the May capture

1. **Estimate on the server.** Before an address is available, preview an invoice with `automatic_tax.enabled=true` and `customer_details.tax.ip_address`. Stripe cautions that IP geolocation is only an initial estimate. After address collection, preview using the customer's address or shipping details, check `automatic_tax.status`, and request correction when it is `requires_location_inputs`. A zero tax amount also calls for checking registration and possible zero-tax rules. See May lines 28–102.
2. **Collect on the client without an Intent.** The captured flow creates Elements with `mode: 'subscription'`, currency and the estimated invoice total, then mounts Address Element and Payment Element. Address changes trigger a server re-estimate and `elements.update({ amount: total })`; throttle changes to avoid excessive requests. On submission, await `elements.submit()`, save customer details on the server, create the subscription on the server, then confirm the first-invoice PaymentIntent on the client with `stripe.confirmPayment()` when that payment path applies. See May lines 104–185.
3. **Validate the Customer location on the server.** The Customer v1 example sets an address and `tax.validate_location='immediately'`; invalid location can return `customer_tax_location_invalid`. Updating an existing Customer's address can change tax and totals on other automatic-tax subscriptions' future invoices. See May lines 188–245.
4. **Create the subscription on the server.** The May Node example sets `automatic_tax.enabled=true`, `customer`, `items`, `payment_settings.save_default_payment_method='on_subscription'`, and expands `latest_invoice.confirmation_secret`. It **does not** set `payment_behavior`. The following prose says an existing default payment method can pay the first invoice automatically; if the checkout should instead use newly collected payment details, pass `payment_behavior='default_incomplete'` so the first invoice is not paid automatically, then confirm its PaymentIntent. Check `latest_invoice.status`; no payment success is established by the sample. Pass the confirmation client secret only to that customer over TLS; do not store, log or expose it to others. See May lines 246–278.
5. **Handle tax and invoice exceptions.** The May guide says product tax code and tax behavior inform calculation, with a Tax Settings default if omitted (lines 280–284). On `invoice.finalization_failed` with `automatic_tax.status=requires_location_inputs`, Stripe cannot calculate tax, finalize the invoice or collect payment until the customer supplies a valid location (lines 405–411). Its refund path uses Credit Notes to record tax-liability changes; `refund_amount` creates an accompanying refund, while an existing manual refund is passed through `refunds` without `refund_amount`. Preview a line-item Credit Note before issuing a line-item refund (lines 286–403).

- [[source-stripe-api-customers-update#October 2024 Acacia automatic tax location validation]] — 2024-10-28.acacia reference. Customer Update tax.validate_location auto eligibility and HTTP 400 behavior.

- [[source-stripe-api-customers-object#October 2025 preview Customer tax location provider]] — 2025-10-29.preview reference. Dated Customer v1 tax location provider response field.

## Tax Rates — manual route in the May capture

- A subscription may have `default_tax_rates`; item-level `tax_rates` override the subscription default for that item. The May guide allows up to five rates per subscription item (lines 413–460).
- For changing rates on renewal, the May guide describes handling `invoice.created` and editing the draft renewal invoice during an approximately one-hour window before finalization or attempted payment/email (lines 463–469).
- Checkout examples use fixed `subscription_data.default_tax_rates` or `line_items.tax_rates`, or location-matched `line_items.dynamic_tax_rates`. The dynamic path prioritizes shipping address over billing address, then country where applicable; if no supplied rate matches, no rate is applied. The guide says fixed default/item rates cannot be combined with dynamic item rates (lines 471–559).

## Related

- [[stripe-tax]] — Stripe Tax and manual tax concepts.
- [[stripe-subscriptions]] — subscription payment and invoice context.
- [[stripe]] — Stripe provider.
- [[source-metronome-integrations-tax-integrations-stripe-tax]] — separately sourced Metronome-created Stripe invoice tax mapping.

## Raw Sources

- [[raw/stripe-tax-subscriptions-2026-12-29|December 29, 2026 · Collect taxes for recurring payments]]

- [[raw/stripe-tax-subscriptions-2026-11-07|tax/subscriptions · 2026-11-07]]

- [[raw/stripe-changelog-basil-2025-04-30-taxprovider-2026-11-07|April 30, 2025 automatic tax provider preview changelog]]
- [[raw/stripe-billing-taxes-collect-2026|Stripe recurring-payment tax guide, 2026-05-13]] — fully captured Stripe Tax and Tax Rates variants; factual evidence for this entry.

## Related raw API references

- [[raw/stripe-billing-taxes-collect-taxes-2026-11-07|Stripe recurring-payment tax variant index, 2026-11-07]] — navigation only; links to `?tax-calculation=stripe-tax` and `?tax-calculation=tax-rates` variants without their instructions.

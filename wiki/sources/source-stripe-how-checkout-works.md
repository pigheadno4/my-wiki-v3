---
title: "Stripe: How Checkout Works"
type: source
date_ingested: 2026-04-20
date_updated: 2026-12-21
canonical_url: https://docs.stripe.com/payments/checkout/how-checkout-works
original_format: webpage
raw_files:
  - "stripe-payments-checkout-guest-customers-2026-11-07.md"
  - "stripe-payments-checkout-compliant-promotional-emails-2026-11-07.md"
  - "stripe-changelog-clover-2025-09-30-postal-code-in-card-form-for-non-us-countries-2026-11-07.md"
  - "stripe-how-checkout-works-2025.md"
  - "stripe-checkout-customization-2025.md"
  - "stripe-checkout-collect-addresses-2025.md"
  - "stripe-checkout-phone-numbers-2025.md"
  - "stripe-checkout-name-collection-2025.md"
  - "stripe-checkout-promotional-emails-2025.md"
  - "stripe-checkout-compliant-promotional-emails-2025.md"
  - "stripe-checkout-limited-inventory-2025.md"
  - "stripe-checkout-adjustable-quantity-2025.md"
  - "stripe-checkout-pay-what-you-want-2025.md"
  - "stripe-checkout-payment-methods-2025.md"
  - "stripe-checkout-guest-customers-2025.md"
tags: [stripe, checkout, checkout-sessions, hosted, embedded, elements, features, mixed-cart, adaptive-pricing, billing-address, shipping-address, phone-number, name-collection, promotional-emails, consent, compliance, gdpr, inventory, session-expiry, adjustable-quantity, pay-what-you-want, donations, tips]
---

## November 2026 · payments/checkout/guest-customers

The November 7, 2026 Checkout guide explains how Stripe groups completed guest payments in the Dashboard and distinguishes guest transactions from payments associated with a customer-configured Account or Customer.

- Passing `customer_account` or `customer` enables Checkout to prefill customer information and associate the payment or subscription with that customer. If neither is supplied, `customer_creation` controls whether Checkout automatically creates a customer-configured `Account` or `Customer` at Session confirmation. (L13–15)
- Guest groups are read-only. Stripe does not save guest payment methods or allow new charges against guests. For future use, create a customer-configured Account or Customer and save the payment method. (L11)
- Stripe groups guest payments by shared card, email or phone. For credit card payments, it uses the card number, so different people sharing a card appear under one guest identity. (L9, L23)
- Export guest data from the Dashboard’s Customers tab. Payments exports exclude guest information. If the Guests tab is empty, check whether the integration specifies a customer when creating Sessions. (L31–35)

> [!warning] Contradiction
> The earlier Customer-only description is too narrow. A Session can use an existing customer-configured Account without creating a Customer. The guide’s opening statement about Sessions that create no new customer is qualified by its final rule. Only payments without a specific customer association qualify as guest payments. (L9, L13–15, L35)

## November 2026 · payments/checkout/compliant-promotional-emails

The November 7, 2026 guide explains how merchants should handle Checkout promotional email permissions, abandoned-cart recovery, unsubscribe requests and privacy disclosures. Applicable consent rules vary by country, and Stripe advises consulting legal counsel when unsure.

- For US businesses and customers, the guide generally describes an opt-out approach that requires offering an opt-out and honoring unsubscribe requests. Many other jurisdictions require affirmative consent. Checkout considers the Stripe account jurisdiction and customer IP address. It defaults to an unchecked box if either location indicates that affirmative consent is required or advisable. (L9–11, L19–21)
- For recovery emails, merchants receive a prospect’s address only if the prospect entered it and the address is validated and the checkbox checked at Session expiry. Stripe recommends using these addresses only for recovery and limiting broader campaigns to customers who completed a purchase and consented. (L23)
- Even with Checkout permission, do not send promotional emails if the customer objects or the merchant has another reason to believe the customer opposes that use of their data. After an unsubscribe, promotional emails should resume only if the customer subsequently expresses consent. (L25–31)
- Every promotional email must identify the sender and offer a way to unsubscribe. Merchants must honor requests promptly. Withdrawal should be as easy as consent, through the merchant’s website or accessible customer service. Stripe redirects customers seeking deletion or an end to promotional use to the merchant, who is responsible for responding and honoring the requests. (L29–33)
- Merchants must disclose promotional data collection and use in their privacy notices. Using information from the checkbox for purposes beyond news and promotional emails requires explicit rights obtained separately. Stripe recommends reviewing the privacy policy before enabling the feature. It should cover collection, retention, use and sharing of data from prospects who never complete a purchase. Stripe also advises explaining how Checkout preferences affect promotional emails. (L39–41)

## Summary

The April 20, 2026 full guide captured hosted page, embedded page, and Checkout Elements bodies: their Checkout Session lifecycles, 26-row Hosted feature table, mixed carts, saving, expiration, webhooks, and agentic checkout. The November 7, 2026 canonical capture is only a four-link variant index. It does not establish the behavior of the linked bodies or remove the earlier guidance.

## Key Takeaways

- **11 built-in Hosted-table rows (April 2026)**: digital wallets + Link, responsive mobile, SCA, CAPTCHA, PCI, card validation, error messaging, adjustable quantities, auto tax, international language, Adaptive Pricing
- **15 customizable Hosted-table rows (April 2026)**: taxes, branding, optional items, payment methods, upsells, custom domains (hosted only, **paid**), receipts, discounts, success page, abandoned carts, Link autofill, Tax IDs, shipping, phone, billing cycle date
- **Custom domains**: paid feature; hosted page only
- **Session expiry (April 2026)**: 24h default; configurable 30min–24h via `expires_at`; can also be manually expired via `stripe.checkout.sessions.expire(id)`. The application can process `checkout.session.expired` to return reserved items to inventory or send an abandonment message; the event does not itself release stock.
- **Mixed cart**: `mode: 'subscription'` + mix of recurring + one-time Price IDs in `line_items`
- **Checkout for agents**: structured controls + programmatic guidance for AI agents navigating checkout pages
- **Save payment methods**: `payment_intent_data.setup_future_usage` (payment mode) or automatic (subscription mode)
- **Guest customers**: Sessions without an existing/new Customer use guest customers

## Feature Table (Built-in vs Customizable)

| Feature | Type |
| --- | --- |
| Digital wallets + Link | Built-in |
| Responsive mobile design | Built-in |
| SCA-ready | Built-in |
| CAPTCHAs | Built-in |
| PCI compliance | Built-in |
| Card validation | Built-in |
| Error messaging | Built-in |
| Adjustable quantities | Built-in |
| Automatic tax collection | Built-in |
| International language support | Built-in |
| Adaptive Pricing | Built-in |
| Collect taxes | Customizable |
| Custom branding (colors/buttons/font) | Customizable |
| Optional items | Customizable |
| Global payment methods | Customizable |
| Subscription upsells | Customizable |
| Custom domains (hosted only, paid) | Customizable |
| Email receipts | Customizable |
| Apply discounts | Customizable |
| Custom success page | Customizable |
| Recover abandoned carts | Customizable |
| Autofill with Link | Customizable |
| Collect Tax IDs | Customizable |
| Collect shipping information | Customizable |
| Collect phone numbers | Customizable |
| Set subscription billing cycle date | Customizable |

## Lifecycle per Mode (April 2026 full bodies)

| Captured body | Lifecycle and state boundary |
| --- | --- |
| Hosted page | Server creates Checkout Session with trusted line items and mode; customer follows `session.url` to the hosted page; `success_url` is a return route. Handle Session events on the server and verify payment status before paid-order fulfillment. |
| Embedded page | Server creates Checkout Session with `ui_mode: 'embedded_page'` and `return_url`; client mounts the embedded form. A return URL and `checkout.session.completed` are not alone proof of paid funds. |
| Checkout Elements | Server creates Checkout Session; client renders Elements on site. Handle completion through a server event destination and the payment-status boundary. |

The April body calls its embedded variant `payment-ui=embedded-form` while its Session example uses `ui_mode: 'embedded_page'`. The November index separately links `payment-ui=embedded-page` and `payment-ui=checkout-form`. Their linked bodies were not captured; the labels do not establish behavioral equivalence or Checkout Form SDK availability.

## Key Webhooks

| Event | Use |
| --- | --- |
| `checkout.session.completed` | Session completed. For paid orders, check `payment_status === 'paid'`; delayed methods may require later `checkout.session.async_payment_succeeded` or failed-event handling. |
| `checkout.session.expired` | Merchant handler can return reserved items to inventory or send an abandonment email. |

## Address Collection

- **Billing address**: `billing_address_collection: 'required'` — forces collection on every session (default: only when needed, e.g. for tax calculation)
- **Shipping address**: `shipping_address_collection.allowed_countries` — array of ISO two-letter country codes (e.g. `["US", "CA"]`)
- Shipping details saved to `shipping_details` property on the Checkout Session object, included in `checkout.session.completed` webhook payload
- Works for both **hosted** (`success_url`) and **embedded** (`ui_mode: 'embedded_page'` + `return_url`) modes — same params, same behavior

### September 2025 Clover Stripe.js regional card postal codes

The September 30, 2025 Clover release says Checkout and Payment Element no longer collect a postal code for every card payment in Canada, the United Kingdom, and Puerto Rico. Before the change, Checkout always collected it in those regions with `billing_address_collection=auto`, and Payment Element did so with `billingDetails.address=auto`.

If an integration still needs a postal code in these regions and `automatic_tax` is disabled, Stripe gives two collection paths. For Checkout, set `billing_address_collection=required`, which collects the full billing address and also affects other payment methods and regions. For [[source-stripe-payment-element#All 8 Options|Payment Element]], add country and postal code fields to the integration and set `billingDetails.address=never`. The note does not define how it determines the region, when it still collects a postal code automatically, or any address verification or acceptance outcome.

## Phone Number Collection

- `phone_number_collection: { enabled: true }` — adds a **required** phone number field
- Supported in `payment` and `subscription` modes only — **not** `setup` mode
- Field placement: under shipping address fields (if collecting address), otherwise below email input
- One phone number per session
- **E.164 format guaranteed** except for wallet payments (Apple Pay/Google Pay) — wallets provide their own format
- **3 retrieval locations**: `Account.contact_phone`, `Customer.phone`, `CheckoutSession.customer_details.phone`
- Existing customer phone prefills the field; customer-updated phone overwrites the saved value
- Customer portal supports self-service phone number updates

## Name Collection

- **`name_collection` param**: collect `business` and/or `individual` names as **first-class** top-level fields (separate from billing/shipping names)
- Each field: `enabled: true`, optionally `optional: true` (default is required)
- **Express checkout impact**: when business name is required, Apple Pay and one-click buttons move to bottom of form or are disabled
- **Retrieval**: `Customer.business_name` / `Customer.individual_name`; `CheckoutSession.collected_information.business_name` / `.individual_name`; also in `customer_details` hash
- `Customer.name` auto-set to `business_name` or `individual_name` (business takes priority)

- [[raw/stripe-changelog-clover-2025-09-30-checkout-name-collection-2026-11-07]] — 2025-09-30.clover reference. Historical Checkout individual and business name collection.

## Pay-What-You-Want / Tips / Donations

- **Mechanism**: `custom_unit_amount: { enabled: true }` on Price object — customer sets amount at checkout
- **Optional bounds**: `preset` (suggested initial amount), `minimum`, `maximum` on the price
- **Limitations**: single line item only (quantity = 1); no promo codes/discounts; no recurring payments; no optional items
- **Use cases**: tips, donations, pay-what-you-want products/services
- **Inline pricing alternative**: `price_data` on Checkout Session also supports one-off donations but isn't reusable (API only)
- Works for both hosted and embedded modes — same Price ID, same session create pattern

## Adjustable Quantities

- `adjustable_quantity: { enabled: true }` on `line_items` — customers can change quantities during checkout
- **Defaults**: min `0`, max `99`; absolute max `999,999`
- If initial `line_items[].quantity > 99`, set `adjustable_quantity.maximum ≥ quantity`
- **Inventory reservation pattern**: reserve `adjustable_quantity.maximum` units (not `line_items.quantity`) at session create to avoid overselling
- Checkout prevents removing the last remaining item
- **Post-payment**: `stripe.checkout.sessions.listLineItems(session.id, { limit: 100 })` → finalized quantities; removed items absent from response

## Promotional Email Consent

- `consent_collection: { promotions: 'auto' }` — adds a **dynamic checkbox** to Checkout for collecting customer consent to promotional emails
- Checkbox display is jurisdiction-aware: automatically hidden or disabled where local data privacy laws prohibit it; default checked state also varies by country pair (merchant + customer)
- Consent stored in `CheckoutSession.consent.promotions`; retrieve via `checkout.session.completed` webhook
- Works for both **hosted** (`success_url`) and **embedded** (`ui_mode: 'embedded_page'` + `return_url`) modes — same param
- Common pattern: store consenting customers' emails for cart abandonment recovery or newsletter campaigns

## Promotional Email Compliance

These points summarize Stripe's separate April 20, 2026 promotional-email guide, not current legal permission for a particular business or customer. Stripe advises checking with legal counsel when unsure; the Checkout checkbox default is not a legal determination.

- **Checkbox label**: "Keep me updated with news and personalized offers"
- **Dated consent guidance**: Stripe's April guide says US laws generally allow an opt-out approach for US businesses and customers, while many other jurisdictions require affirmative consent. Applicable requirements depend on the transaction and jurisdiction; do not treat this guide as a universal US/rest-of-world rule.
- **Checkbox default logic**: Stripe considers both merchant account jurisdiction + customer IP address; unchecked default when either is in an affirmative-consent jurisdiction
- **Recovery emails**: only for customers who entered email + checkbox was checked at session expiry; recommend limiting broader campaigns to completed-purchase + consented customers
- **Unsubscribe**: every promotional email must include sender info + unsubscribe mechanism; honor promptly; withdrawal must be as easy as consent; Stripe redirects data subject requests back to merchant
- **Limited use**: consent data may only be used for promotional emails — no other purposes without separately obtained rights
- **Privacy policy**: must disclose collection/use of data for promotional emails; also covers prospective customers (non-completers)

## Related Pages

- [[stripe]] — Stripe company route.
- [[stripe-checkout]] — Stripe Checkout concept page
- [[source-stripe-checkout-sessions]] — Checkout Sessions API deep dive
- [[source-stripe-checkout-quickstart]] — Hosted + embedded quickstart code

## Raw Sources

- [[raw/stripe-payments-checkout-guest-customers-2026-11-07|payments/checkout/guest-customers · 2026-11-07]]

- [[raw/stripe-payments-checkout-compliant-promotional-emails-2026-11-07|payments/checkout/compliant-promotional-emails · 2026-11-07]]

- [[raw/stripe-changelog-clover-2025-09-30-postal-code-in-card-form-for-non-us-countries-2026-11-07|September 30, 2025 Clover regional card postal codes changelog]]
- [[raw/stripe-how-checkout-works-2025|stripe-how-checkout-works-2025]] — Full How Checkout Works: 3 captured modes, 26-row Hosted feature table, mixed cart, session expiry, save payment details, guest customers, Checkout for agents (371 lines, 2 MP4 + 1 PNG)
- [[raw/stripe-checkout-customization-2025|stripe-checkout-customization-2025]] — Customize Checkout: 4 sub-pages (Appearance, Card brands, Custom domain, Product images); custom domain applies to Checkout + Payment Links + customer portal
- [[raw/stripe-checkout-collect-addresses-2025|stripe-checkout-collect-addresses-2025]] — Collect physical addresses: billing_address_collection, shipping_address_collection with allowed_countries, shipping_details in webhook
- [[raw/stripe-checkout-phone-numbers-2025|stripe-checkout-phone-numbers-2025]] — Collect phone numbers: phone_number_collection, E.164 format, 3 retrieval locations, wallet limitations, customer portal updates
- [[raw/stripe-checkout-name-collection-2025|stripe-checkout-name-collection-2025]] — Collect customer names: name_collection (business/individual), first-class fields, express checkout impact, retrieval from Customer + Checkout Session (1 CDN image)
- [[raw/stripe-checkout-promotional-emails-2025|stripe-checkout-promotional-emails-2025]] — Collect promotional email consent: consent_collection.promotions='auto', jurisdiction-aware checkbox, consent.promotions on Checkout Session, webhook pattern (1 CDN image)
- [[raw/stripe-checkout-compliant-promotional-emails-2025|stripe-checkout-compliant-promotional-emails-2025]] — April 20, 2026 promotional-email best practices: US opt-out generally and affirmative consent in many other jurisdictions, subject to legal-counsel review; checkbox default logic, unsubscribe and limited-use guidance
- [[raw/stripe-checkout-limited-inventory-2025|stripe-checkout-limited-inventory-2025]] — Limited inventory: manual expire endpoint (sessions.expire), expires_at param (30min–24h), checkout.session.expired webhook for inventory release
- [[raw/stripe-checkout-adjustable-quantity-2025|stripe-checkout-adjustable-quantity-2025]] — Adjustable quantities: adjustable_quantity param (min/max/enabled), defaults (0–99), max up to 999999, inventory reservation pattern, listLineItems post-payment fulfillment
- [[raw/stripe-checkout-pay-what-you-want-2025|stripe-checkout-pay-what-you-want-2025]] — Pay-what-you-want: custom_unit_amount on Price, preset/min/max bounds, limitations (1 item, no discounts/recurring), tips/donations use cases (1 CDN image)
- [[raw/stripe-checkout-payment-methods-2025|stripe-checkout-payment-methods-2025]] — Payment methods: dynamic (Dashboard settings + eligibility) by default; override with payment_method_types; multiple PMs still reordered by location
- [[raw/stripe-checkout-guest-customers-2025|stripe-checkout-guest-customers-2025]] — Guest customers: sessions without Customer object; grouped by card/email/phone; read-only, no new charges; customer_creation param; Customers tab export only

## Related raw API references

The November 7, 2026 selectors below provide navigation only. They leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-payments-checkout-collect-additional-info-2026-11-07|payments/checkout/collect-additional-info · 2026-11-07]]

- [[raw/stripe-payments-checkout-custom-domains-2026-11-07|payments/checkout/custom-domains · 2026-11-07]]
  - Stripe-hosted page `?payment-ui=stripe-hosted` (uncollected)
  - Full embedded page `?payment-ui=embedded-page` (uncollected)

- [[raw/stripe-payments-checkout-managing-limited-inventory-2026-11-07|payments/checkout/managing-limited-inventory · 2026-11-07]]
  - Full page `?ui=full-page` (uncollected)
  - Embedded form `?ui=checkout-form` (uncollected)

- [[raw/stripe-payments-checkout-name-collection-2026-11-07|payments/checkout/name-collection · 2026-11-07]]
  - Full page `?ui=full-page` (uncollected)
  - Embedded form `?ui=checkout-form` (uncollected)

- [[raw/stripe-payments-checkout-pay-what-you-want-2026-11-07|payments/checkout/pay-what-you-want · 2026-11-07]]
  - Full page `?ui=full-page` (uncollected)
  - Embedded form `?ui=checkout-form` (uncollected)

- [[raw/stripe-payments-checkout-phone-numbers-2026-11-07|payments/checkout/phone-numbers · 2026-11-07]]
  - Full page `?ui=full-page` (uncollected)
  - Embedded form `?ui=checkout-form` (uncollected)

- [[raw/stripe-payments-checkout-product-catalog-2026-11-07|payments/checkout/product-catalog · 2026-11-07]]

- [[raw/stripe-payments-checkout-promotional-emails-consent-2026-11-07|payments/checkout/promotional-emails-consent · 2026-11-07]]
  - Full page `?ui=full-page` (uncollected)
  - Embedded form `?ui=checkout-form` (uncollected)

- [[raw/stripe-payments-collect-addresses-2026-11-07|payments/collect-addresses · 2026-11-07]]
  - Full page `?ui=full-page` (uncollected)
  - Embedded form `?ui=checkout-form` (uncollected)

- [[raw/stripe-payments-checkout-how-checkout-works-2026-11-07|2026-11-07 Checkout variant index]] — navigation-only capture linking Full hosted page (`payment-ui=stripe-hosted`), Full embedded page (`embedded-page`), Embedded form (`checkout-form`), and Elements (`checkout-elements`); no linked body or runtime behavior was captured.

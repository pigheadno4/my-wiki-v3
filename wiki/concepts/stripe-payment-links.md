---
title: "Stripe Payment Links"
type: concept
category: technology
tags: [stripe, payment-links, no-code, buy-button, adaptive-pricing, invoicing]
---

## Stripe Payment Links

Stripe's no-code shareable payment URL product. Customers pay on a Stripe-hosted page without coding required. The 2026-11-07 [[source-stripe-payment-links]] overview describes a 40+ payment-method catalog, 30+ languages, and Adaptive Pricing for local-currency display; dynamic methods are filtered for eligibility and availability varies by product, so the catalog count is not a per-checkout display guarantee.

## Key Features

| Feature | Detail |
| --- | --- |
| UI | Stripe-hosted page |
| UI customization | Limited — 20 preset fonts, 3 border radius, custom logo/background/button color |
| Integration effort | Hosted shareable link: no website code. Embedded buy button: paste a script and web component; existing-customer reuse also requires server authentication and CustomerSession creation. See [[source-stripe-payment-links]]. |
| Language | Auto-matches browser language (30+ languages) |
| Currency | General Payment Links create guidance describes Adaptive Pricing as enabled for local-currency presentation; the 2026-11-07 automatic-surcharge private preview explicitly excludes it. See [[stripe-adaptive-pricing]] and [[source-stripe-payment-links]]. |
| Payment methods | 40+ catalog; dynamically displayed methods filter for eligibility and vary by product, with Dashboard management (2026-11-07 overview) |
| Automatic receipts | Yes |
| No-code refunds | Yes |
| Reusability | Reuse multiple times with multiple customers, or limit the number of completed Checkout Sessions; the link auto-deactivates at that count, which can precede delayed payment clearance. |

> [!warning] Contradiction
> The general create guide says Adaptive Pricing is “always enabled,” while the 2026-11-07 customize capture says its API-only US automatic-surcharge private preview is incompatible with it. That preview requires a preview API version and surcharge-provider app/onboarding, supports one-off or customer-chosen prices and cards or Apple Pay, and excludes subscription links. This scoped exception does not establish eligibility or a universal runtime outcome for other links. See [[raw/stripe-payment-links-customize-2026-11-07|2026-11-07 customize capture]].

## What You Can Do

- Share link over email, SMS, social media
- Embed a **buy button** on your website
- Track with URL parameters and UTM codes
- Collect addresses and phone numbers
- Charge for shipping (multiple rates)
- Add promotion codes, upsells, and optional items
- Let customers edit quantities
- Let customers choose what to pay (tips/donations)
- Create subscription payment links
- Manage payment methods from Dashboard without code

**Checkout Studio route (2026-11-07 overview):** The [[source-stripe-payment-links]] overview links a Payment Links management route labeled **Private preview** for configuration, performance monitoring, and experiments across Checkout integrations. The overview link does not establish account access, eligibility, or experiment results.

- [[source-stripe-get-started-account-profile#November 2026 Stripe account business profile]] — adding an active customer-choice Payment Link to a Stripe business profile.

## Payment Links vs Invoicing

| | Payment Links | Invoicing |
| --- | --- | --- |
| Customer | Anyone with the link | Specific individual or business |
| Reusability | Reuse many times | Can't reuse; duplicate and edit |
| Partial payments / plans | ✗ | ✓ |
| Customers edit quantities | ✓ | ✗ |
| Customers choose price | ✓ | ✗ |
| Upsells and optional items | ✓ | ✗ |
| Quote → Invoice flow | ✗ | ✓ |
| Smart Retries | Subscription links only | ✓ |
| Reconciliation | URL parameters | Auto-reconciliation |
| Stripe Tax | ✓ | ✓ |

- [[raw/stripe-invoicing-2026-11-07]] — Dated Stripe Invoicing documentation hub.

## API Key Details

- **Create**: `stripe.paymentLinks.create({ line_items: [{ price, quantity }] })`
- **Line items**: up to 20 for flat-rate prices; customer-defined pricing uses a `custom_unit_amount` Price ID as the sole line item with quantity `1` (2026-11-07 create guide). Inline fixed `price_data.unit_amount` is a separate fixed-product example. See [[source-stripe-payment-links]].
- **Inline price**: use `price_data` to create product + price in one call
- **Subscriptions.** Include a recurring Price in `line_items` to create a subscription. To offer an optional trial, set `subscription_data.trial_period_days`. The [[source-stripe-payment-links#December 29, 2026 · Create a payment link|creation guide]] uses seven days as an example. For Payment Link updates, `subscription_data` requires at least one line item with a recurring price.
- **Customer-defined price**: set `custom_unit_amount: { enabled: true }` on Price object
- **Override payment methods**: ordinary Payment Links can specify `payment_method_types`. Managed Payments links use Stripe’s dynamic selection. [[source-stripe-managed-payments-payment-links]]
- **Pricing models (November 7, 2026 create guide)**: Flat rate or tiered for recurring products, and flat rate or package for one-off products. The April and November catalog overviews mark tiered, usage-based, and decimal amounts Disallowed for Payment Links. The flat-rate API examples do not resolve the tiered mismatch or establish compatibility for all price subtypes. See [[source-stripe-products-prices]].

- [[source-stripe-api-payment-link-create]] — November 2026 Create API reference for line-item limits, application fees and resulting Checkout Session settings.
- [[source-stripe-api-payment-link-object]] — November 2026 object reference for URL and active state, response expansion and Checkout settings.
- [[source-stripe-payment-links#Retrieve the full list of line items]] — November 2026 API reference for full, paginated line-item retrieval.

- [[source-stripe-api-payment-link-create#September 2024 Acacia Payment Link payment methods|September 2024 Acacia Payment Link payment methods]] — Dated Multibanco, Twint and Zip enum additions on Payment Link requests and responses.

- [[source-stripe-payment-links#December 2024 Acacia Payment Link trial period update|December 2024 Acacia Payment Link trial period update]] — 2024-12-18.acacia changelog for updating the free-trial length on future subscriptions through an ordinary link.

## PHP 21.3.0 Update Surface

The PHP SDK's Payment Link update parameters add `application_fee_amount`, `application_fee_percent`, `on_behalf_of` and `transfer_data` (destination plus optional amount). The `2026-08-26.dahlia` changelog applies ordinary Payment Link Connect updates to future Checkout Sessions and preserves existing active Sessions. Connect eligibility still depends on the account and flow. The separate Managed Payments path excludes Connect and fixes its Managed Payments setting at creation. [[source-github-stripe-php]] · [[source-stripe-managed-payments-payment-links]]

## PHP 22.0.0 Scope Boundary

Payment Link create/update still accept `payment_method_types` in this version; selected Checkout/PaymentIntent/SetupIntent request removals must not be applied here. Create line-item inline product data adds `tax_details` with optional `performance_location`/`tax_code`. Method/tax contracts do not establish merchant eligibility. Source: [[source-github-stripe-php]].

## Checkout Customization

| Feature | API param | Notes |
| --- | --- | --- |
| Completed-session use limit | `restrictions.completed_sessions.limit` | Counts completed Checkout Sessions (signaled by `checkout.session.completed`); auto-deactivates when reached, even if a delayed payment has not cleared. |
| Custom deactivation message | `inactive_message` | Shown when link is deactivated/limit reached |
| Billing address | `billing_address_collection` | `required` or `auto` |
| Shipping address | `shipping_address_collection.allowed_countries` | Supply two-letter ISO country codes. On completion, read `collected_information.shipping_details` on the Checkout Session, also included in `checkout.session.completed`. |
| Phone number | `phone_number_collection` | Required field on checkout |
| Business/individual name | `name_collection.business` / `.individual` | Saved to `collected_information` |
| Tax IDs | Dashboard setting | Appears on invoices |
| Automatic tax | `automatic_tax.enabled: true` | With the default `auto` setting, Checkout collects the minimum fields needed for tax calculation. Setting `billing_address_collection` to `required` always collects the billing address. |
| Terms of service | `consent_collection.terms_of_service: 'required'` | Requires ToS URL in Public details |
| Custom fields | `custom_fields[]` | Payment Link updates allow up to three fields and exclude `ui_mode=elements`. Field types include text/numbers/dropdown; max 255; dropdown: 10 Dashboard / 200 API |
| Adjustable quantities | `line_items[].adjustable_quantity` | `enabled: true`, `minimum`, `maximum` |
| Trial without payment details | `payment_method_collection` set to `if_required` | For subscription products only, set `subscription_data.trial_period_days` and `subscription_data.trial_settings.end_behavior.missing_payment_method`. |
| Custom domain | Dashboard setting | Use your subdomain instead of `buy.stripe.com` |

**URL parameters**: `prefilled_email`, `locked_prefilled_email` (takes precedence over prefilled_email), `prefilled_promo_code`, `locale`; `prefilled_amount` sets an editable starting amount only for pay-what-you-want links, with a positive smallest-unit value within configured minimum/maximum. Invalid values fall back to the stored preset or empty state; fixed-price links ignore it and multi-currency behavior is restricted. See [[source-stripe-payment-links]] (2026-11-07 customize capture).

- [[source-stripe-payment-links#January 2025 Acacia Payment Link phone collection update|January 2025 Acacia Payment Link phone collection update]] — 2025-01-27.acacia changelog for toggling phone-number collection on an existing ordinary Payment Link.
- [[source-stripe-payment-links#March 2025 Basil Payment Link custom field defaults|March 2025 Basil Payment Link custom field defaults]] — Basil documents text, numeric and dropdown custom-field `default_value` on Payment Link Create, Update and Object, with payment-page prefill.

- [[source-stripe-payment-links#May 2026 Dahlia Payment Link card brand restrictions|May 2026 Dahlia Payment Link card brand restrictions]] — The May 2026 Dahlia Payment Link Create and Update release documents `brands_blocked` and the restriction on blocking every supported brand.

## Automatic surcharge preview (2026-11-07 customize guide)

The [[source-stripe-payment-links]] customize capture describes an API-only US private preview for one-off and customer-chooses-what-to-pay links, limited to cards and Apple Pay. It requires provider-app onboarding and a preview API version; it excludes subscription links and Adaptive Pricing. Stripe Tax can be used with its surcharge tax behavior setting. The merchant must verify legal and network-rule compliance; this capture does not establish access or a successful charge.

## Buy Button (Embedded)

- **Embed**: `<stripe-buy-button>` web component + `<script src="https://js.stripe.com/v3/buy-button.js">`; uses publishable key — update embed code if key revoked
- **2 layouts**: simple button or card widget; customizable colors/shapes/fonts/CTA/language
- **3 attributes**:
  - `client-reference-id` — reconciliation string of up to 200 permitted characters. Invalid values are silently discarded and checkout remains usable. Stripe includes valid values in `checkout.session.completed` when the customer completes the Checkout Session. Payment clearance can follow later.
  - `customer-email` — prefills an uneditable email; invalid values are silently discarded while checkout remains usable
  - `customer-session-client-secret` — pass the secret from a server-created CustomerSession after authenticating the existing customer; use `customer_account` for a customer-configured Account or `customer` for Customer v1. See [[source-stripe-payment-links]].
- **CustomerSession**: create server-side; provide `client_secret` within 30 min; expires 30 min after providing; **never cache — generate fresh per render**
- **CSP**: `frame-src` + `script-src` must allow `https://js.stripe.com`
- **Limitation**: requires website domain; test locally via Python SimpleHTTPServer or `http-server` npm

## Tracking and Reconciliation

- **UTM codes**: append `utm_source`, `utm_content`, `utm_medium`, `utm_term`, `utm_campaign` to URL; max 150 chars; requires `redirect` confirmation behavior; invalid values silently discarded
- **`client_reference_id`**: unique string attached to Checkout Session; sent in `checkout.session.completed` webhook; max 200 chars; **do not include secrets** — links may appear in unexpected places
- **Post-payment**: `after_completion: { type: 'redirect', redirect: { url } }` on payment link
- **Webhook fulfillment**: Use `checkout.session.completed` for reconciliation; for a paid order, fulfill only when the Checkout Session's `payment_status` is `paid`. Delayed bank debits or vouchers can complete Checkout before payment clears (which may take 2–14 days), so wait for `checkout.session.async_payment_succeeded` and handle `checkout.session.async_payment_failed`. A no-cost order can have `payment_status: 'no_payment_required'`; apply its separate fulfillment terms rather than treating that status as a paid charge. See [[source-stripe-payment-links]] and [[source-stripe-checkout-fulfillment]].

## Sharing and Lifecycle

- **Share**: copy URL from Dashboard or use `paymentLink.url` from API; share via email/SMS/social/website/app
- **QR code**: generate in Dashboard; **never expires**; if link deactivated → QR redirects to expiration page
- **Buy button**: embed on website via Dashboard → copy/paste code
- **Deactivate**: set `active: false` (API) or Dashboard overflow menu → Deactivate; **cannot delete**, only deactivate/reactivate

- [[source-stripe-payment-links#Update an existing Payment Link]] — November 2026 Update API reference for link state, metadata and the effect of `submit_type` on the returned URL hostname.

- [[source-stripe-payment-links#July 2026 Dahlia Payment Link Update parameters|July 2026 Dahlia Payment Link Update parameters]] — Dated API Update inputs for shipping options, consent collection and intended future usage.

## Promotions, Upsells, and Optional Items

- **Promotion codes**: `allow_promotion_codes: true`; create coupon → promo code in Dashboard; use `prefilled_promo_code` URL param to prefill; **caveat**: one-time Payment Links create guest customers by default, so promotion codes restricted to first-time orders won’t work as expected. See [[source-stripe-payment-links]].
- **Subscription upsells**: the guide documents setup on the Dashboard Price detail page; selecting an upsell immediately applies it to eligible Payment Links using that price, such as a monthly-to-yearly option during checkout. The guide does not establish that Dashboard setup is the only channel. See [[source-stripe-payment-links]].
- **Optional items**: up to 10; `optional_items: [{ price, quantity, adjustable_quantity? }]`; supports min/max quantity
- **Cross-sells**: product-level config in Dashboard; auto-adds optional item across all eligible payment links for that product; **cross-sells won't appear if `optional_items` is set on the payment link directly**

- The November 2026 Create API supports up to 20 combined line items and optional items, with at most 10 optional items. [[source-stripe-api-payment-link-create]]

## Shipping Rates

- **API**: `stripe.shippingRates.create({ display_name, type: 'fixed_amount', fixed_amount: { amount, currency }, delivery_estimate: { minimum/maximum: { unit: 'business_day', value } } })`
- **Add to link**: `shipping_options: [{ shipping_rate: id }]`
- **Constraint**: shipping rates work with **one-time prices only** — not recurring/subscription prices
- Requires collecting billing + shipping address first

- [[source-stripe-payment-links#July 2026 Dahlia Payment Link Update parameters|July 2026 Dahlia Payment Link Update parameters]] — Dated Update route for up to five existing rates and empty-array clearing.

## Key Constraints

- No support for partial payments or payment plans
- Smart Retries and reminder emails only available for **subscription** payment links
- Customer-chooses model: **no recurring payments**; the create guide showed a default Dashboard maximum of 10,000.00 SGD on 2026-04-20 and 10,000.00 USD on 2026-11-07, with a Stripe Support route to request an increase. These are capture-specific wordings, not a verified maximum for every merchant. See [[source-stripe-payment-links]].
- Some bank debits and vouchers can take 2–14 days to confirm. Use webhooks to confirm the payment has cleared before fulfillment.
- Mobile (iOS Dashboard app): product/subscription links only — customer-chooses not supported
- PCI compliance handled by Stripe

- [[source-stripe-connect-payment-links#November 2026 Connect Payment Links]] — Connect Payment Links charge-type scope, Dashboard transfer steps and webhook evidence.

## Related Concepts

- [[paypal-payment-links]] — PayPal's equivalent (4 options: link/buy button/cart/QR; one-time only; no subscriptions)
- [[source-stripe-checkout-sessions]] — Checkout Sessions API (code-based alternative)

## Sources

- [[source-stripe-payment-links#November 2026 · payments/no-code/charge-shipping]] — November 7, 2026 shipping guide for one-time Payment Link prices, Dashboard setup and API rate creation and attachment.

- [[source-stripe-no-code]] — Related navigation for Payment Links — the November 7, 2026 no-code overview places reusable online payment links alongside in-person payments, mobile card entry, recurring billing and Dashboard Workflows.
- [[source-stripe-no-code-get-started]] — November 7, 2026 no-code integration guide covering customer-choice Payment Link restrictions, recurring donation setup, quote conversion and Dashboard mobile payments. Customer-choice links allow one item at quantity 1 and exclude discounts, promotion codes, optional items and recurring payments.
- [[source-stripe-no-code-payment-links]] — November 7, 2026 no-code guide to Dashboard Payment Link creation, customer-chosen pricing limits, iOS restrictions, QR codes, link deactivation and delayed payment confirmation.
- [[source-stripe-payment-links-post-payment]] — November 7, 2026 Payment Links guide covering post-payment tracking, delayed confirmation, fulfillment, redirects, analytics limitations and Dashboard refunds.


- [[source-stripe-payment-links]] — Payment Links overview, features table, Invoicing vs Payment Links comparison, API creation details
- [[source-stripe-inapp-digital-goods-payment-links]] — April/November 2026 iOS digital-goods guide: a static Dashboard Payment Link needs no application endpoint for link creation, while production fulfillment calls for a trusted webhook endpoint or receiver; US/EEA Apple Pay is a dated can-accept statement, and `client_reference_id` is reconciliation context rather than authenticated identity (https://docs.stripe.com/mobile/digital-goods/payment-links; old raw/stripe-inapp-digital-goods-payment-links-2025.md:8-14,123-129,142-146; new raw/stripe-mobile-digital-goods-payment-links-2026-11-07.md:9-15,122-128,141-145).
- [[source-stripe-managed-payments-payment-links]] — Managed Payments variant in the April/November 2026 guides. The setting belongs to the Payment Link at creation and applies to resulting resources as applicable. This variant uses dynamic payment methods and excludes Connect. Its subscription authorization covers Managed Payments charges, with separate consent for outside charges.

## December 2026 documentation

- [[source-stripe-changelog-endive-2026-10-28-scalapay-payment-method-support-payment-links#December 29, 2026 · Adds support for requesting Scalapay Payment Links|Adds support for requesting Scalapay Payment Links]] — Stripe `2026-10-28.endive` changelog for explicit Scalapay selection on Payment Link creation and update and the corresponding object field.
- [[source-stripe-changelog-endive-2026-11-18-payment-links-update-capture-method#December 29, 2026 · Allows updating the capture method on payment links|Allows updating the capture method on payment links]] — Stripe `2026-11-18.endive` changelog for updating `payment_intent_data.capture_method` on an existing Payment Link while retaining its shared URL.

- [[source-stripe-payment-links#December 29, 2026 · Create a payment link|Create a payment link]] — December 29, 2026 Stripe Dashboard and API guide to creating Payment Links, subscription billing dates and link-use limits.
- [[source-stripe-payment-links#December 29, 2026 · Customize checkout for Payment Links|Customize checkout for Payment Links]] — December 29, 2026 Stripe Payment Links checkout customization guide covering shipping address collection, the completed Checkout Session field `collected_information.shipping_details` and the automatic surcharge private preview.

- [[source-stripe-payment-links#December 29, 2026 · Update a payment link|Update a payment link]] — December 29, 2026 Stripe Payment Link Update REST reference for `vipps` in `payment_method_types` and the `submit_type=pay` button label.

- [[source-stripe-no-code-get-started#December 29, 2026 · Design a no-code integration|Design a no-code integration]] — December 29, 2026 no-code guide to Payment Link pricing, recurring donations, quote review and conversion, and phone payment options.
- [[source-stripe-api-payment-link-create#December 29, 2026 · Create a payment link|Create a payment link]] — December 29, 2026 Payment Link Create API reference for `vipps` in `payment_method_types` and the `submit_type=pay` button label.
- [[source-stripe-api-payment-link-object#December 29, 2026 · The Payment Link object|The Payment Link object]] — December 2026 Payment Link object reference covering non-live status, payment method types and the `pay` button label.

- [[source-stripe-connect-payment-links#December 29, 2026 · Create payment links with Connect|Create payment links with Connect]] — Stripe Connect Payment Links guide covering charge routing, application fees and Accounts v1 and v2 branding.
- [[source-stripe-payment-links-post-payment#December 29, 2026 · After a payment link payment|After a payment link payment]] — December 29, 2026 Payment Links guide covering post-payment tracking, fulfillment, Workflows alerts for delayed Checkout payment failures, redirects, analytics and refunds.
- [[source-stripe-get-started-account-profile#December 29, 2026 · Stripe profiles|Stripe profiles]] — December 2026 Stripe profiles guide for adding an active Customers choose what to pay Payment Link and managing business profile visibility.

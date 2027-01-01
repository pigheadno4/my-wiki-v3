---
title: "Stripe Payment Links Overview"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payment-links"
raw_files:
  - "stripe-payment-links-customize-2026-12-29.md"
  - "stripe-payment-links-create-2026-12-29.md"
  - "stripe-api-payment-link-update-2026-12-29.md"
  - "stripe-payments-no-code-charge-shipping-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-07-29-payment-links-update-endpoint-new-parameters-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-08-26-adds-connect-parameters-to-the-payment-link-update-method-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-05-27-adds-card-brand-restrictions-to-payment-links-2026-11-07.md"
  - "stripe-changelog-acacia-2024-12-18-add-trial-days-update-payment-links-api-2026-11-07.md"
  - "stripe-changelog-acacia-2025-01-27-add-phone-number-collection-update-payment-links-api-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-default-value-payment-links-custom-fields-2026-11-07.md"
  - "stripe-api-payment-link-retrieve-line-items-2026-11-07.md"
  - "stripe-api-payment-link-update-2026-11-07.md"
  - "stripe-payment-links-2026-11-07.md"
  - "stripe-payment-links-create-2026-11-07.md"
  - "stripe-payment-links-share-2026-11-07.md"
  - "stripe-payment-links-buy-button-2026-11-07.md"
  - "stripe-payment-links-customize-2026-11-07.md"
  - "stripe-payment-links-promotions-2026-11-07.md"
  - "stripe-payment-links-overview-2025.md"
  - "stripe-payment-links-create-2025.md"
  - "stripe-payment-links-share-2025.md"
  - "stripe-payment-links-track-2025.md"
  - "stripe-payment-links-buy-button-2025.md"
  - "stripe-payment-links-customize-2025.md"
  - "stripe-payment-links-shipping-2025.md"
  - "stripe-payment-links-promotions-2025.md"
tags: [stripe, payment-links, no-code, invoicing, adaptive-pricing, buy-button]
---

## December 29, 2026 · Customize checkout for Payment Links

When a customer completes a Payment Link Checkout Session with shipping address collection enabled, the December 29 guide directs integrations to read the address from `collected_information.shipping_details` on the Checkout Session. Stripe also includes the address in the `checkout.session.completed` payload and displays it in Dashboard payment details.

- In the Dashboard, selecting billing only or billing and shipping makes the selected address fields required. For API creation, use `shipping_address_collection` with `allowed_countries` as two-letter ISO codes. Billing collection uses `required` for every checkout or `auto` when necessary (lines 74–104).
- A configured use limit counts completed Checkout Sessions and automatically deactivates the link at the limit. Customers then see the default or customized message (lines 13–31 and 41–54).
- Use dedicated collection settings for customer information. Never use custom fields for personal, protected, sensitive or legally restricted information. Consult legal counsel or compliance staff about saving and using payment details (lines 64–145, 204–206 and 256–262).
- `prefilled_amount` supplies an editable starting amount only for pay-what-you-want links. Use a positive integer in the default currency’s smallest unit within the configured bounds. Invalid values fall back to the stored preset or an empty field. Fixed-price links ignore it. The preset prevents automatic local-currency selection, and specifying a non-default `currency` at link creation raises an error (line 302).
- Automatic surcharge requires private-preview access, provider app installation and onboarding, a preview `Stripe-Version` on API creation, `automatic_surcharge[enabled]=true` and a calculation basis of `total_before_tax` or `total_after_tax`. The merchant must verify provider compliance with applicable laws and card network rules in each jurisdiction (lines 354–407).

> [!warning] Contradiction
> The general currency section describes automatic local-currency payment through Adaptive Pricing for every shared link (line 252). The API-only US automatic surcharge private preview explicitly excludes Adaptive Pricing and subscription links. It supports one-off products and customer-chosen pricing, with surcharges only for cards and Apple Pay. Unsupported payment methods incur no surcharge (lines 386 and 413).

On November 7, 2026, the guide named `shipping_details` on the completed Checkout Session. On December 29, 2026, it names and links `collected_information.shipping_details` (line 104 in each capture). Both retain the same shipping country requirement, completion event and Dashboard lookup (lines 98–104 in each). The revised path tells integrations where to look without establishing a migration date, API version boundary or removal of the earlier field. The automatic surcharge example changes from `2026-10-28.preview` to `2026-12-16.preview` while the requirement remains a preview API version (November lines 392–407, December lines 382–397). The webhook glossary changes its description and the URL parameter table consolidates rows without changing the named event or parameter rules (November lines 31, 104, 229, 248 and 299–313, December lines 31, 104, 229, 248 and 299–303).

Evidence — [[raw/stripe-payment-links-customize-2026-12-29|Customize checkout for Payment Links, December 29]] · Collect customer addresses and phone numbers, lines 64–112, especially API → Collect an address, lines 96–104. Customize checkout with URL parameters, lines 285–305. Collect surcharges, lines 354–413.

## December 29, 2026 · Create a payment link

A subscription starts when the customer completes checkout through a Payment Link, with billing beginning on the checkout date or when an included free trial ends. The link’s payment limit controls how many times customers can use the link and cannot cap subscription installments.

- A Payment Link cannot set a subscription’s billing date, end date or payment count. To end billing after a set number of payments, set a cancellation date on the subscription after the customer subscribes. Use Checkout Sessions for a specific billing date (lines 39–43).
- Merchants can create links in the Dashboard or through the API. For an API subscription, use a recurring Price in `line_items`. A trial is optional, and the seven days in `subscription_data[trial_period_days]` are an example (lines 7–9, 20–27 and 91–99).
- Customer-chosen amounts support one-time donations but exclude recurring payments and recurring donations. The Dashboard default maximum is 10,000.00 USD. Merchants can request an increase through Stripe Support. The API uses a variable Price as the sole item at quantity `1`. The iOS Dashboard app supports product and subscription link creation only (lines 17–18, 29–37 and 101–124).
- Bank debits and vouchers may take 2–14 days to confirm. Use webhooks to check that payment has cleared before fulfillment (line 143).

On November 7, 2026, the introduction described no-code creation, and the guide went directly from Dashboard setup to the API instructions. It already showed a recurring Price and an optional trial (lines 7, 33–41 and 85–93). On December 29, 2026, the introduction names both Dashboard and API creation, and a new section explains subscription start and billing dates, distinguishes link uses from subscription payments, and directs merchants to cancellation dates or Checkout Sessions for scheduling (lines 7, 39–47 and 91–99). Both captures support one-time donations and exclude recurring donations under customer-chosen pricing (line 18 in each). The edit clarifies the documented scheduling limits without establishing a service change or rollout date.

Evidence — [[raw/stripe-payment-links-create-2026-12-29|Create a payment link, December 29]] · December 29, 2026, Subscriptions created with payment links, lines 39–43. Dashboard pricing and creation, lines 15–37. API subscription and variable pricing, lines 91–120. Mobile and payment confirmation, lines 122–145.

## December 29, 2026 · Update a payment link

The December 29, 2026 Payment Link Update reference lists `vipps` as a `payment_method_types` option and describes `submit_type=pay` as displaying ‘Pay’ while retaining `buy.stripe.com`. An API integration updates an existing link by ID and receives the updated Payment Link.

- Send `POST /v1/payment_links/{id}` with the required link ID. The monthly Price and link creation steps prepare the example. Its metadata update returns a link with `livemode=false` (lines 9–25, 68–71, 101–102 and 283–285).
- Pass an empty string for `payment_method_types` to enable dynamic methods using Dashboard settings. Changing `submit_type` can affect the returned URL hostname. The reference leaves previously shared URLs unspecified (lines 191–192 and 256–272).
- `application_fee_amount` requires no line items with recurring prices. `application_fee_percent` and `subscription_data` each require at least one line item with a recurring price. The percentage ranges from 0 to 100 with at most two decimal places. Optional items can separately use one-time or recurring Prices (lines 113–117, 169–170 and 274–275).
- A link supports up to 10 optional items and 20 combined line items and optional items. Stripe supports up to three custom fields. Neither `custom_fields` nor `custom_text` can be set when `ui_mode=elements` (lines 134–138, 157–158 and 169–170).
- With the default `billing_address_collection=auto`, Checkout collects billing address information only when necessary and collects the minimum fields needed for automatic tax calculation. Setting `required` always collects the billing address (lines 122–129).

On November 7, 2026, the Update request enum went directly from `us_bank_account` to `wechat_pay`, and `submit_type=pay` described a ‘Buy’ button (lines 191–239 and 255–271). On December 29, 2026, the enum includes `vipps` and the button description says ‘Pay’ (lines 191–240 and 256–272). Both captures retain `buy.stripe.com` for `pay`, default `auto` and the empty-string option for dynamic payment methods. The cURL example adds a trailing colon to the secret-key argument and moves from `2026-10-28.endive` to `2026-12-16.endive` (both captures, lines 20–25). The post-purchase invoice link changes destination without changing the `customer_creation=if_required` rule (both captures, lines 140–147). These edits establish neither a minimum API version nor a rollout date or account eligibility for Vipps.

Evidence — [[raw/stripe-api-payment-link-update-2026-12-29|Update a payment link, December 29]] · December 29, 2026, Prerequisites lines 9–16, Request lines 18–25, Response lines 68–71, Parameters lines 99–105, 113–147, 157–170, 191–240 and 256–275, Returns lines 283–285.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · payments/no-code/charge-shipping

The November 7, 2026 no-code shipping guide independently confirmed the April guide’s one-time-price restriction for Payment Link shipping rates in both the Dashboard and API. It also described address collection, rate creation and attaching a rate to a new link.

- In the Dashboard, the guide instructed merchants to collect billing and shipping addresses, select destination countries and choose an existing shipping rate or add a new one (raw lines 15–19).
- The API guide identified `type` and `display_name` as the minimum inputs for creating a shipping rate. Its cURL example used `fixed_amount` with an amount of `500` in `usd` and an estimated delivery window of 5–7 business days. The prose spelled the parameter `deliver_estimate`, while the request used `delivery_estimate` (raw lines 26–38).
- The Payment Link creation example required billing address collection, limited shipping addresses to the US and attached the rate ID through `shipping_options[0][shipping_rate]`. The destination, amount, currency and delivery window were example choices. Both integration paths limited shipping rates to one-time prices (raw lines 19, 29–38 and 41–50).

## Summary

Payment Links provide shareable URLs for Stripe-hosted checkout pages. The six 2026-11-07 captures cover the overview, creation, sharing, buy button, checkout customization, and promotions; eight 2026-04-20 raw files retain the earlier overview and separate create, share, track, buy-button, customize, shipping, and promotions guidance. Each dated capture describes its own URL. The newer URL-parameter comparison made no substantive update, so tracking guidance below remains attributed to the older track raw. These documents describe product behavior, not a verified merchant configuration or completed transaction. See [[stripe-payment-links]] and [[stripe]].

- [[source-stripe-checkout-quickstart#September 2025 Clover Stripe.js Checkout redirect removal]] — 2025-09-30.clover Stripe.js release. Dated redirectToCheckout removal and hosted redirect routes.

## Product choice and availability

- **Hosted link:** Create and share a Stripe-hosted page through the Dashboard without website code. A buy button instead requires website embed code; using an existing customer through that button also requires server authentication and a CustomerSession.
- **Payment methods:** The overview describes a 40+ method catalog managed in Dashboard. Dynamic display filters for eligibility and method availability varies by product; the figure is not a per-buyer or per-link display guarantee.
- **Language, currency, reuse:** The overview describes browser-language matching across 30+ languages, local-currency presentation through Adaptive Pricing, and repeated sharing with an optional purchase limit. It does not promise unlimited volume or every currency for every customer.
- **Subscription links:** The overview comparison limits Smart Retries and reminder-email recovery to subscription Payment Links. The customer-chooses-what-to-pay model is not a recurring-payment or recurring-donation path.
- **Checkout Studio:** The November overview links a Payment Links management route labeled **Private preview**. The create and customize guides also link Studio for management or branding. These links do not establish account access or an experiment result.

| Capability | Payment Links | Invoicing |
| --- | --- | --- |
| Customer | Anyone with the link | A specific customer |
| Partial payments or plans | No | Yes |
| Editable quantity and chosen price | Yes, where configured | No in the overview comparison |
| Upsells or optional items | Yes | No in the overview comparison |
| Quote to invoice | No | Yes |
| Smart Retries and reminders | Subscription links only | Available for automatic collection |
| Reconciliation | URL parameters | Automatic bank-payment reconciliation |

This table reflects the dated overview comparison, not an account-specific feature test. See the new overview at [[raw/stripe-payment-links-2026-11-07]] (lines 73–107) and older overview at [[raw/stripe-payment-links-overview-2025]] (lines 41–64).

- [[source-stripe-mb-way#October 2025 Clover MB WAY Checkout and Payment Links]] — 2025-10-29.clover reference. Dated MB WAY Checkout and Payment Link support and related availability context.

- [[source-stripe-managed-payments-changelog#April 2026 Dahlia Managed Payments API surface]] — 2026-04-22.dahlia reference. Dated Managed Payments Checkout and Payment Link activation and object surfaces.

## Creation, pricing, and payment state

The create guide distinguishes fixed-price products or subscriptions from customer-chosen amounts for tips, donations, or pay-what-you-want sales. Its Dashboard flow supports an optional suggested amount and minimum/maximum for the latter. For fixed products, the API can use a Price ID in `line_items` or inline fixed `price_data`; a subscription can use a recurring Price and `subscription_data.trial_period_days`. The older fixed inline `price_data.unit_amount` sample is not the variable-price handoff. For customer-chosen pricing, first create a Price with `custom_unit_amount[enabled]=true`, then use that Price ID as the sole Payment Link line item with `quantity=1`. The guide allows up to 20 flat-rate line items, while the customer-chosen path has one item with quantity one. These example paths do not establish a new universal ban on fixed inline prices. [Create capture](../../raw/stripe-payment-links-create-2026-11-07.md#L39-L113).

The 2026-04-20 create guide states a default Dashboard maximum of **10,000.00 SGD** for customer-chosen amounts; the 2026-11-07 same-URL capture says **10,000.00 USD**. Both give a Stripe Support route for an increase. The captures do not explain the currency difference or verify the effective maximum for a particular merchant. The iOS Dashboard app example creates product or subscription links, not customer-chosen links. `payment_method_types` can specify a method set instead of the Dashboard-managed dynamic set. Bank debits and vouchers may take **2–14 days** to confirm; use payment-clearance webhooks before fulfillment. Link creation, a browser return, or `checkout.session.completed` for a delayed method is not itself settlement. [Old maximum](../../raw/stripe-payment-links-create-2025.md#L29-L33), [new maximum and mobile](../../raw/stripe-payment-links-create-2026-11-07.md#L29-L36), [methods and delayed confirmation](../../raw/stripe-payment-links-create-2026-11-07.md#L120-L139).

> [!warning] Contradiction
> The dated create guides broadly say Adaptive Pricing is always enabled for Payment Links. The 2026-11-07 customize guide explicitly says its API-only automatic-surcharge private preview is incompatible with Adaptive Pricing. Keep that specialized exception and its access conditions; neither statement establishes a universal runtime resolution for every link or account. [Create wording](../../raw/stripe-payment-links-create-2026-11-07.md#L143-L145), [customize exception](../../raw/stripe-payment-links-customize-2026-11-07.md#L364-L423).

- [[source-stripe-api-payment-link-create]] — Payment Link Create API and documented creation inputs.

- [[raw/stripe-changelog-basil-2025-07-30-ad-hoc-prices-for-payment-links-2026-11-07]] — 2025-07-30.basil reference. Payment Link Create inline price_data and optional price selector.

- [[raw/stripe-get-started-use-cases-startup-2026-11-07]] — Dated startup setup and Payment Links walkthrough.

### Retrieve the full list of line items

The November 7, 2026 [line-items API reference](https://docs.stripe.com/api/payment-link/retrieve-line-items) distinguishes the first handful of items in a retrieved Payment Link's includable `line_items` property from the full paginated list at `GET /v1/payment_links/{id}/line_items`. The GET takes the Payment Link ID and supports `starting_after`, `ending_before`, and `limit` from 1 to 100 (default 10). The response wraps Line Item objects in `data`, which is empty when no more items remain (raw lines 5–7, 20–24 and 70–86).

The `2026-10-28.endive` cURL example follows setup with a monthly Price. Its separate response fixture shows a one-time T-shirt Price with `livemode=false`, so the two examples do not establish a single observed flow (raw lines 9–24 and 28–68).

- [[source-stripe-checkout-adjustable-quantities#January 2026 Clover LineItem adjustable quantity readback]] — 2026-01-28.clover reference. Dated adjustable quantity readback on Checkout, Payment Links and Quotes.

## Sharing, QR codes, and link state

Copy a URL in Dashboard or read the Payment Link API's `url` field to share it by email, text, social media, website, or app. Dashboard can create or download a PNG QR code and provide buy-button embed code. The QR image itself does not expire; after the underlying link is deactivated, a scan redirects to an expiration page and no new purchase can be finalized through that link. A created Payment Link cannot be deleted. Dashboard deactivation or API `active=false` blocks future purchases; `active=true` reactivates it. None of these link-state actions reverses a completed payment. The November share diff's API-reference URL edits do not establish a runtime API change. [New share guide](../../raw/stripe-payment-links-share-2026-11-07.md#L15-L43), [old share guide](../../raw/stripe-payment-links-share-2025.md#L14-L42).

A configured use limit counts **completed Checkout Sessions**, with `restrictions[completed_sessions][limit]` tied to `checkout.session.completed`. The link deactivates at the configured count; creating or opening a Session is not a consumed use. The deactivation message can be customized with the Dashboard or `inactive_message`. Counting Session completion is distinct from final success for asynchronous payment methods. [Customize capture](../../raw/stripe-payment-links-customize-2026-11-07.md#L13-L62).

- [[source-stripe-api-payment-link-object]] — Payment Link object fields, nullable and includable lists, and lifecycle state.

- [[raw/stripe-api-payment-link-retrieve-2026-11-07]] — Retrieve a Payment Link by ID and find its returned URL and active state.

- [[raw/stripe-api-payment-link-list-2026-11-07]] — List Payment Links and optionally filter on active status.

- [[raw/stripe-get-started-use-cases-startup-2026-11-07]] — Dated startup setup and Payment Links walkthrough.

### Update an existing Payment Link

- [[source-stripe-payment-links#May 2026 Dahlia Payment Link card brand restrictions|May 2026 Dahlia card brand restrictions]] — Dated Update inputs for blocking specific card brands.

The November 7, 2026 [Update API reference](https://docs.stripe.com/api/payment-link/update) documents `POST /v1/payment_links/{id}` and returns the updated link. The required ID identifies the link. The `2026-10-28.endive` example sets a metadata key and shows it on the returned non-live link (raw lines 9–25, 68–71, 99–102 and 282–284).

Changing `submit_type` customizes the checkout text and affects the hostname in the returned `url`. For example, `book` and `donate` use `book.stripe.com` and `donate.stripe.com`. The reference leaves the behavior of previously shared URLs unresolved. `active=false` shows the deactivation page, and `inactive_message` allows up to 500 characters (raw lines 104–105, 149–152 and 255–271).

An empty metadata value clears the named key or, when sent for the whole map, all keys. Link metadata is copied to Checkout Sessions created by the link. The capture leaves changes to already-created Sessions unspecified. Passing an empty string for `payment_method_types` enables dynamic payment methods from Dashboard settings (raw lines 160–161 and 191–192).

The update reference limits fixed application fees to links without recurring items and percentage fees to links with at least one recurring item. Percentage fees are between 0 and 100 with at most two decimal places. `subscription_data` also requires a recurring item. Optional items are capped at 10 and count toward the combined limit of 20 line items and optional items (raw lines 113–117, 157–170 and 273–274).

- [[source-stripe-api-checkout-sessions-create#November 2024 Acacia recurring Checkout submit type]] — 2024-11-20.acacia reference. Recurring Checkout and ordinary Payment Link submit_type additions.

#### December 2024 Acacia Payment Link trial period update

The `2024-12-18.acacia` changelog adds `subscription_data.trial_period_days` to ordinary Payment Link Update. The change sets the trial length for subscriptions created through the link after the update. The Impact section explicitly scopes the change to those later subscriptions. The introductory hyperlink points to the [[source-stripe-api-payment-link-create|Create]] parameter, while the REST row lists Update. The note gives no trial length bounds or handling for Checkout Sessions already open when the link is updated (changelog raw lines 5–21, 63–70).

#### January 2025 Acacia Payment Link phone collection update

The `2025-01-27.acacia` changelog adds `phone_number_collection` to ordinary Payment Link Update. It lets integrations enable or disable requiring a customer's phone number in an existing link's payment form. Stripe describes this as a change from setting phone collection only at creation. The prose's parameter link goes to the Payment Link object and the REST row lists the Update request (changelog raw lines 5–21, 63–70).

The note does not specify effects on Checkout Sessions already created from the link. See the [[source-stripe-api-changelog#Named release families and preview companions|API changelog]] for release navigation.

#### March 2025 Basil Payment Link custom field defaults

In `2025-03-31.basil`, Stripe adds a `default_value` under each Payment Link `custom_fields[]` branch: `text`, `numeric` and `dropdown`. The REST table lists these nested inputs for both Create and Update and the same three branch fields on the returned [[source-stripe-api-payment-link-object#Items and Checkout settings|Payment Link object]]. The configured value prefills that custom field on the payment page. (Changelog raw lines 5–21 and 63–70.)

This change describes field defaults in the Payment Link API. The note leaves validation, editing and clearing, propagation to already shared links, and UI-specific availability unspecified. Ruby and PHP list no binding change. The other SDK rows list their language-specific field names separately from the REST contract. See [[stripe-payment-links#Checkout Customization|Payment Link checkout customization]] and the [[source-stripe-api-changelog#Named release families and preview companions|Stripe API Changelog]]. (Changelog raw lines 9–59.)

#### July 2026 Dahlia Payment Link Update parameters

The July 29, 2026 Dahlia changelog adds three inputs to Update for an existing Payment Link. Direct REST uses `Stripe-Version: 2026-07-29.dahlia`. Stripe describes these Update settings as previously available through Dashboard alone. (Changelog raw lines 9–35 and 95–102.)

- `shipping_options` accepts up to five objects, each with a `shipping_rate` ID for an existing Shipping Rate. Pass an empty array to remove all shipping options.
- `consent_collection` can update `payment_method_reuse_agreement.position`, `promotions`, and `terms_of_service`, controlling agreement placement, the promotional consent checkbox, and the terms acceptance checkbox, respectively.
- `payment_intent_data.setup_future_usage` accepts `on_session` or `off_session` for intended reuse of the payment method collected in Checkout. The changelog says this input previously caused a `400` on Update.

The changelog covers the Update request. It leaves effects on existing Checkout Sessions, omission or merge behavior, eligible payment methods and new validation errors unspecified. See [[source-stripe-payment-links#Retained tracking and shipping guidance|the separately dated one-time-price shipping guidance]] for its own scope. (Changelog raw lines 9–35.)

#### August 2026 Dahlia Payment Link Connect settings update

The August 26, 2026 Dahlia changelog adds `application_fee_amount`, `application_fee_percent`, `on_behalf_of`, and `transfer_data` to Payment Link Update. Stripe describes the fields as previously available only on Create. Pass an empty string to unset any of the four. Direct REST uses `Stripe-Version: 2026-08-26.dahlia`. (Changelog raw lines 9–23 and 67–76.)

The updated money-movement settings apply to Checkout Sessions created from that link after the update. Existing active sessions keep their prior configuration. The release gives no SDK-specific clearing syntax, permitted field combinations, validation errors, concurrent-session timing or actual charge or transfer outcome. (Changelog raw lines 9–23.)

## Embedded buy button

The buy-button flow starts with an existing or new Payment Link and copies a `<script>` loading `https://js.stripe.com/v3/buy-button.js` plus the `<stripe-buy-button>` web component into a website. Simple-button and card-widget designs are described. React mounting remains in the November prose and the older React example; a newer HTML sample does not deprecate React. A revoked publishable key requires updated embed code. Rendering requires a website domain; local testing uses an HTTP server, and a deployed Content Security Policy must allow `https://js.stripe.com` in both `frame-src` and `script-src`. [Buy-button capture](../../raw/stripe-payment-links-buy-button-2026-11-07.md#L7-L47), [older React example](../../raw/stripe-payment-links-buy-button-2025.md#L24-L28).

- `client-reference-id` is a reconciliation string of at most 200 alphanumeric, dash, or underscore characters. A valid value is attached to the Checkout Session and sent in `checkout.session.completed`; an invalid value is silently discarded although the payment page still works.
- `customer-email` prefills an uneditable email; an invalid value is also silently discarded.
- `customer-session-client-secret` comes from a **server-created CustomerSession** after authenticating the existing customer. Use `customer_account` for a customer-configured Account or `customer` for Customer v1, and enable the buy-button component. Accounts v2 is described as generally available for Connect users and public preview for other users, with a preview version for participants; that does not prove a given account's access. Supply the secret within 30 minutes, then the Session expires another 30 minutes after supply. Generate a fresh secret for each render rather than caching it. Expiry prevents the button from creating new Checkout Sessions; it is not a payment-completion timer.

Without an existing customer specified, the guide describes Customer creation for subscription or saved-method Sessions and a guest customer for a one-time payment. An embedded button or an open page proves neither retained attributes nor successful payment. [Attribute table and identities](../../raw/stripe-payment-links-buy-button-2026-11-07.md#L49-L93).

## Checkout customization and tax products

The customize guide retains billing and shipping address, phone, name and tax-ID collection, terms consent, custom fields, branding, domains, adjustable quantities and subscription trials. Dashboard address choices can make fields required, while API billing-address collection can be `required` or `auto`; shipping collection needs `allowed_countries`. Name fields may be optional. Custom fields allow text (255 characters), numbers (255 digits), or a dropdown with up to 10 options on Dashboard-created links and up to 200 after API creation. A free trial without payment-method collection is a **subscription-product** path with trial-end handling, not a one-time-link option. [Customize details](../../raw/stripe-payment-links-customize-2026-11-07.md#L64-L141), [fields and trials](../../raw/stripe-payment-links-customize-2026-11-07.md#L182-L248), [trials](../../raw/stripe-payment-links-customize-2026-11-07.md#L321-L340).

For URL personalization, `prefilled_email` is editable, `locked_prefilled_email` is uneditable and takes precedence, `prefilled_promo_code` needs promotions enabled, and `locale` selects a supported language. New `prefilled_amount` supplies an **editable starting amount only for pay-what-you-want links**; fixed-price links ignore it. Use a positive integer in the custom price's default currency smallest unit and within its configured minimum and maximum. Invalid values fall back to the stored preset or empty state. The preset amount prevents automatic customer-local-currency use for that amount, and a non-default `currency` at link creation raises an error. This is the customize capture's parameter, separate from the unchanged tracking-URL comparison. [Customize parameter table](../../raw/stripe-payment-links-customize-2026-11-07.md#L285-L315).

Stripe Tax is a paid calculation-and-collection product after setup. The newer customize guide separately points digital-product sellers to **Managed Payments**, a merchant-of-record route in which Stripe handles tax registration, collection, filing and remittance along with fraud, disputes and support. That paragraph does not make ordinary Stripe Tax a merchant-of-record service or prove Managed Payments eligibility. See [[source-stripe-managed-payments-payment-links]]. [Customize tax sections](../../raw/stripe-payment-links-customize-2026-11-07.md#L147-L180).

**Automatic surcharge is a 2026-11-07 private preview**, not general Payment Links availability. The guide requires a surcharge-provider Stripe App and onboarding, a preview `Stripe-Version` header for API creation (the example uses `2026-10-28.preview`), and `automatic_surcharge[enabled]=true` with a calculation basis of `total_before_tax` or `total_after_tax`. It describes Stripe Tax interaction through `automatic_surcharge[tax_behavior]`. The path is **API-only**, supports one-off or customer-chosen pricing, excludes subscription links and Adaptive Pricing, and in this preview is US-only for cards and Apple Pay. Unsupported methods receive no applicable surcharge. The merchant must verify provider calculation against applicable law and network rules. The captured page proves neither preview access, legal compliance nor a live payment outcome. [Surcharge conditions](../../raw/stripe-payment-links-customize-2026-11-07.md#L364-L423).

- [[raw/stripe-changelog-clover-2025-10-29-payment-links-name-collection-2026-11-07]] — 2025-10-29.clover reference. Dated individual and business name collection on Payment Links.

### May 2026 Dahlia Payment Link card brand restrictions

The May 27, 2026 Dahlia release adds `payment_method_options[card][restrictions][brands_blocked]` to ordinary Payment Link Create and Update. This array accepts brand strings including `visa`, `mastercard`, `american_express`, and `discover_global_network`. If a customer enters or selects a card from a blocked brand, that card cannot complete the payment and the customer must choose a different payment method. Stripe says a Payment Link cannot block every supported card brand.

The REST table lists `payment_method_options` on the PaymentLink object and both requests. The upgrade uses `Stripe-Version: 2026-05-27.dahlia`. The changelog leaves validation errors, clearing semantics, already-created Checkout Sessions, wallets and co-badged card behavior unspecified. See [[source-stripe-checkout-card-brands#API|Checkout Sessions card brand configuration]] for the separate Checkout route and [[stripe-payment-links#Checkout Customization|Payment Links customization]].

## Promotions, upsells, and optional items

Enable customer-entered promotion codes with `allow_promotion_codes=true`; `prefilled_promo_code` can prefill a shared URL. One-time Payment Links create guest customers by default, so first-time-order-only codes **may not work as expected**; the guide does not say every such code fails. The November guide documents subscription upsell setup on the Dashboard **Price detail** page: selecting an eligible upsell price immediately applies it to eligible links using that price. It does not establish Dashboard exclusivity. A link can offer up to **10 optional items** with initial or adjustable quantities. Product-associated cross-sells appear across eligible links containing that product, but do not appear when the link specifies additional optional items directly. The Node-to-curl promotion-code example and other presentation edits do not establish changed runtime behavior. [New promotion guide](../../raw/stripe-payment-links-promotions-2026-11-07.md#L15-L91), [old promotion guide](../../raw/stripe-payment-links-promotions-2025.md#L16-L99).

- [[raw/stripe-changelog-basil-2025-03-31-checkout-optional-items-2026-11-07]] — 2025-03-31.basil reference. Versioned Checkout Session and ordinary Payment Link optional_items.

## Retained tracking and shipping guidance

The 2026-04-20 track raw identifies `utm_source`, `utm_content`, `utm_medium`, `utm_term` and `utm_campaign`, with a 150-character UTM limit and `redirect` confirmation behavior for carrying them to the redirect URL. `client_reference_id` is a 200-character reconciliation string on a Checkout Session, not authenticated customer identity. Invalid values can be dropped while checkout still works; shareable URLs must not contain secrets. `checkout.session.completed` supports reconciliation, and delayed bank-debit or voucher methods need additional payment-outcome webhooks. The separately reviewed 2026-11-07 URL-parameter page made editorial and example changes, so this source retains the older track raw as its factual provenance rather than adding a new raw identity. [Historical track guide](../../raw/stripe-payment-links-track-2025.md#L10-L48).

The retained 2026-04-20 shipping guide describes billing and shipping address collection, shipping-country selection, Dashboard rates, and an API-created fixed-amount ShippingRate with a delivery estimate and `shipping_options` on a Payment Link. That guide says shipping rates on Payment Links work only with **one-time prices**, not subscription prices. This is dated guidance from the old shipping raw; no newer shipping capture was merged. [Historical shipping guide](../../raw/stripe-payment-links-shipping-2025.md#L14-L52).

- [[raw/stripe-api-payment-link-2026-11-07]] — Payment Links API map. Lines 29–39 distinguish the `payment_link.created` and `payment_link.updated` resource events from Checkout Session events. Opening a Payment Link starts a new Checkout Session.

- [[source-stripe-checkout-fulfillment]] — Checkout outcomes and fulfillment, including delayed payment methods.

- [[raw/stripe-changelog-acacia-2025-01-27-checkout-sudan-shipping-support-2026-11-07]] — 2025-01-27.acacia reference. Versioned SD shipping country enum in Checkout Sessions and ordinary Payment Links.

## Related Pages

- [[stripe-payment-links]] — Payment Links concept and reciprocal source route
- [[source-stripe-managed-payments-payment-links]] — separate Managed Payments merchant-of-record integration
- [[stripe]] — Stripe company
- [[paypal-payment-links]] — PayPal counterpart

## Raw Sources

- [[raw/stripe-payment-links-customize-2026-12-29|December 29, 2026 · Customize checkout for Payment Links]]

- [[raw/stripe-payment-links-create-2026-12-29|December 29, 2026 · Create a payment link]]

- [[raw/stripe-api-payment-link-update-2026-12-29|December 29, 2026 · Update a payment link]]

- [[raw/stripe-payments-no-code-charge-shipping-2026-11-07|payments/no-code/charge-shipping · 2026-11-07]]

- [[raw/stripe-changelog-dahlia-2026-07-29-payment-links-update-endpoint-new-parameters-2026-11-07|July 29, 2026 Dahlia Payment Link Update parameters changelog]]
- [[raw/stripe-changelog-dahlia-2026-08-26-adds-connect-parameters-to-the-payment-link-update-method-2026-11-07|August 26, 2026 Dahlia Payment Link Connect settings update changelog]]
- [[raw/stripe-changelog-dahlia-2026-05-27-adds-card-brand-restrictions-to-payment-links-2026-11-07|May 2026 Payment Link card brand restrictions changelog]]
- [[raw/stripe-changelog-acacia-2024-12-18-add-trial-days-update-payment-links-api-2026-11-07|Payment Link trial-period update, 2024-12-18.acacia]]
- [[raw/stripe-changelog-acacia-2025-01-27-add-phone-number-collection-update-payment-links-api-2026-11-07|Payment Link phone collection update, 2025-01-27.acacia]]
- [[raw/stripe-changelog-basil-2025-03-31-default-value-payment-links-custom-fields-2026-11-07|March 2025 Basil Payment Link custom field defaults changelog]]
- [[raw/stripe-api-payment-link-retrieve-line-items-2026-11-07|Payment Link line-items API, 2026-11-07]]
- [[raw/stripe-api-payment-link-update-2026-11-07|Payment Link Update API, 2026-11-07]]
- [[raw/stripe-payment-links-2026-11-07|Payment Links overview, 2026-11-07]] — product table, dynamic eligibility footnote, Checkout Studio private-preview route
- [[raw/stripe-payment-links-create-2026-11-07|Create guide, 2026-11-07]] — Dashboard pricing models, variable Price handoff, dated USD maximum, delayed methods
- [[raw/stripe-payment-links-share-2026-11-07|Share guide, 2026-11-07]] — distribution, persistent QR image and inactive-link redirect, deactivation/reactivation
- [[raw/stripe-payment-links-buy-button-2026-11-07|Buy button guide, 2026-11-07]] — embed, attributes, CustomerSession identities and timing
- [[raw/stripe-payment-links-customize-2026-11-07|Customize guide, 2026-11-07]] — completed-Session limits, checkout fields, amount preset, Managed Payments route, surcharge preview
- [[raw/stripe-payment-links-promotions-2026-11-07|Promotions guide, 2026-11-07]] — codes, qualified guest-customer caveat, upsells, optional items and cross-sells
- [[raw/stripe-payment-links-overview-2025|Payment Links overview, 2026-04-20]] — historical hosted-page features and Invoicing comparison
- [[raw/stripe-payment-links-create-2025|Create guide, 2026-04-20]] — historical pricing, API samples, SGD maximum wording, mobile and delayed methods
- [[raw/stripe-payment-links-share-2025|Share guide, 2026-04-20]] — historical channels, QR and link-state behavior
- [[raw/stripe-payment-links-track-2025|Track guide, 2026-04-20]] — historical UTM limits, client reference, redirect and delayed-method webhooks
- [[raw/stripe-payment-links-buy-button-2025|Buy button guide, 2026-04-20]] — historical React/Node examples, attributes, CustomerSession and CSP
- [[raw/stripe-payment-links-customize-2025|Customize guide, 2026-04-20]] — historical limits, fields, tax, consent, URL parameters, trials and quantities
- [[raw/stripe-payment-links-shipping-2025|Shipping guide, 2026-04-20]] — historical rates and one-time-price constraint
- [[raw/stripe-payment-links-promotions-2025|Promotions guide, 2026-04-20]] — historical codes, upsells, optional items and cross-sells

## Related raw API references

- [[raw/stripe-no-code-buy-button-2026-11-07|no-code/buy-button · 2026-11-07]]

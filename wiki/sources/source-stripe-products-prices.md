---
title: "Stripe Products and Prices"
type: source
date_ingested: 2026-04-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/products-prices/how-products-and-prices-work"
raw_files:
  - "stripe-products-prices-manage-prices-2026-12-29.md"
  - "stripe-products-prices-how-products-and-prices-work-2026-12-29.md"
  - "stripe-changelog-clover-2025-09-30-add-product-data-unit-label-preview-2026-11-07.md"
  - "stripe-changelog-acacia-2025-02-24-products-default-price-data-metadata-field-2026-11-07.md"
  - "stripe-changelog-acacia-2024-09-30-products-custom-unit-amount-2026-11-07.md"
  - "stripe-api-products-create-2026-11-07.md"
  - "stripe-api-products-delete-2026-11-07.md"
  - "stripe-api-products-update-2026-11-07.md"
  - "stripe-api-prices-create-2026-11-07.md"
  - "stripe-api-prices-update-2026-11-07.md"
  - "stripe-products-prices-how-products-and-prices-work-2026-11-07.md"
  - "stripe-products-prices-manage-prices-2026-11-07.md"
  - "stripe-products-prices-2025.md"
  - "stripe-manage-products-prices-2025.md"
tags: [stripe, products, prices, catalog, subscriptions, checkout, invoices, pricing-models]
---

## December 29, 2026 · Manage products and prices

To delete a Product in the Dashboard, first delete every associated Price. The December 29, 2026 [Manage products and prices guide](https://docs.stripe.com/products-prices/manage-prices) directs merchants to archive the Product instead if any associated Price cannot be deleted.

- Merchants can manage Products and Prices in the Dashboard or through the API. Saving a Dashboard Product requires at least one Price. Its initial Price becomes the default, and a default Price must be active (lines 9–14, 38, 217).
- The introduction broadly cites variable pricing as requiring the API. The December 29 catalog overview distinguishes merchant-defined inline Prices, which require the API, from payer-chosen amounts. Merchants can configure the latter in the Dashboard for one-time payments through Checkout or Payment Links only (management guide lines 11, 38–43, 171–176 and How products and prices work lines 41–48).
- In the Dashboard, flat-rate and package pricing support one-time and recurring Prices. Graduated, volume and usage-based pricing require recurring Prices (lines 40–46, 173–179).
- Stripe Tax users can select a Product tax code to override the preset. A Product statement descriptor overrides the default descriptor for the charge type unless an invoice descriptor is set (lines 32–33).
- Create a replacement Price to change `currency`, `unit_amount` or `recurring` through the API. For an amount change, Stripe recommends switching to the new Price ID and deactivating the old Price. Merchants can still add currency options to an existing single-currency Price in the Dashboard (lines 167, 349, 407–409).
- Only never-used Prices can be deleted in the Dashboard. The API cannot delete a Price. Archiving a Product or Price prevents adding it to new invoices or subscriptions. Existing subscriptions using it remain active until canceled. Both archive passages say existing Payment Links using the Product are deactivated (lines 106, 143–147, 433, 471–483).
- For decimal pricing, multiply by quantity and round each invoice line to the nearest minor unit, with halves rounded up, before summing. Automatic exclusive taxes are rounded separately on the invoice total including invoice-level discounts. Manual tax rounding is configurable (lines 390–392).

> [!warning] Contradiction
> The Product archive instructions direct callers to update `active=false`, but the example posts to `/v1/products` without an existing Product ID. It illustrates creating an inactive Product and does not demonstrate updating the existing one (lines 124–138).

On November 7, 2026, the guide required no associated Prices for Product deletion but told Dashboard users to delete or archive an associated Price first. On December 29, 2026, it resolves that ambiguity by requiring deletion of associated Prices and directing users to archive the Product if a Price cannot be deleted. The unused-Price restriction and lack of API Price deletion remain unchanged (November lines 152–156, 488–500 and December lines 143–147, 471–483).

November listed only `metadata`, `nickname` and `active` as editable despite showing a `lookup_key` update. December replaces that list with the API restriction on changing `currency`, `unit_amount` or `recurring`. Both recommend replacing a Price to change its amount (November lines 176, 424–428, 440–445 and December lines 167, 407–409, 423–428).

December explicitly allows one-time and recurring flat-rate and package Prices in the Dashboard, requires recurring graduated, volume and usage-based Prices, and limits customer-chosen amounts to one-time Prices. Both captures offer customer-chosen amounts in the Dashboard exclusively for Checkout and Payment Links despite the broad introductory wording about variable pricing. The December catalog overview specifies that inline Price creation requires the API (November lines 11, 39–50, 182–191 and December lines 11, 38–46, 171–179, plus December 29 How products and prices work lines 41–48).

November described the optional Product statement descriptor as overriding account descriptors for recurring payments. December describes an override of the charge type’s default descriptor that is ignored when the invoice sets one. December also explains when to override the Stripe Tax preset code (November lines 33–34 and December lines 32–33).

November said each invoice line rounded up. December specifies nearest-minor-unit rounding with halves up. Both multiply before rounding and sum afterward (November lines 407–409 and December lines 390–392). Renaming “Testing” to “Copy products to live mode” leaves repeated Dashboard copies, separate live Products, copied Prices and the absence of later synchronization unchanged (November lines 591–595 and December lines 574–578). These edits establish documentation changes without dating a service rollout.

Evidence — [[raw/stripe-products-prices-manage-prices-2026-12-29|Manage products and prices, December 29]] · December 29, 2026 management guide lines 9–52 cover Dashboard setup and pricing models, 104–179 cover Product archival, deletion and Price creation, 215–258 cover default and inline Prices, 260–353 cover currencies, 355–409 cover lookup keys, rounding and amount replacement, 423–483 cover Price updates, archival and deletion, 489–540 cover imports and synchronization, and 542–578 cover integrations and sandbox copies. December 29 How products and prices work lines 41–48 distinguish the two variable pricing models.

Related December 29 guidance — [[source-stripe-products-prices#December 29, 2026 · How products and prices work|How products and prices work]]

## December 29, 2026 · How products and prices work

The December 29, 2026 catalog guide lists tiered Prices as supported with Payment Links. It still disallows usage-based Prices and decimal amounts with Payment Links.

- Merchants can create Products and Prices in the Dashboard or import them through the APIs. Use separate Products for distinct customer choices and separate Prices for billing intervals or currencies of the same Product. Checkout uses each line item's Price ID to calculate the total and the associated Product's name and image for display (lines 70–96, 100–114).
- Only the API creates inline Prices. Customer-selected amounts are limited to one-time payments. Subscription Prices must recur, with a maximum interval of three years. Unless flexible billing mode supports mixed intervals on the subscription, all Prices must share `recurring.interval` and `recurring.interval_count` (lines 43–48, 122, 169–172).
- To change an amount, create a replacement Price and archive the old one with `active=false`. Stripe retains archived records indefinitely. The Dashboard deletion exceptions cover unused Prices and Products without Prices (lines 136–140).
- The new guidance for AI agents calls for checking the exact `txcd_` identifier and category against Stripe's list or Tax Codes API. If a match cannot be verified, disclose that uncertainty, link to the list and offer candidates for user confirmation. Leave legal classification to the user (line 29).

On November 7, 2026, the compatibility table disallowed tiered Prices with Payment Links (lines 146–159). On December 29, 2026, it marks them supported, bringing the overview into agreement with the earlier Payment Links creation guidance on recurring tiered pricing. Decimal amounts and usage-based Prices remain disallowed for Payment Links (lines 148–163). The table does not specify a rollout date or support for every combination of pricing features. December adds AI tax-code verification guidance and a recurring-tax guide link (November lines 27–29, 62–64 and December lines 27–31, 64–66). The revised archive and amount-change wording preserves the same replacement procedure and historical records (November lines 134–138 and December lines 136–140).

Evidence — [[raw/stripe-products-prices-how-products-and-prices-work-2026-12-29|How products and prices work, December 29]] · December 29, 2026, lines 27–29, 43–54, 64–96, 100–142 and 144–172. See the Payment Links column in “Understand product and price compatibility,” especially lines 156–158.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The April 20 and [November 7, 2026 catalog overviews](https://docs.stripe.com/products-prices/how-products-and-prices-work) explain how [[stripe]] Products describe goods and services and Prices specify amounts, currencies, billing intervals, and tax behavior. Merchants can create them in the Dashboard or import a catalog using the Products and Prices APIs for Checkout, Payment Links, Subscriptions, Invoices, and Quotes.

The April 20 and [November 7, 2026 management guides](https://docs.stripe.com/products-prices/manage-prices) separately describe editing, archival, currency selection, catalog imports, and Dashboard copies.

## Key Takeaways

- **Catalog design** — November recommends one Product for each distinct customer-facing option, entitlement, tax code, or separately displayed item. For the same Product, use Prices for different intervals or currencies and a replacement Price when the amount changes. The Starter, Professional, and Enterprise example uses three Products with monthly and annual Prices for each. Checkout, Payment Links, and invoices display the Product name per line item. Items sharing a Product also share its name and description.
- **Subscription limits** — the maximum recurrence is three years. Outside flexible billing for mixed intervals, all Prices on a Subscription must share both `recurring.interval` and `recurring.interval_count`.

## Product and Price lifecycle

- **Product.** Give the Product a name. An optional custom ID can map it to your own catalog. Optional description, image and tax code affect downstream integrations. The management guide requires at least one Price to save a Product in the Dashboard. This is a Dashboard save requirement. The API also documents creating a Product with `default_price_data` in one request.
- **Price.** A Price belongs to a Product and carries the amount, currency, and recurrence or other pricing model. One Product can have multiple Prices. A default Price must be active, and the first Price added with a new Dashboard Product becomes the default.
- **Change an amount.** Create a replacement Price, switch to its ID and archive the old Price with `active=false`. The guide lists `metadata`, `nickname` and `active` in its generic edit note, separately illustrates `lookup_key` in a Price update, and documents adding currency options to an existing Price in the Dashboard. These passages do not establish an exhaustive edit-field list.
- **Archive.** Archiving a Product or Price prevents adding that item to new invoices or subscriptions. Existing subscriptions using the archived item remain active until canceled. Both archive passages say existing Payment Links using the Product are deactivated, including the paragraph about a Price. For an existing Product, archive prose links to updating `active=false`, while both archive examples submit a Product-create request with `active=false`. The create examples do not demonstrate updating the existing Product. Unarchive by updating `active=true`.
- **Delete.** The management guides say only Products without associated Prices can be deleted, while their Dashboard paragraph says to delete or archive an associated Price first. These passages leave the archive-only deletion path unresolved. The Dashboard can delete an unused Price. The Price API documents archival instead of deletion. Stripe retains archived catalog information for transaction history.

- [[source-stripe-api-plans-update]] — Legacy Plan update fields. Keep Price lifecycle separate.

- [[raw/stripe-api-plans-2026-11-07]] — Legacy Plans API map and the Prices replacement note.

- [[raw/stripe-api-plans-delete-2026-11-07]] — Legacy Plan deletion. The current Price lifecycle uses its separate archival route.

- [[raw/stripe-api-products-2026-11-07]] — Products v1 operations and separate Product events.

- [[raw/stripe-api-products-retrieve-2026-11-07]] — Retrieve one Product by its Product ID.

### Create a Product API

The [2026-11-07 Product Create reference](https://docs.stripe.com/api/products/create) documents `POST /v1/products`. A customer-displayable `name` is required, and `active` defaults to true. A caller-supplied ID must be unique across the account’s Products. Optional `default_price_data` creates a new Price and sets it as this Product’s default. The `2026-10-28.endive` example supplies only the name and returns a non-live Product with `default_price: null` (lines 11–41 and 43–58).

The optional `statement_descriptor` is used only for subscription payments. It has a 22-character cap, needs at least one letter, disallows certain punctuation, and strips non-ASCII characters. The bank may render it differently or omit it. See [[source-stripe-subscriptions-trial-compliance|Subscription trial compliance]] for the separate trial-specific descriptor guidance (lines 75–80).

The parameter reference covers images, marketing features for pricing tables, shipping details, tax code and tax details, `unit_label`, and the public Product URL (lines 60–94). Success returns a Product object (lines 96–98).

- [[raw/stripe-changelog-2018-02-05-products-require-type-field-differentiating-use-2026-11-07]] — 2018-02-05 archived Stripe API reference. Historical Product type distinction.

- [[raw/stripe-changelog-2018-10-31-names-products-character-limit-2026-11-07]] — 2018-10-31 archived Stripe API reference. Product name length.

#### September 2024 Acacia inline default Price custom amount

The `2024-09-30.acacia` changelog adds `custom_unit_amount` under `default_price_data` on Product Create. This allows a custom amount configuration when creating the Product's default Price in the same request. The release covers that Product Create input and leaves its nested validation and product-level eligibility unspecified (Changelog raw lines 5–21 and 63–70). See the separate [[source-stripe-products-prices#Create a Price API|Create a Price API]] section for the standalone Price request rules.

The Python, Java, Node.js, Go and .NET change tables list binding additions. Ruby and PHP list no binding change. The package upgrade instructions appear separately (Changelog raw lines 23–59 and 74–147).

#### February 2025 Acacia inline default Price metadata

API version `2025-02-24.acacia` adds `default_price_data.metadata` to Product Create. The key-value metadata applies to the Price created inline as the Product’s default. Stripe says this can be set in the same Product Create request, replacing the separate Price Update call it previously described for adding metadata after creation. The REST change table identifies only `Product#create.default_price_data`. (Changelog raw lines 5–21 and 63–70.)

Use the separate [[#Update a Price API|Price Update API]] for an existing Price. [[#Update a Product API|Product Update]] describes selecting an existing `default_price` and Product-level metadata. The February change is distinct from the September inline custom amount addition above and from `price_data` on Checkout or other object-specific paths. See the [[source-stripe-api-changelog#Named release families and preview companions|Stripe API Changelog]] for release navigation.

### Delete a Product API

The [2026-11-07 Product Delete reference](https://docs.stripe.com/api/products/delete) documents `DELETE /v1/products/{id}` with a required Product ID. Deletion requires no associated Prices. For a Product with `type=good`, it also requires no associated SKUs. Success returns a deleted object, illustrated with `deleted: true`. Otherwise, the API raises an error (lines 5–7 and 18–41).

The `2026-10-28.endive` example creates a Product before calling Delete. The management guide above mentions archive in its Dashboard paragraph. The separate REST reference gives the no-associated-Prices condition and does not establish whether archiving a Price removes its association (lines 7–22).

### Update a Product API

The [2026-11-07 Product Update reference](https://docs.stripe.com/api/products/update) documents `POST /v1/products/{id}` with a required Product ID. Updates apply supplied fields and leave omitted fields unchanged. `active` controls availability for purchase. `default_price` takes a Price ID. The separate Product Create operation describes generating a new default Price through `default_price_data` (lines 5–7 and 52–61).

The Update reference allows `statement_descriptor` and `unit_label` to be set only for `type=service`. The descriptor applies only to subscription payments and has a 22-character limit, and the unit label has a 12-character limit (lines 84–100). See lines 63–83 and 91–103 for customer-facing fields, metadata clearing, shipping, and tax details.

The `2026-10-28.endive` example updates `metadata[order_id]` on an existing Product and shows a non-live Product response. Success returns the updated Product (lines 9–50 and 105–107).

### Update a Price API

The [2026-11-07 API reference](https://docs.stripe.com/api/prices/update) documents `POST /v1/prices/{id}`. It applies supplied parameters and preserves omitted values. The ID is required. The endpoint returns the updated Price on success and raises an error otherwise (lines 5–7, 58–61 and 90–92).

- Documented inputs include `active` for availability to new purchases, `currency_options` for supported currency options, `lookup_key` (up to 200 characters), `metadata`, and `nickname`. For metadata, an empty value unsets a key or, on `metadata` itself, clears all keys. The reference lists `active` with a default of `true` and separately states that omitted update values are preserved (lines 63–78).
- When calculating taxes, `tax_behavior` is required if Stripe Tax has no default. A value of `inclusive` or `exclusive` cannot be changed once set. `transfer_lookup_key=true` atomically transfers the key from an existing Price to the Price being updated (lines 80–88).
- The `2026-10-28.endive` example creates a monthly USD Price and then sets `metadata[order_id]=6735`. Its non-live response shows the metadata and the original unit amount (lines 9–55).

The [[source-stripe-flat-rate-pricing#Dashboard Setup|flat-rate guides]] describe an edit cutoff within their Dashboard setup steps. The API update reference documents its own set of parameters and leaves nested currency-option edits and effects on existing subscriptions unspecified.

## Product vs Price

| | Product | Price |
| --- | --- | --- |
| Defines | What you sell | How much and how often |
| ID | Merchant may choose an ID | Stripe-generated |
| Creation | Name required | Currency and Product association, with amount parameters depending on billing scheme |
| Other fields | Description, image, tax code, and the optional `default_price` pointing to a Price | Recurring fields for recurring Prices. When calculating taxes, `tax_behavior` is required if no default is configured in Stripe Tax. An explicit `inclusive` or `exclusive` value cannot be changed. |

For `POST /v1/prices`, pass an existing Product ID via `product` or create the related Product with `product_data.name`, as shown in the November Invoice Items API example's `createPrice` prerequisite. For non-tiered Prices, the November Prices API reference requires one of `unit_amount`, `unit_amount_decimal`, or `custom_unit_amount`. Tiered Prices use `billing_scheme=tiered`, `tiers`, and `tiers_mode`. Set or change the default Price on the Product.

- [[source-stripe-api-prices-object]] — API Price object with amount model, recurrence and active-state fields.

- [[source-stripe-api-products-object]] — Dated Product object fields and boundaries for the catalog.

### Create a Price API

The [2026-11-07 API reference](https://docs.stripe.com/api/prices/create) documents `POST /v1/prices` for a recurring or one-time Price with a supported lowercase currency. Use `product` for an existing Product or `product_data` to create a Product with the Price. The `2026-10-28.endive` example uses `product_data[name]`, USD, and monthly recurrence and shows a non-live response (lines 7–18, 23–50, 54–58 and 83–90).

- The amount paragraph requires one of `unit_amount`, `unit_amount_decimal`, or `custom_unit_amount` unless billing is tiered. The separate `custom_unit_amount` parameter heading says “Required unless unit_amount is provided” and leaves decimal and tiered cases unstated. When set, `custom_unit_amount` configures a customer-adjustable amount in Checkout Sessions and Payment Links. Integer amounts are in the smallest currency unit and can be zero for a free Price. The decimal alternative uses that same unit with up to 12 decimal places. Supply only one of the integer and decimal fields (lines 69–70 and 114–118).
- Tiered billing requires `tiers` and `tiers_mode`. `transform_quantity` cannot be combined with `tiers` (lines 99–112). When calculating taxes, `tax_behavior` is required if Stripe Tax has no configured default. An explicit `inclusive` or `exclusive` value cannot be changed (lines 92–97).
- Set `transfer_lookup_key=true` to atomically move the lookup key from the existing Price to the new Price. Success returns the new Price. Failure raises an error (lines 108–109 and 120–122).

#### September 2025 preview inline product unit labels

The September 30, 2025 preview adds `unit_label` under `price_data.product_data` so callers can specify a product’s unit of measurement when creating the Product inline with a line item. Stripe identifies a measurement unit as a requirement for card-network Level 2/Level 3 programs. See [[source-stripe-payment-line-items#Geographic and network scope|Payment Line Items]] for the separate program scope. That rationale alone does not establish eligibility, an interchange outcome, or validation rules for this field.

The REST table lists Checkout Session Create and Update and Payment Link Create under `line_items[]`, Invoice Add Lines and Update Lines under `lines[]`, and Invoice Line Item Update directly under `price_data.product_data`. The Impact prose also mentions PaymentIntent, with no PaymentIntent parameter path in the change table. The listed additions are separate from standalone Product and Price requests. The direct API upgrade uses `Stripe-Version: 2025-09-30.preview` despite the Clover-family changelog URL. The Go and .NET rows list fewer named bindings than the REST row, and the upgrade lists beta SDKs.

- [[source-stripe-payment-line-items#September 2025 Clover inline product unit labels]] — Compare the Clover request matrix, which does not list Checkout Session Update.

## Price Types

| Type | Notes |
| --- | --- |
| One-time | Single charge |
| Recurring | Subscription billing with a recurrence interval |
| Inline (`price_data`) | API-created for a specific Checkout Session, Payment Link, Subscription or invoice and excluded from Dashboard catalog listings and searches. The direct Dashboard URL remains available, and associated Products may persist. The management guide says the inline Price is effectively archived by default and cannot be updated or reused. |
| Pay-what-you-want | Customer chooses the amount for a one-time payment |
| Multi-currency | One Price can offer amounts in multiple currencies |
| Tiered / usage-based | Tiered amounts use volume or graduated tiers. Usage-based prices can charge per unit of reported usage or use tiered billing. |

When the merchant explicitly passes amount and currency for an API invoice item or charge, Stripe uses those values. The November catalog overview assigns the choice of localized amount and currency to the merchant in these cases. It recommends `pricing.price` to pass a Price ID for invoice items. Automatic localization is unverified across Price-ID routes.

## Compatibility Table (key entries)

These entries are the same in the April and November catalog overviews.

| Feature | Checkout | Payment Links | Quotes | Subscriptions | Invoices |
| --- | --- | --- | --- | --- | --- |
| Product images | ✓ | ✓ | Ignored | Ignored | Ignored |
| Recurring prices | ✓ | ✓ | ✓ | ✓ | ✓ |
| Multi-currency prices | ✓ | ✓ | Ignored | ✓ | Ignored |
| Tiered prices | ✓ | **Disallowed** | ✓ | ✓ | ✓ |
| Usage-based prices | ✓ | **Disallowed** | ✓ | ✓ | ✓ |
| Decimal amounts | ✓ | **Disallowed** | ✓ | ✓ | ✓ |
| Customer chooses price | ✓ | ✓ | **Disallowed** | **Disallowed** | **Disallowed** |

**Disallowed** means the feature precludes using that Product or Price with the listed API. **Ignored** means the feature has no effect and the Product or Price remains usable.

The separate November 7 Payment Links create guide lists flat-rate or tiered pricing for recurring products and flat-rate or package pricing for one-off products. Its tiered wording conflicts with the two catalog tables. Its flat-rate request examples document the creation routes below and leave exact tiered support by route, subtype, and version unresolved. They do not establish general support for metering, decimal amounts, or all package combinations. See [[stripe-payment-links]].

## How Each API Uses Prices

- **Checkout** — specify a Price ID per line item or use inline `price_data`. The Session computes totals and shows the Product name and image. The management guides describe selecting a supported local currency based on IP, with default-currency fallback and an explicit `currency` option. Applicable Prices, coupons, promotion codes and shipping rates in a Session must share a default currency and all support the local currency for automatic selection.
- **Payment Links** — create the link in the Dashboard or use `POST /v1/payment_links`. The November create guide demonstrates `line_items[][price]` for an existing Price ID or `line_items[][price_data]` with `product_data` to create a Product and Price inline. Both examples include a quantity. The link computes totals and shows the Product name and image. The management guide describes local-currency selection when all included Prices support it, default fallback, and a `currency` override. The Prices must share a default currency.
- **Subscriptions** — use recurring Prices. Outside flexible billing the intervals and counts have to match. The separate May mixed-interval guide describes flexible billing, interval alignment, and API version requirements. The November mixed-interval selector routes to Dashboard and API variants. See [[stripe-subscriptions]] and [[stripe-subscriptions-mixed-interval]]. Checkout uses its currency-selection flow. For directly created subscriptions, pass `currency` to select a nondefault option. Subscription schedules use `phases.currency` and otherwise follow the Price default.
- **Quotes** — specify a Price ID for a one-off invoice or subscription, or select a Product in the Dashboard. On customer acceptance Stripe creates the relevant billing objects. Acceptance does not establish collection. The management guides say Quotes use the Price’s default currency.
- **Invoices** — a Price ID can identify the line item's Price. Stripe uses `product.name` when rendering the invoice on the web or as a PDF. The separate November Invoice Items API reference also documents inline `price_data` and the explicit amount and currency fields. When selecting a multi-currency Price’s currency for an invoice item, explicitly pass `currency` even if it matches the Customer default. The management guides say omitting the parameter prevents this multi-currency path from working.

- [[source-stripe-api-quotes]] — Billing Quotes API and lifecycle. See the independent Price compatibility and currency guidance above.

- [[source-stripe-api-quotes-object]] — Dated Quote object, amounts, status and customer recipient fields.

- [[raw/stripe-invoicing-products-prices-2026-11-07]] — Dated introduction to products and prices for invoices.

## Catalog operations and tests

- **Lookup keys.** Retrieve Prices by `lookup_key`. To publish a replacement amount under the same lookup key, create a Price with `transfer_lookup_key=true`. Expand `currency_options` to retrieve currency-specific amounts. See [[source-stripe-api-prices-list]] for the API default active filter, active-list inline exclusions and inactive-filter scope.
- **Rounding.** For decimal pricing, the management guides round invoice line items after multiplying unit amount by quantity, before summing. They separately distinguish invoice-level automatic tax rounding from configurable manual tax rounding.
- **Import synchronization.** Map your Product IDs, keep Stripe Price IDs and compare current amounts. The guide’s one-active-Price convention applies to this example synchronization pattern. If the amount differs, create a replacement Price and make the old one inactive.
- **Dashboard copy to live.** The April management guide says a test Product can be copied once. The November guide says the same sandbox Product can be copied repeatedly from the Dashboard. Associated Prices copy and each copy creates a separate live Product. On both dates, later test or sandbox edits do not propagate to existing live copies.

- [[raw/stripe-api-products-list-2026-11-07]] — List Products by ID or paginate. Supplying `ids` excludes pagination cursors.

- [[raw/stripe-api-products-search-2026-11-07]] — Product Search API. See its strict read-after-write and India availability qualifications.

## Detail locators

- November management lines 18–170 and 422–500 cover Product and Price creation, archival, deletion and updates. Lines 232–275 cover defaults and inline Prices.
- November management lines 277–409 cover currency options, product-specific selection, lookup keys and rounding. Lines 506–557 cover import and synchronization. November lines 591–595 and April management lines 697–701 record the dated Dashboard copy rules.
- April catalog overview lines 63–75 cover inline Price visibility. Lines 109–137 cover compatibility and recurring interval limits.

- [[raw/stripe-api-plans-object-2026-11-07]] — Legacy Plan object. See raw lines 40–50 and 78–103 for amount, metering, expansion and trial fields.

- [[raw/stripe-api-plans-retrieve-2026-11-07]] — Retrieve a legacy Plan by ID.

- [[raw/stripe-api-prices-2026-11-07]] — Price API family and events. The map includes price.deleted as an event and contains no delete route.

- [[raw/stripe-api-prices-retrieve-2026-11-07]] — Retrieve a Price by a valid Price or Plan ID.

- [[raw/stripe-api-prices-search-2026-11-07]] — Price Search API, GET /v1/prices/search, captured 2026-11-07.

- [[source-stripe-api-pagination-search]] — Separate API v1 Search pagination and consistency contract.

## Related Pages

- [[stripe]] — Stripe company page
- [[stripe-checkout]] — Checkout integration concept
- [[source-stripe-checkout-sessions]] — Checkout Sessions API
- [[paypal-subscriptions]] — PayPal's equivalent subscription/plan model

## Raw Sources

- [[raw/stripe-products-prices-manage-prices-2026-12-29|December 29, 2026 · Manage products and prices]]

- [[raw/stripe-products-prices-how-products-and-prices-work-2026-12-29|December 29, 2026 · How products and prices work]]

- [[raw/stripe-changelog-clover-2025-09-30-add-product-data-unit-label-preview-2026-11-07|September 30, 2025 preview inline product unit labels changelog]]
- [[raw/stripe-changelog-acacia-2025-02-24-products-default-price-data-metadata-field-2026-11-07|February 2025 Acacia inline default Price metadata changelog]]
- [[raw/stripe-changelog-acacia-2024-09-30-products-custom-unit-amount-2026-11-07|Product Create inline default Price custom amount, API 2024-09-30.acacia]]
- [[raw/stripe-api-products-create-2026-11-07|November Create a product API, 2026-11-07]]
- [[raw/stripe-api-products-delete-2026-11-07|November Delete a product API, 2026-11-07]]
- [[raw/stripe-api-products-update-2026-11-07|November Update a product API, 2026-11-07]]
- [[raw/stripe-api-prices-create-2026-11-07|November 7, 2026 Create a price API reference, 2026-11-07]]
- [[raw/stripe-api-prices-update-2026-11-07|November 7, 2026 Update a price API reference, 2026-11-07]]
- [[raw/stripe-products-prices-how-products-and-prices-work-2026-11-07|November 7, 2026 Products and Prices overview]]
- [[raw/stripe-products-prices-manage-prices-2026-11-07|November 7, 2026 Products and Prices management guide]] — Dashboard and API management paths.
- [[raw/stripe-products-prices-2025|April 20, 2026 Products and Prices overview]] — custom IDs, amount replacement, price_data, compatibility, subscription constraints, and archive rules
- [[raw/stripe-manage-products-prices-2025|April 20, 2026 Manage Products and Prices guide]] — CRUD operations, lookup_key and transfer_lookup_key, multi-currency per-API rules, rounding per line item, delete rules, one-time copy to live mode, and import synchronization

## Related raw API references

- [[raw/stripe-products-prices-overview-2026-11-07|products-prices/overview · 2026-11-07]] — Stripe products and prices overview with catalog management and flat-rate, per-seat, and usage-based pricing guides.

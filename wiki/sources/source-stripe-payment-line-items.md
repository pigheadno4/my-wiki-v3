---
title: "Stripe — Payment Line Items"
type: source
date_ingested: 2026-05-11
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/payment-line-items"
raw_files:
  - "stripe-changelog-clover-2025-10-29-klarna-line-item-reference-2026-11-07.md"
  - "stripe-changelog-clover-2025-09-30-product-data-unit-label-2026-11-07.md"
  - "stripe-changelog-basil-2025-04-30-payment-line-items-2026-11-07.md"
  - "stripe-payments-payment-line-items-2026-11-07.md"
  - "stripe-payment-line-items-2026.md"
tags: [stripe, payment-line-items, l2-l3, interchange, commercial-cards, klarna, paypal, payment-intents]
---

## Summary

The May 11 and November 7, 2026 guides describe adding transaction metadata to PaymentIntents through `amount_details` and `payment_details`. It helps customers reconcile purchases. Eligible commercial cards on IC+ pricing can qualify for interchange savings. Klarna and PayPal use line-item data in underwriting, which can improve approvals.

## Geographic and network scope

- The card program covers US domestic transactions with US merchants and US-issued cards (excluding US territories), and intra-EU transactions with EU merchants and EU-issued cards. Stripe lists Visa, Mastercard and American Express, with a direct agreement required for AmEx savings. The guides list up to 200 line items and say AmEx receives only the first four.
- Klarna is described as a global payment method and PayPal as available to customers across locations. Business-location eligibility is defined in the individual payment-method guides.
- The November guide says **US Visa Level 2 ended in April 2026**, with Visa savings available through **Product 3 CEDP**. Its retained Visa Level 2 column is context for the former program. Mastercard Level 2 remains separately documented.
- November lists Visa Product 3 for Purchasing, Corporate and Business cards, versus Mastercard Level 3 for Purchasing and Corporate cards. It retains Business, Purchasing and Corporate in the Level 2 column. May used generic card-type rows for Level 2 and Level 3/Product 3.
- November revises Visa exclusion codes, extends Mastercard’s `3000–3299` exclusion range to `3000–3350` for L2 and L3, and lists separate Product 3 exclusions for federal-government-issued Visa GSA T&E Corporate and Purchasing cards at specified MCCs. Read the dated network tables for the exact codes and sales-tax requirements. The industry-to-MCC examples are a separate lookup.

- [[raw/stripe-changelog-basil-2025-07-30-increase-payment-line-items-limit-to-200-2026-11-07]] — 2025-07-30.preview reference. Dated preview PaymentIntent line-item limit of 200.

## Minimum fields and validation

- **Payment Intents API, Level 2.** Send transaction tax in `amount_details[tax][total_tax_amount]` and the order reference in `payment_details[order_reference]` for the documented Level 2 program.
- **Payment Intents API, Level 3/Product 3.** Include order reference and per-item product name, unit cost, quantity, product code and unit of measure. November explicitly permits transaction-level tax or per-item tax for L3, although the per-item field row still labels tax required. The field notes prohibit combining those two placements. May’s minimum-field table names per-item tax, but its request examples already show how to pass transaction-level tax. Report actual sales tax, including zero when none was collected.
- **Checkout Sessions API.** Checkout populates Level 2 tax and order reference from line items. Its documented Level 3 inputs are Checkout line-item quantity, price unit amount and product, and product name and unit label. These are Checkout fields.
- **Validation versus eligibility.** Network MCC and tax requirements affect savings eligibility without causing a corresponding Stripe API rejection. Stripe returns HTTP 400 for an arithmetic mismatch by default. Set `amount_details.enforce_arithmetic_validation: false` per request to proceed with an `amount_details.error` when arithmetic fails. Stripe withholds mismatched card line-item data from the networks, removing L2/L3 qualification. Payment status and any realized savings are separate outcomes.

- [[raw/stripe-changelog-clover-2026-01-28-loosen-arithmetic-validation-for-payment-line-items-2026-11-07]] — 2026-01-28.clover reference. Dated changes to Payment Line Items arithmetic validation.

### September 2025 Clover inline product unit labels

The September 30, 2025 Clover release adds `unit_label` to inline `price_data.product_data` for a product’s unit of measurement. The REST table lists [[source-stripe-api-checkout-sessions-create|Checkout Session Create]] and Payment Link Create under `line_items[]`, Invoice Add Lines and Update Lines under `lines[]`, and Invoice Line Item Update directly under `price_data.product_data`. Checkout Session Update appears separately in the [[raw/stripe-changelog-clover-2025-09-30-add-product-data-unit-label-preview-2026-11-07|September preview table]] and has no row in this Clover table. The direct API upgrade pins `Stripe-Version: 2025-09-30.clover`.

The Impact section also mentions PaymentIntent, but the REST change table supplies no corresponding `product_data.unit_label` path. The direct PaymentIntent unit-of-measure inputs in the dated guide have their own scope. The .NET table has no separately labeled Invoice Update Lines binding. Stripe cites the unit of measurement as a card-network Level 2/Level 3 program requirement. The change note provides no universal API requiredness, rejection behavior, or qualification or savings result.

- [[source-stripe-products-prices#September 2025 preview inline product unit labels]] — Compare the separately versioned preview request matrix, which also lists Checkout Session Update.

## PaymentIntent operations and field limits

- Send line items during confirmation with automatic or manual capture. If omitted at confirmation, supply them at a supported capture. PayPal does not support setting line items at capture. For an ordinary separate capture, already supplied line items persist. If a capture updates them, match the updated data to the capture amount. Multicapture has separate field continuity rules in the [[source-stripe-payment-line-items-flexible|flexible guide]].
- Expand `amount_details.line_items` to include line items in API responses. A create response can remain `requires_payment_method`. A sample return URL gives a destination and does not confirm payment completion.
- Per-item tax appears in actual examples as `amount_details[line_items][index][tax][total_tax_amount]`. Use one tax placement per request and one discount placement per request. The field table sometimes uses singular `line_item` as shorthand for an indexed item.
- Product names allow up to 1,024 characters (card transmission truncates to 26 alphanumeric characters, PayPal to 127). Product code and alphanumeric unit of measure allow up to 12 characters. Order reference is truncated to 25 alphanumeric characters for cards and 255 for Klarna, where it is visible to the customer. Card-only customer reference is truncated to 25 alphanumeric characters before network transmission.

- [[raw/stripe-api-payment-intents-amount-details-line-items-2026-11-07]] — Direct line-item listing endpoint. Setup omits line items and the list fixture returns one item (raw lines 13–14 and 26–48).

- [[raw/stripe-api-payment-intents-line-item-2026-11-07]] — PaymentIntent LineItem object fields and qualification notes, raw lines 26–60.

- [[source-stripe-payment-intents#Payment Intents API implementation guide]] — Payment Intents API family map and lifecycle context.

### April 2025 PaymentIntent line items preview

The April 30, 2025 announcement describes supplying `payment_details` and `amount_details` when creating a PaymentIntent. Its REST table adds the `PaymentIntentAmountDetailsLineItem` resource and its List operation in `2025-04-30.preview`.

- Under `payment_details`, the REST table adds `customer_reference` and `order_reference` for Charge Capture and Update, PaymentIntent Capture, Confirm, Create, and Update, and the PaymentIntent object.
- Under the PaymentIntent object’s `amount_details`, the REST table adds `discount_amount`, `line_items`, `shipping`, and `tax`. The announcement describes supplying `amount_details` during PaymentIntent Create.

The announcement describes possible interchange savings for eligible commercial cards on IC+ pricing, easier customer reconciliation, and possible authorization benefits for Klarna and PayPal. Use the dated program guidance above for network eligibility. The release’s direct REST upgrade used `Stripe-Version: 2025-04-30.preview`, with separate beta SDK and webhook upgrade instructions.

The announcement and benefits are at raw lines 9–19, the REST resource, List operation and field rows at lines 27–36, and the REST preview header at line 144.

- [[raw/stripe-changelog-clover-2025-10-29-payment-line-items-2026-11-07]] — 2025-10-29.clover comparison. Later PaymentIntent line items API availability and named field coverage.

## Payment-method-specific fields

Pass supported method-specific fields under each PaymentIntent item at `amount_details[line_items][index][payment_method_options][method]`. Different methods’ fields may coexist in a request when supported, independent of which method confirms it.

- **Card.** `commodity_code` is at most 12 alphanumeric characters, without spaces.
- **Klarna.** `product_url` and `image_url` allow up to 4,096 characters. `reference` is customer-visible, while `subscription_reference` is for select recurring integrations. Each reference allows up to 255 characters. Klarna derives the item amount as `(unit_cost × quantity) − discount_amount + tax.total_tax_amount`; the example still supplies a PaymentIntent `amount`.

- [[raw/stripe-changelog-clover-2025-10-29-klarna-items-payment-intents-2026-11-07]] — 2025-10-29.clover reference. Dated Klarna line data on the named PaymentIntent paths.

- **PayPal.** `description` allows up to 127 characters. `category` is `digital_goods`, `physical_goods`, or `donation`. `sold_by` identifies the connected Stripe account selling the item. Leave it blank outside that role.
- **Industry metadata.** Both guides say card and PayPal line items cannot accompany travel-industry metadata. They separately document Klarna Extra Merchant Data as private preview.

### October 2025 Clover Klarna line-item references

The October 29, 2025 changelog describes two optional Klarna strings on individual PaymentIntent line items. `reference` identifies the item; `subscription_reference` identifies a subscription in the item. Stripe describes their use in transaction tracking and customer support. The introductory links point to PaymentIntent Create under `2025-10-29.preview`. (Changelog raw lines 9–18.)

The Clover REST table places `reference` under `amount_details.line_items[].payment_method_options.klarna` on Capture, Confirm, Create, Increment Authorization and Update, and also lists the `PaymentIntentAmountDetailsLineItem.payment_method_options.klarna` resource. The `subscription_reference` row lists only that resource. The [[raw/stripe-changelog-clover-2025-10-29-klarna-items-payment-intents-2026-11-07|separate October readback note]] says it is visible on a PaymentIntent if supplied in the payment flow (companion raw lines 9–21). This does not establish the same five Clover request operations for `subscription_reference`. (Primary changelog raw lines 22–27.)

The SDK tables list their own bindings. For `reference`, Go omits an Update-linked binding and .NET lists only a Create-linked parameter binding alongside the line-item resource. The direct REST upgrade pins `Stripe-Version: 2025-10-29.clover`. See the [[source-stripe-klarna-set-up-future-payments#Key takeaways from the 2026-05-06 guide|dated Klarna setup guide]] for the separate saving flow. (Changelog raw lines 29–87.)

## Flexible payment scenarios

The May cards row excludes partial and decrement authorization. The November cards compatibility row uses broader wording and the guide names surcharge, multicapture, overcapture, incremental, decremental and partial authorization. The [[source-stripe-payment-line-items-flexible|companion guide]] documents conditional manual partial authorization and capture-time reconciliation, and does not include a decrement procedure. Its multicapture guidance excludes Klarna and PayPal. See the companion for scenario-specific prerequisites.

## Detail locators

- November lines 19–53 and May lines 18–49 cover card, region, and network eligibility, including the dated Visa and Mastercard MCC tables. November lines 683–713 and May lines 789–822 are the separate industry-to-MCC lookup.
- November lines 55–128 and May lines 51–126 cover minimum fields, the separate Checkout structure, and conditional validation. November lines 417–451 and May lines 511–547 show the full indexed PaymentIntent line-item and method nesting.
- November lines 290–407 and May lines 324–501 cover confirmation and capture. November lines 612–620 and May lines 706–714 cover arithmetic validation and network eligibility.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-payment-line-items]] — payment line items concept
- [[stripe-payment-intents]] — Payment Intents API concept
- [[source-stripe-payment-line-items-flexible]] — scenario implementation guide

## Raw Sources

- [[raw/stripe-changelog-clover-2025-10-29-klarna-line-item-reference-2026-11-07|October 29, 2025 Clover Klarna line-item references changelog]]
- [[raw/stripe-changelog-clover-2025-09-30-product-data-unit-label-2026-11-07|September 30, 2025 Clover inline product unit labels changelog]]
- [[raw/stripe-changelog-basil-2025-04-30-payment-line-items-2026-11-07|April 30, 2025 payment line items preview changelog]]
- [[raw/stripe-payments-payment-line-items-2026-11-07|November 7, 2026 payment line items guide]] — full capture (717 lines).
- [[raw/stripe-payment-line-items-2026|May 11, 2026 payment line items guide]] — full capture (826 lines).

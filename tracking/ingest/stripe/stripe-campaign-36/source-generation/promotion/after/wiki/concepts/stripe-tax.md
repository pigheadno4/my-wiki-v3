---
title: "Stripe Tax"
type: concept
category: technology
tags: [stripe, tax, automatic-tax, stripe-tax, tax-codes, tax-behavior, checkout, invoicing, accounts-v2, manual-tax-rates, tax-rates-api]
---

## Stripe Tax

Stripe's automated tax calculation and collection product. Handles sales tax, VAT, and GST across 50+ countries. Integrates natively with Checkout, Payment Intents, Invoicing, and Subscriptions.

## How It Works

- **Enable**: `automatic_tax: { enabled: true }` on a Checkout Session, Invoice, or Payment Intent
- **Location**: Stripe uses the customer's address to determine applicable tax jurisdiction
  - Priority: shipping address > billing address (fallback)

  For a performance venue, the November Tax Location object describes sourcing tax from the performance or event location. See [[source-stripe-api-tax-location-object]] and the [[source-stripe-api-tax-calculations-line-items-object|Calculation Line Item object]] for the separately documented conditions.

- **Rates**: Stripe maintains and updates tax rates; no manual rate management needed
- **Tax codes**: product/price-level `tax_code` field categorizes goods/services for correct rates; defaults to Tax Settings dashboard default if unset
- **Tax behavior**: `inclusive` (price includes tax) or `exclusive` (tax added on top)

A Tax Registration records regional registration in Stripe for automatic tax collection. Creating it does not register the business with the relevant tax authorities.

`tax.settings.status` describes whether configuration is sufficient for calculation. `pending` means a setting is missing and calculations fail until intervention. `active` alone does not establish readiness to collect tax.

- [[source-stripe-api-customers-update#October 2024 Acacia automatic tax location validation|October 2024 Acacia automatic tax location validation]] — 2024-10-28.acacia changelog for automatic Customer Update validation and the separate Create-time option.

- [[source-stripe-billing-taxes-collect#April 2025 preview automatic tax providers|April 2025 preview automatic tax providers]] — See the April 2025 preview automatic tax providers for the application setup order and the object fields that reported the provider.

- [[source-stripe-invoicing-taxes]] — November 2026 invoice-tax guide for finalization-time rates, automatic tax setup and filing-currency PDF display.

## Checkout Integration

- **New customers**: Checkout auto-creates customer + saves collected address; no extra config needed
- **Existing customers — use saved address**: verify address validity first
  - Accounts v2: check `automatic_indirect_tax.status = 'active'`
  - Customers v1: check `tax.automatic_tax = 'supported'` or `'not_collecting'`
- **Existing customers — use checkout-entered address**: `customer_update.shipping: 'auto'` or `customer_update.address: 'auto'` to propagate address to customer record
- **Wallet constraints**: Google Pay requires shipping address collection or existing customer with saved shipping; Apple Pay requires browser with Apple Pay v12+
- **Result**: `total_details.amount_tax` on Checkout Session

- [[source-stripe-checkout-collect-taxes#September 2024 Acacia required Tax IDs|September 2024 Acacia required Tax IDs]] — Dated supported-country condition for required Tax ID collection on Checkout Sessions and ordinary Payment Links.

## Accounts v2 vs Customers v1

Stripe Tax supports both the newer Accounts v2 API (GA for Connect, public preview for others) and the legacy Customers v1 API:

| | Accounts v2 | Customers v1 |
| --- | --- | --- |
| Session param | `customer_account` | `customer` |
| Validate address | `automatic_indirect_tax.status = 'active'` | `tax.automatic_tax = 'supported'/'not_collecting'` |
| Recommended | Yes (for new integrations) | Legacy |

- [[source-stripe-api-v2-core-accounts-update#October 2025 preview Stripe Tax payment method location|October 2025 preview Stripe Tax payment method location]] — October 2025 preview `location_source` enum addition and default PaymentMethod priority for Accounts v2 tax location.
- [[source-stripe-api-customers-object#October 2025 preview Customer tax location provider|October 2025 preview Customer tax location provider]] — October 2025 preview Customer v1 response field that identifies the provider used to resolve a tax location.

- [[source-stripe-invoicing-taxes]] — November 2026 invoice-tax guide with distinct Accounts v2 and Customers v1 location setup.

## Key Concepts

- **Tax codes**: categorize products for correct tax treatment (e.g., `txcd_92010001` = Shipping, `txcd_00000000` = Nontaxable); set on Product or inline `price_data.product_data`
- **Tax behavior**: `exclusive` = tax added on top of price; `inclusive` = tax embedded in price
- **Stripe-managed rates**: Stripe maintains rate database across jurisdictions; no manual updates required

- [[source-stripe-api-tax-registrations]] — Tax Registrations API family and operation map.

- [[source-stripe-api-tax-registrations-create]] — Create a Tax Registration through the dated endpoint.

- [[source-stripe-api-tax-registrations-object]] — Tax Registration object and status fields.

- [[source-stripe-api-tax-registrations-update]] — Update a Tax Registration through the dated endpoint.

- [[source-stripe-api-tax-settings-object]] — Stripe Tax Settings object and its defaults.

- [[source-stripe-api-tax-settings]] — Tax Settings API family, independent operation map and event context.

- [[source-stripe-api-tax-settings-update]] — Update Tax Settings and consult the separately documented Checkout defaults.

- [[source-stripe-api-tax-codes-list|November 2026 List Tax Codes API]] — pagination and code-specific performance location examples.
- [[source-stripe-api-tax-codes-object|November 2026 Tax Code object]] — classification fields and the nullable location requirements object.

- [[source-stripe-api-tax-ids]] — Tax IDs API family. Billing Customer Tax IDs covers verification and owner-specific examples separately.

- [[raw/stripe-api-tax-codes-retrieve-2026-11-07]] — Retrieve a Tax Code by ID. The With requirements response is an example.

- [[raw/stripe-api-tax-codes-2026-11-07]] — Tax Codes family and List, Retrieve, and object lookups.

- [[source-stripe-api-tax-settings-object#September 2025 Clover default Tax calculation provider|September 2025 Clover default Tax calculation provider]] — The September 30, 2025 Clover note adds the account-default tax calculation provider field on the Tax Settings object.

- [[source-stripe-api-tax-registrations-create#July 2026 Dahlia US parking Tax Registration types|July 2026 Dahlia US parking Tax Registration types]] — Dated US parking and mass-transit parking Tax Registration Create and readback, with type-specific FIPS jurisdiction input.

- [[source-stripe-connect-supported-embedded-components-product-tax-code-selector#November 2026 Connect embedded product tax code selector]] — Embedded product tax code selector, initialization and reporting scope.

- [[source-stripe-connect-supported-embedded-components-tax-threshold-monitoring#November 2026 Connect embedded tax threshold monitoring]] — Embedded tax threshold monitoring, permission and separate Tax coverage.

## Metronome invoice integration

Avalara AvaTax is a separate tax engine for Metronome-created Stripe invoices. It runs through Stripe's third-party tax-app framework, uses `invoiceitem.metadata.TaxCode`, and requires the invoice to remain in draft while Avalara calculates tax. Stripe's **Use automatic tax** setting is enabled for that framework, but this wording does not make Avalara a Stripe Tax calculation. The native Stripe Tax setup instead maps a Stripe product ID and derives classification from that Stripe product's tax code.

For Metronome-created Stripe invoices, Stripe Tax calculates and applies tax when the Stripe invoice is finalized. The integration requires Stripe Tax activation and registration, a linked Stripe customer with an address and Taxable status, and a mapped Stripe product with the appropriate tax code.

Metronome stores the Stripe product ID in `stripe_product_id` and maps it to `invoiceitem.price.product`. Multiple Metronome products can reuse one Stripe product when they share a tax code, so the custom field must not enforce uniqueness. Threshold and one-off payment-gated flows require explicit Stripe tax settings rather than account-level enablement alone.

## Anrok compliance-only coexistence

A Metronome integration guide documents a separate mode in which Stripe Tax performs the tax calculation while Anrok picks up Stripe transaction data for compliance, filing, and reporting. This differs from selecting Anrok as Stripe's third-party automatic-tax calculation provider. The guide does not establish that both engines calculate one invoice, nor does it define transaction-transfer timing, completeness, reconciliation, corrections, filing cadence, remittance, or failure handling.

## Payment Intents: Full Tax API

The April 2026 guide uses the standalone custom Tax API for this Calculate, Record and Reverse workflow. The November PaymentIntent Tax Association references below cover a separate lookup and linkage workflow.

For maximum control — especially line-item level reversals:

```js
// 1. Calculate
const calc = await stripe.tax.calculations.create({
  currency: 'usd',
  line_items: [{ amount: 1000, reference: 'L1', tax_code: 'txcd_99999999' }],
  customer_details: { address: { ... }, address_source: 'shipping' },
  shipping_cost: { amount: 500 },
});

// 2. Take payment, then record transaction
await stripe.tax.transactions.createFromCalculation({
  calculation: calc.id, reference: 'order_123',
});

// 3. Reversal (full or partial)
await stripe.tax.transactions.createReversal({
  original_transaction: 'tax_txn_...', reference: 'refund_123',
  mode: 'full', // or 'partial' for line-item level
});
```

**Choose PI Tax API over `automatic_tax`** when: you need line-item level reversals, work with multiple payment processors, or need full control over recording timing. See [[source-stripe-checkout-collect-taxes#Choose PI Tax Integration]] for the April 2026 guide’s separate custom Tax API decision and PaymentIntent attachment context.

Supports: IP-based initial estimate, quantity-based exemptions (e.g. NY clothing), EU inclusive pricing, ship-from address (beta for Illinois-origin rules).


- [[source-stripe-api-tax-calculations-create]] — Create API, customer input alternatives, item limits and tax date caveats.
- [[source-stripe-api-tax-calculations-object]] — Calculation totals, expiry, and line-item expansion.
- [[source-stripe-checkout-collect-taxes#November 2026 Create Tax Transaction from Calculation API]] — Recording API, unique references and liability posting time.
- [[source-stripe-api-tax-transactions-create-reversal]] — Tax Transaction reversal API, full and partial inputs and response fixture qualification.
- [[source-stripe-api-tax-transactions-line-items-object|Tax Transaction line item fields]] covers tax-inclusive and exclusive amounts, and reversal line quantity and details.
- [[source-stripe-api-tax-transactions-object|Tax Transaction object]] explains the liability timestamp and tax-rule date, line-item expansion, and the sale and reversal types.

- [[raw/stripe-api-tax-calculations-2026-11-07]] — Tax Calculations v1 operation map for Calculate, Retrieve and List lines.

- [[raw/stripe-api-tax-location-2026-11-07]] — Tax Locations operation map for creating, retrieving and listing performance venues.

- [[raw/stripe-api-tax-transactions-retrieve-2026-11-07]] — Retrieve a recorded Tax Transaction by ID. List its transaction line items through the separate operation.

- [[source-stripe-api-tax-calculations-line-items-object]] — Tax Calculation Line Item object, distinct from a recorded Tax Transaction Line Item.

### PaymentIntent Tax Association (November 2026)

The November API exposes the Tax Association linked to a PaymentIntent. Use the exact object and Find references for the associated Calculation and transaction-attempt scope.

- [[source-stripe-api-tax-associations-object]] — November 2026 Tax Association, linking the tracked PaymentIntent, its calculation and transaction attempts.

- [[raw/stripe-api-tax-associations-2026-11-07]] — Tax Associations family map for PaymentIntent tax integration.

- [[source-stripe-api-tax-associations-find]] — Find a Tax Association through the dated lookup endpoint.

- [[source-stripe-api-tax-associations-object#May 2025 preview Tax Association transaction attempts|May 2025 preview Tax Association transaction attempts]] — See the May 2025 preview Tax Association transaction attempts for the historical object-field replacement behind the separately documented November lookup.

- [[source-stripe-checkout-collect-taxes#November 2025 Clover automatic PaymentIntent tax commitment|November 2025 Clover automatic PaymentIntent tax commitment]] — The dated Clover release documents automatic commitment at capture for integrated Stripe Tax and the association lookup route.
- [[source-stripe-api-tax-associations-object#November 2025 preview Tax Association transaction attempt presence|November 2025 preview Tax Association transaction attempt presence]] — The dated preview makes the returned attempts field always present. Its list contents and the outcome of any attempt remain separate.

## Checkout Sessions: Display Tax Amounts

```js
// React: from checkoutState.checkout.total
checkout.total.taxExclusive.amount  // or taxInclusive — match your tax_behavior
checkout.total.subtotal.amount
checkout.total.total.amount

// HTML+JS: from session.total on 'change' event
session.total.taxExclusive.amount
```

## Manual Tax Rates (Legacy Alternative)

Use `stripe.taxRates.create()` when you need hard-coded rates instead of automatic calculation. **Stripe Tax is recommended** for most integrations.

- **TaxRate object**: `display_name`, `inclusive`, `percentage` (required); `country`, `state`, `jurisdiction` (optional); `percentage`/`country`/`state` are **immutable** — archive + create new to change

  The April 2026 Checkout guide calls `percentage`, `country`, and `state` immutable. The November Update reference lists optional `country` and `state`, omits `percentage`, and illustrates only changing `active`. Country and state mutability remains unresolved. See [[source-stripe-checkout-manual-tax-rates#November 2026 Update Tax Rate API|the dated authorities and archive effects]].

- **Fixed rates**: `line_items.tax_rates` (payment) or `subscription_data.default_tax_rates` (subscription)
- **Dynamic rates**: `line_items.dynamic_tax_rates` — Stripe matches customer shipping/billing address to rate; 30 supported countries (EU + AU + US); billing address auto-collected
- `tax_rates` and `dynamic_tax_rates` are **mutually exclusive** per line item
- Apple Pay + Google Pay disabled with dynamic rates unless `shipping_address_collection` is set
- **Tax reporting**: Dashboard exports; payment mode needs 2 exports (line item + totals); subscription mode uses Stripe Billing exports

- [[source-stripe-checkout-manual-tax-rates#November 2026 Create Tax Rate API]] — required creation fields, invoice-visible jurisdiction label, and inactive-rate scope.
- [[source-stripe-api-tax-rates-object|November 2026 Tax Rate object]] — automatic tax rate fields, manual jurisdiction scope, and archived-rate behavior.

- [[source-stripe-invoicing-taxes-tax-rates]] — November 2026 Invoicing guide for manual rates on draft invoice lines and invoice defaults.

## Sources

- [[source-metronome-integrations-tax-integrations-avalara]] — boundary between native Stripe Tax and Avalara through Stripe's third-party tax-app framework

- [[source-metronome-integrations-tax-integrations-anrok]] — distinction between Anrok as third-party calculator and Stripe Tax calculation with Anrok compliance, filing, and reporting

- [[source-stripe-managed-payments-tax-compliance]] — April and November 2026 guides identify Stripe Tax as the sole integrated tax solution for seller-responsible Managed Payments cases. Calculation fees receive no additional charge for Managed Payments transactions.
- [[source-stripe-checkout-taxes]] — Stripe Tax + Checkout: automatic_tax param, new/existing customer flows, Accounts v2 + Customers v1, customer_update, wallet constraints
- [[source-stripe-checkout-shipping]] — Shipping tax: `tax_code: 'txcd_92010001'` for ShippingRate objects
- [[source-stripe-checkout-manual-tax-rates]] — Manual Tax Rates: TaxRate API, fixed + dynamic rates, 30-country list, wallet constraints, Dashboard reporting exports
- [[source-stripe-checkout-collect-taxes]] — April 21, 2026 full guide for Checkout Sessions automatic tax, Tax ID Element preview flows, and the Payment Intents choice between Stripe-managed tax handling and custom Tax API calculation, transaction recording, and reversals. Its tax-ID tables enumerate 107 country/type rows, 96 distinct country codes, and 80 distinct enum types; the November 7, 2026 capture is a variant index only.
- [[source-stripe-billing-taxes-collect]] — May 2026 Billing tax guide with Stripe Tax and Tax Rates subscription variants; November 2026 same-URL capture is a navigation index only, and its variant bodies were not read here.
- [[source-stripe-billing-customer-tax-ids]] — Stripe Billing Customer Tax IDs guide (2026-05-13 and 2026-11-07 captures): dated type tables, qualified tax-impact footnote, AU ABN/EU VAT/GB VAT government checks, and object-specific validation events
- [[source-stripe-billing-taxes-migration]] — May and November 2026 subscription migration guide: live-mode automated tool, conditional inferred-location eligibility, manual tax-rate clearing, immutable price `tax_behavior`, schedules and preview checks
- [[source-metronome-integrations-tax-integrations-stripe-tax]] — Metronome customer/product mapping, finalization-time calculation, and threshold override

- [[source-stripe-api-tax-associations-find]] — Find API keyed by PaymentIntent ID, with versioned beta fixture.
- [[source-stripe-api-tax-calculations-line-items-object]] — Calculation line amounts, venue sourcing and tax breakdown expansion.
- [[source-stripe-api-tax-calculations-retrieve]] — Calculation lookup, required ID, expiry and the not-found response.
- [[source-stripe-api-tax-location-create]] — Tax Location Create API for performance addresses and venue sourcing.
- [[source-stripe-api-tax-location-object]] — November 2026 performance venue location schema and related Product field.
- [[source-stripe-api-tax-registrations]] — Registration API family, regional scope and the separate legal registration step.
- [[source-stripe-api-tax-registrations-create]] — Create API, effective date and expiry for a registration record.
- [[source-stripe-api-tax-registrations-object]] — Tax Registration object, activation, expiry and derived status.
- [[source-stripe-api-tax-registrations-update]] — Update API, expiration and the prohibition on deletion.
- [[source-stripe-api-tax-settings]] — Tax Settings API family and the `tax.settings.updated` event trigger.
- [[source-stripe-api-tax-settings-object]] — Tax Settings object, calculation readiness and `status_details`.
- [[source-stripe-api-tax-settings-update]] — Tax Settings Update API, parameter editability and returned status validation.

- [[source-stripe-api-tax-ids|November 2026 Tax IDs API family]] — Customer-nested and top-level operations, Customer event names, and document display scope.
- [[source-stripe-billing-customer-tax-ids#November 2026 Create Tax ID API]] — required inputs and the top-level create endpoint’s owner default.
- [[source-stripe-billing-customer-tax-ids#November 2026 Delete Customer Tax ID API]] — Customer-nested deletion, missing-object error, and the example’s ownership gap.
- [[source-stripe-billing-customer-tax-ids#November 2026 Tax ID Object]] — owner, Customer and Account fields, and nullable verification.
- [[source-stripe-billing-customer-tax-ids#November 2026 Retrieve Tax ID API]] — top-level lookup by Tax ID and the account and Customer scope.

- [[source-stripe-api-tax-calculations-retrieve#September 2024 Acacia Tax Calculation retrieval window|September 2024 Acacia Tax Calculation retrieval window]] — Dated Tax Calculation lookup by ID and expiry window.
- [[source-stripe-api-account-sessions-object#September 2024 Acacia tax embedded components|September 2024 Acacia tax embedded components]] — Dated Connect Account Session request and response support for Tax Settings and Tax Registrations embedded components.

- [[source-stripe-api-tax-rates-object#October 2024 Acacia retail delivery fee tax type|October 2024 Acacia retail delivery fee tax type]] — 2024-10-28.acacia changelog for the retail delivery fee enum and separate flat-rate representation.
- [[source-stripe-api-tax-rates-object#November 2024 Acacia service tax type|November 2024 Acacia service tax type]] — 2024-11-20.acacia changelog for the Malaysia Service Tax enum and the Calculation/Transaction link mismatch.
- [[source-stripe-api-invoices-object#December 2024 Acacia automatic tax disabled reason|December 2024 Acacia automatic tax disabled reason]] — 2024-12-18.acacia changelog for the invoice-finalization tax diagnostic and related response paths.
- [[source-stripe-billing-customer-tax-ids#December 2024 Acacia tax IDs for 19 countries|December 2024 Acacia tax IDs for 19 countries]] — 2024-12-18.acacia changelog for the 19 added tax ID types and their listed API surfaces.

- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded tax transaction export]] — Embedded tax transaction export, scoped data and Account Session permissions.

- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded tax registrations]] — Embedded tax registration listing, creation scope and Account Session permissions.

- [[source-stripe-data-query-tax-data#November 2026 Stripe Tax data queries]] — November 2026 Sigma and Data Pipeline guide to tax transaction, item and jurisdiction joins, currency-safe aggregation, and reporting examples.


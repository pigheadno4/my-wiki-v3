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
- **Rates**: Stripe maintains and updates tax rates; no manual rate management needed
- **Tax codes**: product/price-level `tax_code` field categorizes goods/services for correct rates; defaults to Tax Settings dashboard default if unset
- **Tax behavior**: `inclusive` (price includes tax) or `exclusive` (tax added on top)

## Checkout Integration

- **New customers**: Checkout auto-creates customer + saves collected address; no extra config needed
- **Existing customers — use saved address**: verify address validity first
  - Accounts v2: check `automatic_indirect_tax.status = 'active'`
  - Customers v1: check `tax.automatic_tax = 'supported'` or `'not_collecting'`
- **Existing customers — use checkout-entered address**: `customer_update.shipping: 'auto'` or `customer_update.address: 'auto'` to propagate address to customer record
- **Wallet constraints**: Google Pay requires shipping address collection or existing customer with saved shipping; Apple Pay requires browser with Apple Pay v12+
- **Result**: `total_details.amount_tax` on Checkout Session

## Accounts v2 vs Customers v1

Stripe Tax supports both the newer Accounts v2 API (GA for Connect, public preview for others) and the legacy Customers v1 API:

| | Accounts v2 | Customers v1 |
| --- | --- | --- |
| Session param | `customer_account` | `customer` |
| Validate address | `automatic_indirect_tax.status = 'active'` | `tax.automatic_tax = 'supported'/'not_collecting'` |
| Recommended | Yes (for new integrations) | Legacy |

## Key Concepts

- **Tax codes**: categorize products for correct tax treatment (e.g., `txcd_92010001` = Shipping, `txcd_00000000` = Nontaxable); set on Product or inline `price_data.product_data`
- **Tax behavior**: `exclusive` = tax added on top of price; `inclusive` = tax embedded in price
- **Stripe-managed rates**: Stripe maintains rate database across jurisdictions; no manual updates required

## Metronome invoice integration

Avalara AvaTax is a separate tax engine for Metronome-created Stripe invoices. It runs through Stripe's third-party tax-app framework, uses `invoiceitem.metadata.TaxCode`, and requires the invoice to remain in draft while Avalara calculates tax. Stripe's **Use automatic tax** setting is enabled for that framework, but this wording does not make Avalara a Stripe Tax calculation. The native Stripe Tax setup instead maps a Stripe product ID and derives classification from that Stripe product's tax code.

For Metronome-created Stripe invoices, Stripe Tax calculates and applies tax when the Stripe invoice is finalized. The integration requires Stripe Tax activation and registration, a linked Stripe customer with an address and Taxable status, and a mapped Stripe product with the appropriate tax code.

Metronome stores the Stripe product ID in `stripe_product_id` and maps it to `invoiceitem.price.product`. Multiple Metronome products can reuse one Stripe product when they share a tax code, so the custom field must not enforce uniqueness. Threshold and one-off payment-gated flows require explicit Stripe tax settings rather than account-level enablement alone.

## Anrok compliance-only coexistence

A Metronome integration guide documents a separate mode in which Stripe Tax performs the tax calculation while Anrok picks up Stripe transaction data for compliance, filing, and reporting. This differs from selecting Anrok as Stripe's third-party automatic-tax calculation provider. The guide does not establish that both engines calculate one invoice, nor does it define transaction-transfer timing, completeness, reconciliation, corrections, filing cadence, remittance, or failure handling.

## Payment Intents: Full Tax API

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

**Choose PI Tax API over `automatic_tax`** when: you need line-item level reversals, work with multiple payment processors, or need full control over recording timing.

Supports: IP-based initial estimate, quantity-based exemptions (e.g. NY clothing), EU inclusive pricing, ship-from address (beta for Illinois-origin rules).

### Terminal iOS 6.2.0 tax hook

For online creation, pass a persisted Tax Calculation ID from the backend, not a preview ID, and supply the amount including tax. The hook associates the calculation; it neither computes tax nor changes the amount. If linking fails, PaymentIntent creation fails. See [[source-github-stripe-terminal-ios]].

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
- **Fixed rates**: `line_items.tax_rates` (payment) or `subscription_data.default_tax_rates` (subscription)
- **Dynamic rates**: `line_items.dynamic_tax_rates` — Stripe matches customer shipping/billing address to rate; 30 supported countries (EU + AU + US); billing address auto-collected
- `tax_rates` and `dynamic_tax_rates` are **mutually exclusive** per line item
- Apple Pay + Google Pay disabled with dynamic rates unless `shipping_address_collection` is set
- **Tax reporting**: Dashboard exports; payment mode needs 2 exports (line item + totals); subscription mode uses Stripe Billing exports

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

---
title: "Stripe Checkout: Use Manual Tax Rates"
type: source
date_ingested: 2026-04-20
date_updated: 2026-12-01
original_format: webpage
raw_files:
  - "stripe-api-tax-rates-create-2026-11-07.md"
  - "stripe-api-tax-rates-update-2026-11-07.md"
  - "stripe-checkout-manual-tax-rates-2025.md"
tags: [stripe, checkout, tax, tax-rates, manual-tax, fixed-tax, dynamic-tax, checkout-sessions]
---

## Summary

Guide for using manual Tax Rates (the `stripe.taxRates` API) in Checkout — the alternative to Stripe Tax (`automatic_tax`). Covers creating Tax Rate objects, fixed vs dynamic rate strategies, wallet constraints, and tax reporting exports.

## Key Takeaways

- Manual Tax Rates are the legacy/manual alternative to Stripe Tax; **Stripe Tax is recommended** for 60+ country automated support
- **Two strategies**: fixed (known rate upfront) or dynamic (match rate to customer location)
- **TaxRate object**: `percentage`/`country`/`state` are **immutable** — create new + archive old to change

- [[source-stripe-checkout-manual-tax-rates#November 2026 Update Tax Rate API]] — The April guide and November Update schema leave country and state mutability unresolved. The November example changes only `active`.

- **Fixed**: `line_items.tax_rates` (payment mode) or `subscription_data.default_tax_rates` (subscription mode)
- **Dynamic**: `line_items.dynamic_tax_rates` — Stripe matches customer address to rate; billing address auto-collected; 30 supported countries
- `tax_rates` and `dynamic_tax_rates` are **mutually exclusive** per line item
- **Apple Pay + Google Pay**: disabled when using dynamic tax rates without `shipping_address_collection`
- **Tax reporting**: Dashboard exports; payment mode uses 2 exports (line item + totals); subscription mode uses Stripe Billing exports

## TaxRate Object

| Field | Required | Notes |
| --- | --- | --- |
| `display_name` | Yes | Shown to customer (e.g. "Sales Tax", "VAT", "GST") |
| `inclusive` | Yes | `true` = tax included in price; `false` = added on top |
| `percentage` | Yes | Up to 4 decimal places; **immutable** |
| `country` | No | ISO two-letter code; required for dynamic matching; **immutable** |
| `state` | No | Required for US dynamic matching; **immutable** |
| `jurisdiction` | No | Region label in Dashboard; differentiates same-% rates |
| `description` | No | Internal only — not shown to customer |

> `percentage`, `country`, and `state` are immutable. To change them: create a new TaxRate and archive the old one. The April 2026 guide supplies this statement. See [[source-stripe-checkout-manual-tax-rates#November 2026 Update Tax Rate API]] for the unresolved country and state mutability discrepancy.

- [[source-stripe-api-tax-rates-object]] — Dated Tax Rate object fields and reference schema.

- [[raw/stripe-api-tax-rates-list-2026-11-07]] — List manual Tax Rates with active and inclusive filters.

- [[raw/stripe-api-tax-rates-2026-11-07]] — Tax Rates family and creation/update event map.

- [[raw/stripe-api-tax-rates-retrieve-2026-11-07]] — Retrieve a Tax Rate by ID.

### November 2026 Create Tax Rate API

The [November 7 Create reference](https://docs.stripe.com/api/tax_rates/create) documents `POST /v1/tax_rates`. It requires a customer-visible `display_name` of up to 50 characters, a Boolean `inclusive`, and `percentage` expressed out of 100. The endpoint returns the created Tax Rate (Create raw lines 43–54 and 163–165).

The optional `active` controls whether the rate is active or archived. Inactive rates cannot be used in new applications or Checkout Sessions and still work for subscriptions and invoices that already have the rate set. Optional `jurisdiction` is a reporting label of up to 50 characters that appears on the customer’s invoice. `description` is for internal use. `country` and `state` are separate geographic fields (Create raw lines 56–74).

The `2026-10-28.endive` example supplies the `DE` jurisdiction label and illustrates an active, non-live rate with a percentage of 16 and null country and state (Create raw lines 11–41).

### November 2026 Update Tax Rate API

The [November 7 Update reference](https://docs.stripe.com/api/tax_rates/update) documents `POST /v1/tax_rates/{id}` with a required Tax Rate ID and returns the updated rate. With `active=false`, the archived rate cannot be used in new applications or Checkout Sessions. It still works on subscriptions and invoices that already have it set (Update raw lines 18–23, 47–53, and 164–166).

> [!warning] Contradiction
> The [[raw/stripe-checkout-manual-tax-rates-2025|April 20, 2026 Checkout guide]] calls `percentage`, `country`, and `state` immutable and directs readers to create a replacement and archive the old rate (April raw lines 57 and 239). The November Update reference lists optional `country` and `state` fields and omits `percentage` in its update parameter list (Update raw lines 47–78). Its `2026-10-28.endive` fixture changes only `active` and illustrates a non-live result with null country and state (Update raw lines 18–45). Whether an update can actually change country or state remains unresolved.

## Fixed vs Dynamic Tax Rates

| | Fixed | Dynamic |
| --- | --- | --- |
| Use case | Known rate upfront | Rate depends on customer location |
| Payment mode param | `line_items.tax_rates` | `line_items.dynamic_tax_rates` |
| Subscription mode param | `subscription_data.default_tax_rates` | N/A (not supported) |
| Address collection | Not required | Billing address auto-collected; shipping takes precedence |
| Supported countries | Any | 30 (EU + AU + US) |
| Wallet support | Full | Apple Pay + Google Pay disabled without `shipping_address_collection` |

## Dynamic Tax Rate Supported Countries

30 countries: AT, AU, BE, BG, CY, CZ, DE, DK, EE, ES, FI, FR, GB, GR, HR, HU, IE, IT, LT, LU, LV, MT, NL, PL, PT, RO, SE, SI, SK, US (state required for US).

## Tax Reporting Exports

- **Payment mode**: 2 Dashboard exports required:
  1. *Line item tax export* — per-line-item rates, inclusive/exclusive, amounts
  2. *Totals export* — aggregate tax + refund adjustments
- **Subscription mode**: use Stripe Billing tax exports instead

## Related Pages

- [[stripe-tax]] — Stripe Tax concept page (includes both automatic_tax and manual Tax Rates)
- [[source-stripe-checkout-taxes]] — Automatic tax collection via Stripe Tax

## Raw Sources

- [[raw/stripe-api-tax-rates-create-2026-11-07|Create Tax Rate API, captured 2026-11-07]]
- [[raw/stripe-api-tax-rates-update-2026-11-07|Update Tax Rate API, captured 2026-11-07]]
- [[stripe-checkout-manual-tax-rates-2025]] — Manual Tax Rates: TaxRate API, fixed + dynamic rates, 30-country list, wallet constraints, Dashboard reporting exports

## Related raw API references

The November 7, 2026 selectors below provide navigation only. They leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-payments-checkout-use-manual-tax-rates-2026-11-07|payments/checkout/use-manual-tax-rates · 2026-11-07]]
  - Full page `?ui=full-page` (uncollected)
  - Embedded form `?ui=checkout-form` (uncollected)

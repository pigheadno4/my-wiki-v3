---
title: "November 2026 Tax Transaction Object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax/transactions/object"
raw_files:
  - "stripe-api-tax-transactions-object-2026-12-29.md"
  - "stripe-api-tax-transactions-object-2026-11-07.md"
tags: [stripe, tax, api]
---

## December 29, 2026 · The Tax Transaction object

Stripe Tax interprets `tax_date` in Unix seconds in each taxing jurisdiction’s time zone to select the applicable tax rules and rates. The `tax.transaction` object describes a customer sale or order or a full or partial reversal of an earlier transaction.

- `tax_date` can be up to 31 days in the past or future. Stripe deploys tax changes ahead of their effective dates on no fixed schedule, so future rules and rates are not guaranteed.
- `created` records object creation in Unix seconds. `posted_at` records when tax liability is assumed or reduced. Request `line_items` with `expand` to see tax collected or refunded by item.

On November 7, 2026, `tax_date` identified the timestamp for selecting tax rules and rates without specifying its unit or time zone. On December 29, 2026, Stripe explicitly documented Unix seconds and interpretation in each taxing jurisdiction’s time zone. Both captures retain the 31-day bounds in either direction and the future-rate caveat (both L119–120). November described `livemode=false` for test mode. December explicitly covers all non-live objects, including sandbox objects (both L98–99).

Evidence — [[raw/stripe-api-tax-transactions-object-2026-12-29|The Tax Transaction object, December 29]] · Attributes, L83–84, L95–99, L104–105, L110–111 and L119–129.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Transaction type and fields

A `tax.transaction` represents a customer sale or order when `type=transaction`. A transaction with `type=reversal` represents a full or partial reversal of an earlier transaction and its nullable `reversal` field describes what was reversed.

The nullable `line_items` field describes tax collected or refunded by line item. The reference says Stripe omits it by default and accepts the `expand` parameter to include it. The nullable Customer ID and the customer details object are separate fields. Ship-from details and shipping cost are also separate, nullable objects.

- [[source-stripe-api-tax-rates-object#November 2024 Acacia service tax type]] — 2024-11-20.acacia reference. service_tax on Tax Rates, bulk Invoice line requests and the listed calculation and transaction breakdowns.

- [[source-stripe-api-tax-rates-object#September 2026 Endive new Stripe Tax types]] — 2026-09-30.endive reference. Dated tax type enum additions across listed resources.

## Tax dates

- `created` is when the API object was created, in Unix seconds.
- `posted_at` represents when the tax liability is assumed or reduced.
- `tax_date` selects the tax rules and rates in effect at that timestamp. The reference permits dates up to 31 days in either direction. For a future date, Stripe gives no guarantee that the rules and rates used will match those in effect on the date, because it deploys changes ahead of their effective dates on no fixed schedule.

## Example scope

The example is a non-live sale object with a populated `line_items` list, `reversal=null`, and coincident `created`, `posted_at`, and `tax_date` values. The example shows object shape. Expansion behavior is specified in the attribute description, and payment collection, settlement, and remittance are outside the example.

## Related Pages

- [[stripe-tax#Payment Intents: Full Tax API|Stripe Tax · Full Tax API]] for the calculate, record, and reverse flow.
- [[source-stripe-api-tax-calculations-object|Tax Calculation object]] for the upstream calculation.
- [[source-stripe-checkout-collect-taxes#November 2026 Create Tax Transaction from Calculation API|Create a Tax Transaction from a Calculation]] for recording tax.
- [[raw/stripe-api-tax-transactions-line-items-2026-11-07|Retrieve a committed standalone Tax Transaction’s line items]] for the separate collection endpoint.
- [[source-stripe-api-tax-transactions-line-items-object|Tax Transaction Line Item object]] for item fields.
- [[source-stripe-api-tax-transactions-create-reversal|Create a Tax Reversal]] for reversing an earlier transaction.

## Raw Sources

- [[raw/stripe-api-tax-transactions-object-2026-12-29|December 29, 2026 · The Tax Transaction object]]

- [[raw/stripe-api-tax-transactions-object-2026-11-07|November 2026 Tax Transaction object reference]]

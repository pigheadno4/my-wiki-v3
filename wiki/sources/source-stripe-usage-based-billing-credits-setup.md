---
title: "Stripe: Set Up Billing Credits"
type: source
date_ingested: 2026-05-05
date_updated: 2026-12-02
original_format: webpage
raw_files:
  - "stripe-changelog-clover-2025-10-29-credit-grant-optional-category-2026-11-07.md"
  - "stripe-changelog-acacia-2025-02-24-billing-credits-price-level-applicability-2026-11-07.md"
  - "stripe-api-billing-credit-grant-update-2026-11-07.md"
  - "stripe-usage-based-billing-credits-setup-2025.md"
tags: [stripe, billing, usage-based, credits, credit-grants, invoicing]
---

## Summary

End-to-end implementation guide for billing credits: creating credit grants (Dashboard + API), applying credits to invoices, retrieving balance summaries, listing transactions, and optionally funding credits via a one-off invoice.

## Key Details

**Prerequisites**: meter + metered price + subscription must exist before creating credit grants. Credits only apply to meter-price subscription line items (not Usage Records API).

**Create a credit grant** — `stripe.billing.creditGrants.create({ customer, name, applicability_config: { scope: { price_type: 'metered' } }, category: 'paid', amount: { type: 'monetary', monetary: { value: 1000, currency: 'usd' } } })`

**Price-level scoping** (specific metered item): pass `applicability_config.scope.billable_items[0].id = BILLABLE_ITEM_ID` to restrict the credit grant to a single price rather than all metered prices.

The example above comes from the May 5, 2026 implementation capture. Its parameter link uses `api-version=preview`, and its cURL example shows the `billable_items` request path. The `2025-02-24.acacia` changelog separately lists `prices` and `price_type`. These captures leave field equivalence and API-version selection unresolved. (Setup raw lines 64–76.)

**Credits applied automatically** at invoice finalization. Visible on invoice as "Credit grant applied" under Subtotal.

**Retrieve balance**: `stripe.billing.creditBalanceSummary.retrieve({ customer, filter: { type: 'applicability_scope', applicability_scope: { price_type: 'metered' } } })`

**List transactions**: `stripe.billing.creditBalanceTransactions.list({ customer, credit_grant })`

**Funding flow** (optional — collect payment then grant):
1. `stripe.invoices.create({ customer, description: 'credit purchase', collection_method: 'charge_automatically' })`
2. `stripe.invoiceItems.create({ customer, unit_amount_decimal: Decimal.from('1000'), currency: 'usd', invoice })`
3. `stripe.invoices.finalizeInvoice(INVOICE_ID, { auto_advance: true })`
4. Listen for `invoice.paid` webhook → then call `creditGrants.create`

- [[raw/stripe-billing-subscriptions-usage-based-billing-credits-implementation-guide-2026-11-07]] — November cURL implementation companion for Billing Credits.

- [[raw/stripe-changelog-acacia-2024-10-28-billing-credits-apis-2026-11-07]] — 2024-10-28.acacia reference. Dated introduction of Credit Grant and related Billing Credits APIs.

### February 2025 Acacia Billing Credit price scope

In `2025-02-24.acacia`, Credit Grant Create requires either `applicability_config.scope.prices` or `applicability_config.scope.price_type`. The first is a list of specific metered prices. The sole supported `price_type` value in that release is `metered`. The REST change table also lists both fields on the returned Credit Grant `applicability_config.scope`, and separately under `filter.applicability_scope` on Credit Balance Summary Retrieve. The latter can retrieve a balance summary for credit grants applicable to a list of prices. (Changelog raw lines 5–21 and 64–71.)

The Acacia note names `prices` and `price_type`. The guide above retains its separately captured `billable_items` example. See [[source-stripe-usage-based-billing-credits-overview#Eligibility and application|Billing Credits eligibility and application]] for the grant and invoice rules.

### October 2025 Clover Credit Grant optional category

The October 29, 2025 Clover release makes `category` optional on Credit Grant Create. A new grant defaults to `paid` when the field is omitted. The setup example above supplies `paid` explicitly. The introduction links to the Credit Grant object, with one query spelled `2025-10-29.clovery`. The REST table scopes the change to Create, and the direct API upgrade uses `Stripe-Version: 2025-10-29.clover`.

Ruby, Python, PHP, Java, and Node.js list Create binding changes. Go and .NET are marked unaffected in Changes. The release gives no response-field optionality, behavior for explicit null or empty input, retroactive effect, or Update contract. See [[source-stripe-usage-based-billing-credits-overview#Eligibility and application|Billing Credits eligibility and application]] for the separate lifecycle.

## Update a Credit Grant API

The [November 7, 2026 Stripe API reference](https://docs.stripe.com/api/billing/credit-grant/update) documents updating an existing [[stripe]] Billing Credit Grant by its required string ID. The request accepts optional `expires_at` and `metadata` and returns the updated grant. The reference says setting `expires_at` to empty makes the credits never expire (raw lines 54–67).

The cURL example calls `/v1/billing/credit_grants/{id}` with API version `2026-10-28.endive` and supplies an expiry timestamp and cost-basis metadata. The example response shows `livemode: false` (raw lines 9–52). See [[stripe-usage-based-billing#Credit Grants|Credit Grants]] and the [[source-stripe-usage-based-billing-credits-overview|Billing Credits overview]] for the grant lifecycle.

## Raw Sources

- [[raw/stripe-changelog-clover-2025-10-29-credit-grant-optional-category-2026-11-07|October 29, 2025 Clover Credit Grant optional category changelog]]
- [[raw/stripe-changelog-acacia-2025-02-24-billing-credits-price-level-applicability-2026-11-07|February 2025 Acacia Billing Credit price scope changelog]]
- [[raw/stripe-api-billing-credit-grant-update-2026-11-07|Update a Credit Grant API, 2026-11-07]]
- [[stripe-usage-based-billing-credits-setup-2025]] — verbatim webpage content (193 lines)

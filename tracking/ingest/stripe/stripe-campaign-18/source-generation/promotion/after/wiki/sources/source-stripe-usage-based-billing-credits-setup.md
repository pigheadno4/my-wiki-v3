---
title: "Stripe: Set Up Billing Credits"
type: source
date_ingested: 2026-05-05
date_updated: 2026-11-30
original_format: webpage
raw_files:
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

**Credits applied automatically** at invoice finalization. Visible on invoice as "Credit grant applied" under Subtotal.

**Retrieve balance**: `stripe.billing.creditBalanceSummary.retrieve({ customer, filter: { type: 'applicability_scope', applicability_scope: { price_type: 'metered' } } })`

**List transactions**: `stripe.billing.creditBalanceTransactions.list({ customer, credit_grant })`

**Funding flow** (optional — collect payment then grant):
1. `stripe.invoices.create({ customer, description: 'credit purchase', collection_method: 'charge_automatically' })`
2. `stripe.invoiceItems.create({ customer, unit_amount_decimal: Decimal.from('1000'), currency: 'usd', invoice })`
3. `stripe.invoices.finalizeInvoice(INVOICE_ID, { auto_advance: true })`
4. Listen for `invoice.paid` webhook → then call `creditGrants.create`

- [[raw/stripe-billing-subscriptions-usage-based-billing-credits-implementation-guide-2026-11-07]] — November cURL implementation companion for Billing Credits.

## Update a Credit Grant API

The [November 7, 2026 Stripe API reference](https://docs.stripe.com/api/billing/credit-grant/update) documents updating an existing [[stripe]] Billing Credit Grant by its required string ID. The request accepts optional `expires_at` and `metadata` and returns the updated grant. The reference says setting `expires_at` to empty makes the credits never expire (raw lines 54–67).

The cURL example calls `/v1/billing/credit_grants/{id}` with API version `2026-10-28.endive` and supplies an expiry timestamp and cost-basis metadata. The example response shows `livemode: false` (raw lines 9–52). See [[stripe-usage-based-billing#Credit Grants|Credit Grants]] and the [[source-stripe-usage-based-billing-credits-overview|Billing Credits overview]] for the grant lifecycle.

## Raw Sources

- [[raw/stripe-api-billing-credit-grant-update-2026-11-07|Update a Credit Grant API, 2026-11-07]]
- [[stripe-usage-based-billing-credits-setup-2025]] — verbatim webpage content (193 lines)

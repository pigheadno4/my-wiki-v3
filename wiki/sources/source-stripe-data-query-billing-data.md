---
title: "November 2026 Querying Stripe Billing Data with Sigma"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/query-billing-data"
raw_files:
  - "stripe-data-query-billing-data-2026-11-07.md"
tags: [stripe, sigma, billing, data-pipeline]
---

## November 2026 querying Billing data with Sigma

The November 7, 2026 [[stripe|Stripe]] guide uses Sigma or Data Pipeline for Billing analysis. Start from `subscriptions` for subscribers or `invoices` for invoicing. Join Customers, subscription items, products, prices and price tiers for the additional attributes used in the examples. [Table overview and sample joins](../../raw/stripe-data-query-billing-data-2026-11-07.md#L5-L150)

### Invoice line items, discounts and dates

On `invoice_line_items`, use `source_type` to interpret `source_id` as a subscription ID or invoice item ID. For a subscription source, the separate `subscription` column can be blank because the ID is already in `source_id`. The guide computes invoice discount by aggregating `invoice_line_item_discount_amounts` by invoice. Use line-item service periods where applicable. The invoice-level `period_start` and `period_end` can reflect when invoice items were created and do not consistently identify the customer's service period. The promotion-code example selects `times_redeemed`, but its printed SQL has no filter for the specific coupon mentioned in its introduction. [Invoice sources](../../raw/stripe-data-query-billing-data-2026-11-07.md#L152-L166) · [Discount sums and invoice periods](../../raw/stripe-data-query-billing-data-2026-11-07.md#L188-L228) · [Promotion code example](../../raw/stripe-data-query-billing-data-2026-11-07.md#L374-L392)

### Usage meters and invalid events

`billing_meters` describes aggregation methods. The hourly `billing_meter_event_summaries` sample joins meter IDs and filters by customer and requested window. The invalid-event sample joins `billing_meter_invalid_events` to `billing_meter_invalid_events_payload` by event ID and filters the payload's customer key to inspect error codes and messages. The guide also links the separate public-preview Meter Usage Analytics API, which supports grouping and filtering by meters, dimensions and tenants. [Meters and hourly summary](../../raw/stripe-data-query-billing-data-2026-11-07.md#L230-L283) · [Meter Usage Analytics](../../raw/stripe-data-query-billing-data-2026-11-07.md#L285-L302) · [Invalid-event tables](../../raw/stripe-data-query-billing-data-2026-11-07.md#L305-L327)

### Subscription item changes and MRR

The public-preview `subscription_item_change_events_v2_beta` guide specifies three-hour freshness in Sigma and seven hours in Data Pipeline. Recent changes can revise the last and current day's MRR. For incremental consumption, it separately instructs readers to allow up to 48 hours to settle. `event_timestamp` is UTC and `local_event_timestamp` uses the local account time zone as the guide describes it. The signed `mrr_change` is in minor units of the subscription item's settlement currency. [Freshness, settling and units](../../raw/stripe-data-query-billing-data-2026-11-07.md#L394-L425)

The v2-only `TRIAL_START`, `TRIAL_END` and `CONVERT_TRIAL` are lifecycle markers with zero MRR and quantity contribution. The related `ACTIVE_END` or `ACTIVE_START` records changes to active MRR or quantity. The v2-only `trial_offer_id` is nullable. `customer_change_event_type` describes the customer across subscriptions, so ending one item's active contribution can be a customer-level downgrade if another subscription in the same currency still contributes. [Trial markers and event scope](../../raw/stripe-data-query-billing-data-2026-11-07.md#L427-L473)

The monthly sample uses customer-level windowed revenue changes, exchange rates and monthly rollups for MRR and subscriber classifications. The SQL comments assume a single active subscription currency per customer at a time for counting subscribers across currencies. The printed results illustrate the calculation. [MRR and subscriber logic](../../raw/stripe-data-query-billing-data-2026-11-07.md#L475-L629) · [FX, currency assumption and monthly example](../../raw/stripe-data-query-billing-data-2026-11-07.md#L630-L821)

## Related Pages

- [[source-stripe-api-billing-meter-event-summary-list#Query window|Separate REST Meter Event Summary query window]]
- [[source-stripe-billing-subscriptions-usage-based-analytics#Public-preview Meter Usage Analytics API|Meter Usage Analytics API preview]]
- [[source-stripe-data-data-freshness#November 2026 Stripe data freshness|Sigma table freshness]]
- [[stripe-sigma-scheduled-query-runs#Related routes|Sigma scheduled query routes]]
- [[stripe-financial-reporting#Related routes|Stripe financial reporting routes]]

## Raw Sources

- [[raw/stripe-data-query-billing-data-2026-11-07|November 7, 2026 querying Stripe Billing data with Sigma]]

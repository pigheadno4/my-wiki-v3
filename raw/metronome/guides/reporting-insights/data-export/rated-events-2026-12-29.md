<!-- Source URL: https://docs.metronome.com/guides/reporting-insights/data-export/rated-events.md -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: llms.txt,sitemap.xml -->

---
agent:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://docs.metronome.com/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://docs.metronome.com/llms.txt
> Use this file to discover all available pages before exploring further.

# Rated events for finalized invoices

> [!NOTE]
>
> Rated events and unrated events are [Compute-Based Pricing Data Export Tables](https://docs.metronome.com/guides/platform-configuration/metronome-pricing-model.md#table-categories). These data models require contacting your Metronome sales representative to enable.

Rated events turn raw usage into priced, atomic revenue units by applying each customer's pricing, products, and credits to every event. They show exactly how much each event costs, powering precise billing, revenue and margin analysis, and customer-facing spend transparency from a single, unified dataset.

## How rated events work

When Metronome rates a usage event, it resolves the event against a customer's active contract, including their products, pricing, and any commits or credits. The result is one or more rated events, each representing a distinct priced unit of revenue.

A single usage event can produce multiple rated events in the following situations:

* **Multiple products matched:** The event matches more than one billable metric (for example, a request that counts toward both an API calls product and a data transfer product).
* **Commit boundary crossed:** Part of the usage is covered by a prepaid commit and the remainder is overage, so the covered portion and the overage portion appear as separate rated events.
* **Multiple credits applied:** Different credit types (for example, a promotional credit and a standard commit) each apply to different portions of the usage.
* **Multiple contracts matched:** The event matches more than one active contract. Note that this pattern is not a best practice, as it becomes difficult to track consumption correctly across multiple contracts.

Each rated event maps the transaction back to the customer, contract, invoice, product, and any commit or credit applied.

## What you can do with rated events

* Aggregate spend by any dimension included in event properties (region, model, cluster, workspace, user, etc.)
* Aggregate spend by any time dimension (minute, hour, day, week, month)
* Combine property dimensions with time dimensions for custom breakdowns
* Join back to the source `events` table via `transaction_id` for full end-to-end traceability

## Rated events vs. other data models

Metronome exports several related data models that serve different purposes. Understanding how they differ helps you choose the right dataset for your analysis.

| Data model | Granularity | Use it for |
| - | - | - |
| [`invoice`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#invoice) + [`line_item`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#line-item) | Per invoice, per product | Final invoice totals and per-product spend for a closed billing period. `invoice` contains invoice-level details such as the customer, billing period, status, and total. `line_item` contains one row per product with the final charged amount. |
| [`breakdowns_invoices`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#breakdowns-invoices) + [`breakdowns_line_items`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#breakdowns-line-items) | Daily (midnight-to-midnight UTC) | Daily subtotals scoped to an invoice period. `breakdowns_invoices` provides a day-level invoice summary and `breakdowns_line_items` provides the corresponding per-product daily spend. |
| [`rated_events`](#schema) | Per usage event | Event-level pricing detail. Rated events can reproduce the finalized invoice and breakdowns usage totals, except as noted in [caveats](#caveats), but also let you slice and dice spend across any time dimension or event property dimension that is not available in aggregated models. |

Use finalized invoice data when you need final billed amounts and invoice status. Use finalized breakdowns when you need daily totals within a billing period. Use finalized rated events when you need event-level detail, custom time windows, or spend breakdowns by properties such as region, model, cluster, or user.

## Use cases

**Finance**

* **Revenue recognition:** Support complex performance obligation calculations, nth-of-month billing, and more.
* **SOX audit:** Provide auditors with complete end-to-end auditability from usage event through to paid invoice.

**Engineering**

* **Margin optimization:** Aggregate spend by compute cluster, region, resource type, or any infrastructure dimension.

**GTM**

* **Customer spend tracking:** Provide your customers with a breakdown of their spend by user, product, time period, or any other dimension.

**Product**

* **Customer-of-customer tracking:** Enable your customers to track spend by any dimension to support their own customers.

## Finalized rated events

Finalized rated events are delivered once, after the associated invoice is finalized. A snapshot runs daily and exports rated events for all invoices finalized since the previous run. Finalized rated events represent a stable, immutable record of event rating for that billing period. The exported rated events roll up to the finalized invoice totals for usage-based products, except as noted in [caveats](#caveats).

> [!NOTE]
>
> **DRAFT RATED EVENTS COMING SOON**
>
> Finalized rated events only cover closed billing periods. We plan to add support for draft rated events, which will be delivered daily and cover all usage sent month-to-date. This will unlock near-real-time spend analytics and the ability to answer customer billing questions during an active period. Contact us via the [Metronome support portal](https://app.metronome.com/support) if this is important to your use case.

### Schema

| Column | Type | Description |
| - | - | - |
| `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
| `snapshot_timestamp` | `timestamp` | The timestamp (UTC) of the pipeline run that produced this row |
| `event_type` | `string` | The event type |
| `credit_type_id` | `string` | The denomination of the commit (e.g. CPUs or fiat) |
| `product_id` | `string` | The ID of the associated product |
| `billable_metric_id` | `string` | The ID of the billable metric the event is associated to |
| `met_customer_id` | `string` | The Metronome customer ID associated with the event (useful when using ingest aliases) |
| `event_customer_id` | `string` | The `customer_id` passed in the originating event |
| `contract_id` | `string` | The ID of the contract associated with the rated event |
| `invoice_id` | `string` | The ID of the invoice the event is associated to |
| `applied_commit_or_credit_id` | `string` | The ID of the commit or credit the event is associated to |
| `commit_segment_id` | `string` | The segment of the commit associated with the event |
| `timestamp` | `timestamp` | The timestamp (UTC) of the event |
| `received_at` | `timestamp` | The timestamp (UTC) when Metronome received the originating usage event |
| `transaction_id` | `string` | The unique ID of the originating usage event. Multiple rated rows can share this ID. |
| `rated_event_id` | `string` | The unique ID of this rated row. A single usage event can produce multiple rated rows, each with its own ID, through product or contract matches or commit and credit splits. |
| `quantity` | `decimal` | The quantity associated with the event |
| `rate` | `decimal` | The rate associated with the event |
| `list_rate` | `decimal` | The unit price from the rate card before overrides and commit rates. Only populated when an override priced the event and the rate card price isn't tiered; otherwise null. |
| `override_id` | `string` | The ID of the contract or commit-specific override that priced the event, when applicable |
| `total` | `decimal` | The total associated with the event |
| `properties` | `json` | The properties of the event |
| `watermark_timestamp` | `timestamp` | The timestamp (UTC) this row was last updated. Used as the watermark for incremental data exports. |

### Joining with other tables

| Join to | On | For |
| - | - | - |
| [`events`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#events) | `transaction_id` | Full event payload including raw properties |
| [`customer`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#customer) | `met_customer_id` | Customer name, aliases, custom fields. Use `met_customer_id` rather than `event_customer_id` since the latter may be an ingest alias rather than the Metronome customer ID. |
| [`invoice`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#invoice) | `invoice_id` | Invoice totals, status, billing provider details |
| [`contracts_commits`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#contracts-commits) | `applied_commit_or_credit_id` | Commit details, access schedule, ledger |

### Caveats

* **No support for SQL billable metrics:** Rated events are not generated for billable metrics defined using SQL. If your contract uses SQL-based billable metrics, those events will not appear in the rated events export.
* **Billable metrics added mid-billing period:** If a billable metric is created after a billing period has already started, usage events that arrived before the metric was created will not be rated. Rated events will only be generated for usage received after the billable metric was created, and the finalized invoice will reflect only that partial coverage. Reflows for metrics created after receipt are not currently reflected in rated or unrated events. Contact support about historical usage, and [track reflowed transaction IDs separately](#reflows-and-reconciliation).
* **Voided invoices are not reflected in rated events:** If an invoice is voided after it has been finalized and rated events have already been generated, the rated events for that period will not be updated or removed. To determine whether a rated event belongs to a voided invoice, join the `rated_events` table to the [`invoice`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#invoice) table on `invoice_id` and filter on invoice status.
* **Commit and credit amounts may differ from finalized invoice totals:** When aggregating commit or credit application amounts from rated events, the totals may not match the corresponding finalized invoice. This is because rated events use improved commit application logic that has not yet been backported to finalized invoices. In most cases, this affects only commit and credit allocation, not total billed amounts. If your contract uses commit rates or commit-specific overrides, total billed amounts can also differ: usage that draws down a commit in rated events may not draw it down on the invoice, or the other way around, so it's priced at a different rate. These discrepancies will be resolved when the improved logic is applied to finalized invoices in a future update.
* **Late-arriving events may be overcounted:** If an event backdated to an invoice's service period is received within about 10 seconds of that invoice being finalized, it may be counted in rated events but not on the finalized invoice. This can cause rated event totals to exceed the finalized invoice totals.

## Unrated events

Metronome checks every usage event received during a lookback window (34 days by default) and exports the ones it couldn't rate to the `unrated_events` data export table. An event can fail to rate for many reasons, such as a missing customer, no active contract for the customer, or no price for the product on the customer's contract. Use unrated events to find and fix these issues before they affect a finalized invoice, and to reconcile issues found after finalization.

To change the lookback window for your account, contact [Metronome support](https://app.metronome.com/support).

Unrated events are a sibling to rated events: `rated_events` contains usage that was successfully priced, and `unrated_events` contains usage that wasn't. The two datasets are complementary: evaluated against the same configuration, an event is either rated or unrated. An event can appear in both tables if your configuration changed between runs. For example, an event reported in an earlier `unrated_events` snapshot can later appear in `rated_events` after you add the missing price and the invoice is finalized. There are two other exceptions: reflowed events can stay in `unrated_events` after they rate successfully, and [events received within about 10 seconds of invoice finalization](#unrated-events-caveats) can appear in both tables. Together, the two tables account for most of the usage you send. See [unrated events vs. other data models](#unrated-events-vs-other-data-models) for the gaps.

> [!WARNING]
>
> Reflowed events that rate successfully are not currently removed from the unrated events snapshot. Track the `transaction_id` of each reflowed event that rated successfully, and exclude those events when you analyze `unrated_events`. See [reflows and reconciliation](#reflows-and-reconciliation).

### How unrated events work

Metronome checks each usage event against your configuration in a fixed order: event format, billable metrics, products, customer, contract, pricing, and, for finalized invoice periods, when the event arrived. If an event can't be matched all the way through to a price, it's exported as an unrated event.

Each row includes:

* **`unrated_reason`:** The highest-priority check that failed, such as `missing_customer` or `missing_price`. See [unrated reasons](#unrated-reasons).
* **`unrated_reason_subtype`:** More detail about the failure when available, such as whether a customer has no contracts at all or has contracts that don't cover the event's timestamp.
* **Configuration IDs:** The billable metric, product, contract, and rate card associated with the reported reason. IDs that Metronome couldn't resolve for that reason are null.

Each event appears **at most once per snapshot**, with a single reason. See [how the waterfall works](#how-the-waterfall-works) for how Metronome picks the reason when an event matches more than one metric, product, or contract.

### What you can do with unrated events

* Find usage that isn't being billed and identify the configuration change needed to fix it
* Count unrated events by reason, customer, event type, or time to prioritize what to fix first
* Estimate unbilled usage by aggregating event properties, such as tokens or compute hours
* Monitor whether new usage continues to arrive unrated after you change your configuration
* Join to the source `events` table via `transaction_id` for full end-to-end traceability

### Unrated events vs. other data models

| Data model | Contains | Use it for |
| - | - | - |
| [`events`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#events) | Every usage event Metronome ingested | Raw event payloads, regardless of whether they were rated |
| [`rated_events`](#schema) | Usage events that were successfully priced, delivered once after the invoice is finalized | Event-level spend, revenue, and margin analysis |
| [`unrated_events`](#unrated-events-schema) | Usage events received during the lookback window that could not be rated, refreshed with each snapshot | Finding and fixing usage that isn't being billed |

Some usage appears in neither `rated_events` nor `unrated_events`:

* Usage on draft invoices that would rate successfully. Only finalized rated events can be exported today; [draft rated events](#finalized-rated-events) aren't yet available.
* Events received before the lookback window that were never rated
* Events that only match `SUM` metrics with a value of zero, for a known customer
* Events for SQL billable metrics

See [caveats](#unrated-events-caveats).

> [!NOTE]
>
> Unrated events do cover draft invoices. For usage in an open billing period, Metronome checks whether each event would be rateable when the invoice is finalized, and exports it to `unrated_events` if it wouldn't be. This lets you find and fix issues before finalization, even though successfully rated draft usage isn't exported yet.

### Unrated events use cases

**Finance**

* **Revenue leakage:** Identify usage that was sent but never billed, and estimate its impact before invoices are finalized.
* **SOX audit:** Combine rated and unrated events to account for how usage was processed, and document the known gaps listed in [unrated events vs. other data models](#unrated-events-vs-other-data-models).

**Billing operations**

* **Month-end reconciliation:** Review unrated events before invoices finalize to catch missing contracts, customers, or prices.

**Engineering**

* **Integration monitoring:** Catch bad customer IDs, unexpected event types, or malformed properties introduced by changes to the code that sends usage.

### How unrated events are delivered

Each snapshot re-evaluates all usage events **received** during the lookback window and exports the current set of unrated events. Each snapshot is a complete picture of that window: if an event is rated successfully on a later run, it no longer appears in the next snapshot. The exception is reflowed events, which stay in the snapshot even after they rate successfully. See [reflows and reconciliation](#reflows-and-reconciliation).

By default, a new snapshot runs daily. Rows from earlier snapshots remain in the destination table, so filter on the latest `snapshot_timestamp` to see the current set of unrated events:

```sql theme={null}
SELECT *
FROM unrated_events
WHERE snapshot_timestamp = (SELECT MAX(snapshot_timestamp) FROM unrated_events)
```

The window is based on `received_at`, not `timestamp`, so:

* Events received **after** invoice finalization are included.
* **Backdated usage** (events timestamped before the current billing period) is identified and surfaced, even if its `timestamp` is older than the lookback window.

To monitor unrated usage, track newly received unrated events by `received_at`, reason, and customer to see whether your fixes reduce the amount of new usage that can't be rated. Because events leave the window as they age, a lower count, or an event dropping out of the export, doesn't on its own mean usage was recovered. Reconcile against your [reflow records](#reflows-and-reconciliation) and finalized invoices to confirm billing.

### Unrated events schema

The data export table is **`unrated_events`**. The data types below may be represented differently in your destination. All timestamps are in UTC.

| Column | Type | Description |
| - | - | - |
| `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION`. |
| `snapshot_timestamp` | `timestamp` | The time of the pipeline run that evaluated the event and produced this snapshot. |
| `unrated_reason` | `string` | The highest-priority reason the event could not be rated. See [unrated reasons](#unrated-reasons). |
| `unrated_reason_subtype` | `string` | More detail about the unrated reason, or null when none is available. See [resolve unrated events](#resolve-unrated-events). |
| `event_type` | `string` | The originating event's type. |
| `product_id` | `string` | The product associated with the reported reason, when known. |
| `billable_metric_id` | `string` | The metric associated with the reported reason, when known. For `billable_metric_created_after_receipt`, identifies the earliest-created matching metric, with metric ID breaking ties. |
| `met_customer_id` | `string` | The resolved Metronome customer ID, whether the event used a customer ID directly or an ingest alias. Null when the customer cannot be resolved. |
| `event_customer_id` | `string` | The `customer_id` supplied in the originating event; it may be an ingest alias. |
| `contract_id` | `string` | The contract associated with the reported reason, when known. |
| `rate_card_id` | `string` | The rate card associated with the reported reason, when known. |
| `timestamp` | `timestamp` | The event time supplied at ingestion; used to evaluate product configuration, contract coverage, pricing, and invoice service periods. |
| `received_at` | `timestamp` | The time Metronome received the event; used for the lookback window, metric creation eligibility, and late-arrival checks. |
| `transaction_id` | `string` | The originating event's transaction ID, supplied at ingestion. Use it to correlate usage and reflow records across snapshots. |
| `id` | `string` | Primary key for the unrated-event record in a snapshot. The same originating event has a different `id` in a different snapshot. |
| `properties` | `json` | The originating event's properties. |
| `watermark_timestamp` | `timestamp` | The time this row was last updated. Use it to track changes for incremental data exports. |

The metric, product, contract, and rate card IDs belong to the reported unrated reason. They can be null if the event did not pass an earlier check. The row does not list every metric, product, or contract that was checked.

### Joining unrated events with other tables

| Join to | On | For |
| - | - | - |
| [`events`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#events) | `transaction_id` | Full event payload as ingested |
| [`customer`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#customer) | `met_customer_id` | Customer name, aliases, custom fields. Null for `missing_customer` rows; use `event_customer_id` to find the ID or alias that was sent. |
| [`billable_metric`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#billable-metric) | `billable_metric_id` | Metric definition, including filters and creation time |
| [`contracts_contracts`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#contracts-contracts) | `contract_id` | Contract start and end dates, rate card |
| [`contracts_rate_cards`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#contracts-rate-cards) | `rate_card_id` | Rate card configuration for `missing_price` rows |

### Unrated reasons

The table below lists the reasons an event may be unrated, from highest to lowest priority. When an event fails for more than one reason, Metronome reports the highest-priority one; see [how the waterfall works](#how-the-waterfall-works). Subtypes inherit the priority of their parent reason. A null subtype means no further detail is available.

| Priority | Reason (`unrated_reason`) | Subtype (`unrated_reason_subtype`) | Description |
| - | - | - | - |
| 1 | **Invalid event format** (`invalid_event_format`) | `invalid_decimal_property` | A property used by a numeric aggregate (`SUM`, `MAX`, or `LATEST`) cannot be read as a decimal, for example `"1,000"`, and no other valid metric match remains. |
| 2 | **Missing billable metric** (`missing_billable_metric`) | `null` | No eligible billable metric matches the event's type and filters. |
| 2 | **Missing billable metric** (`missing_billable_metric`) | `billable_metric_created_after_receipt` | Matching metrics exist, but all were created after the event's original `received_at`. |
| 3 | **Missing product** (`missing_product`) | `billable_metric_not_linked_to_product` | A matching billable metric has no linked product at the event's `timestamp`. |
| 4 | **Missing customer** (`missing_customer`) | `null` | Metronome cannot find a customer for the event's customer ID or ingest alias. |
| 5 | **Missing contract** (`missing_contract`) | `no_contracts_for_customer` | No contract is available for the resolved customer. |
| 5 | **Missing contract** (`missing_contract`) | `no_contract_coverage` | The customer has contracts, but none covers the event's `timestamp`. |
| 6 | **Missing price** (`missing_price`) | `no_rate_card_on_contract` | A contract covers the event time but has no associated rate card. |
| 6 | **Missing price** (`missing_price`) | `product_not_priced_in_rate_card` | A rate card is available, but no price matches the product, event time, and pricing group values. |
| 7 | **Received after finalization** (`received_after_finalization`) | `null` | The event could otherwise be rated, but it was received at or after that invoice's grace period ended and the invoice was finalized. |
| 8 | **Unknown reason** (`not_rated_unknown_error`) | `null` | Metronome could not match the event and has no more specific reason. |

A few situations override this priority order. See [exceptions to the priority order](#exceptions-to-the-priority-order).

> [!NOTE]
>
> This export does not report duplicate events, so you won't see `duplicate_event`. Metronome still [deduplicates events by `transaction_id`](https://docs.metronome.com/guides/events/send-usage-events).

### How the waterfall works

Metronome checks the event format, billable metrics, products, customer, contract, and pricing. For usage in a finalized invoice period, it also checks when the event arrived. These checks form the waterfall shown below.

An event can match more than one metric, product, or contract. For each match, evaluation stops at the first check that fails. If any match passes all required checks, the event is not reported as unrated. If every match fails, Metronome reports the highest-priority reason from the [unrated reasons table](#unrated-reasons).

A metric must have been created by the event's `received_at` time and must not have been deleted by the event's `timestamp`. Product configuration, contract dates, and pricing are checked against the event's `timestamp`.

![The waterfall checks event values, billable metrics, products, the customer, contract dates, pricing, and invoice timing. If BM A is missing a product and BM B is missing a price, Metronome reports missing\_product because it has higher priority. If BM A passes all the checks and BM B fails, the event is not reported as unrated.](https://mintcdn.com/metronome-b35a6a36/hrGPMvbK-gAMhXpw/images/docs/reporting-insights/unrated-events-waterfall.svg?fit=max\&auto=format\&n=hrGPMvbK-gAMhXpw\&q=85\&s=8f16775912a77a4bf17d0beac098702e)

An event is reported as unrated only when every match fails. If several matches fail, Metronome reports the highest-priority reason.

[Open the full-size waterfall diagram](https://docs.metronome.com/images/docs/reporting-insights/unrated-events-waterfall.svg).

For example, Event 1 matches two billable metrics (BMs), **BM A** and **BM B**:

* **Both fail:** BM A is missing a product (`missing_product`), and BM B is missing a price (`missing_price`). Metronome reports only `missing_product`, because it has higher priority.
* **BM A passes, BM B fails:** BM A passes all required checks, while BM B is missing a price (`missing_price`). Event 1 is not reported as unrated. The same would be true if BM B passed and BM A failed.

This also applies when more than two metrics match. Once you address the reported reason, another reason may appear the next time the event is checked.

#### Exceptions to the priority order

* **Metrics that filter by customer:** If a metric needs the customer ID to finish matching and Metronome cannot find that customer, the reason is `missing_customer` rather than `missing_billable_metric`. However, if every matching metric was created after the event was received, the reason is still `missing_billable_metric` with subtype `billable_metric_created_after_receipt`.
* **Invalid numeric properties with an unknown customer:** If the customer is unknown and every matching metric has invalid numeric values or zero-value sums, the reason is `missing_customer` rather than `invalid_event_format`. For a known customer, invalid values in one metric don't cause the event to be reported as unrated as long as another metric can use the event's values.
* **Zero-value sums:** For a known customer, events that only match `SUM` metrics with a value of zero do not appear in rated or unrated events. Other valid matches are still checked.

### Resolve unrated events

Start with the reason and subtype, then check the event's `timestamp`, `received_at`, properties, and any metric, product, contract, or rate card IDs in the row. Fixing your configuration helps future events; usage already ingested may also need to be reprocessed with help from Metronome support. If you've already reflowed an event, see [reflows and reconciliation](#reflows-and-reconciliation).

For what each reason and subtype means, see [unrated reasons](#unrated-reasons).

| `unrated_reason` | `unrated_reason_subtype` | Actions you can take |
| - | - | - |
| `invalid_event_format` | `invalid_decimal_property` | Check the metric's aggregate property and the event payload. Use a supported decimal format, such as `"1000"`, and update the code that sends usage. Contact support to correct usage already ingested. |
| `missing_billable_metric` | `null` | Compare `event_type` and properties with your metric definitions, including filter values and metric eligibility dates. Correct the payload or create the intended metric before sending future usage. Contact support if historical usage needs to be reprocessed. |
| `missing_billable_metric` | `billable_metric_created_after_receipt` | Use `billable_metric_id` to inspect the metric and compare its creation time with `received_at`. Create metrics before sending usage. For historical usage, contact support about reprocessing and [track the affected `transaction_id` values yourself](#reflows-and-reconciliation). |
| `missing_product` | `billable_metric_not_linked_to_product` | Link the metric to the right product and check that the link applies at the event time. A link that starts in the future will not cover earlier usage. Contact support if you need to recover that usage. |
| `missing_customer` | `null` | Check `event_customer_id` against your customer records and ingest aliases in the same environment. Create the customer or fix the alias mapping, and use the correct ID or alias for future events. Contact support about reprocessing affected usage. |
| `missing_contract` | `no_contracts_for_customer` | Create a contract for the customer, including the rate card, with dates that cover the usage. Check that you're using the right customer and environment. |
| `missing_contract` | `no_contract_coverage` | Compare the event time with the contract's start and end dates. If the usage should be covered, create or edit the contract to include that period. If the event time is wrong, fix the source and contact support about the event already ingested. |
| `missing_price` | `no_rate_card_on_contract` | Add the rate card to the contract and check that it applies to the usage period. |
| `missing_price` | `product_not_priced_in_rate_card` | Check `product_id`, `contract_id`, and `rate_card_id`. Add or correct the product's rate for the usage period. For dimensional pricing, compare the event's properties with the rate's pricing group keys and values. |
| `received_after_finalization` | `null` | Compare `timestamp` and `received_at` with the invoice's service period and grace period. Check whether usage delivery is delayed or invoices are being finalized too early. Contact support to discuss billing the late usage; editing the configuration will not add it to the finalized invoice. |
| `not_rated_unknown_error` | `null` or `missing_invoice_attribution` | Contact [Metronome support](https://app.metronome.com/support) with the transaction ID, environment, snapshot time, and any metric, product, contract, or rate card IDs in the row. For `missing_invoice_attribution`, which is rare, also check that the invoice exists, is finalized, and belongs to the right customer and contract. |

> [!NOTE]
>
> Resending an accepted event with the same `transaction_id` will not update it, because Metronome treats it as a duplicate. Contact support to correct usage already ingested.

### Reflows and reconciliation

A **reflow** reprocesses usage that has already been ingested. Reflowed events that rate successfully are not currently removed from the unrated events snapshot, so they continue to appear as unrated. This includes events whose only matching metric was created after they were received.

**You need to track successfully reflowed events yourself.** Keep a record of each reflowed `transaction_id`, its environment, and whether it rated successfully. Exclude the events that rated successfully when you count unresolved events or estimate unbilled usage from `unrated_events`. Check that the usage was billed before marking an event as resolved.

Use `transaction_id` to find the same event across snapshots and in your reflow records. The exported `id` belongs to an unrated-event record in one snapshot; it changes when the same event appears in another snapshot.

### Unrated events caveats

* **No support for SQL billable metrics:** Unrated events are not generated for billable metrics defined using SQL. If your contract uses SQL-based billable metrics, usage for those metrics will not appear in the unrated events export.
* **Reflowed events stay in the snapshot:** Reflowed events that rate successfully still appear as unrated. Track them and exclude them from your analysis. See [reflows and reconciliation](#reflows-and-reconciliation).
* **Late-arriving events may be overcounted:** If an event backdated to an invoice's service period is received within about 10 seconds of that invoice being finalized, it may be reported as `received_after_finalization` even though it's also counted in rated events.
* **Check invoices to confirm billing:** An event will not appear here if any match succeeds, if it was received outside the lookback window, or if it only has zero-value sums for a known customer. Use finalized invoices and rated events to confirm what was billed.

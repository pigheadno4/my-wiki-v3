<!-- Source URL: https://docs.metronome.com/guides/reporting-insights/data-export/database-reference.md -->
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

# Database reference

This page provides a comprehensive schema reference for all data exported from Metronome to your data warehouse. Use this reference to understand the structure and contents of each table available in your exports.

For SQL query examples, see the [SQL cookbook](https://docs.metronome.com/guides/reporting-insights/data-export/cookbook.md).

> [!NOTE]
>
> **NULLABLE COLUMNS**
>
> Due to our export methodology, all columns may appear as nullable in your destination schema.

## Core entities

Foundational data types and entities used throughout Metronome.

> [accordion] billable\_metric
>
> ### `billable_metric`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | ID of the billable metric |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `aggregate` | `string` | The aggregation type |
> | `aggregate_keys` | `json` | The keys used for aggregation |
> | `group_keys` | `json` | The group by keys associated with this billable metric |
> | `name` | `string` | Name of the billable metric |
> | `created_at` | `timestamp` | The timestamp (UTC) of when the billable\_metric was created |
> | `archived_at` | `timestamp` | The timestamp (UTC) of when the billable\_metric was archived |
> | `updated_at` | `timestamp` | The timestamp (UTC) of when the billable\_metric was last updated |

> [accordion] credit\_type
>
> ### `credit_type`
>
> | Column | Type | Description |
> | - | - | - |
> | `_metronome_metadata_id` | `string` | Metronome metadata ID |
> | `id` | `string` | The credit type ID |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `name` | `string` | The name of the credit type |
> | `is_currency` | `boolean` | Whether or not the credit type is a currency, TRUE or FALSE |
> | `updated_at` | `timestamp` | The timestamp (UTC) this row was last updated |

### Events

The full set of deduplicated raw events received by Metronome, regardless of whether or not they matched a billable metric.

> [accordion] events
>
> ### `events`
>
> | Column | Type | Description |
> | - | - | - |
> | `transaction_id` | `string` | The unique ID of the event |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `customer_id` | `string` | The ID of the customer the event applies to |
> | `timestamp` | `timestamp` | The timestamp (UTC) of the event |
> | `event_type` | `string` | The event type |
> | `properties` | `json` | The properties of the event |
> | `_metronome_metadata_id` | `string` | Metronome metadata ID |
> | `updated_at` | `timestamp` | The timestamp (UTC) this row was last updated |

### Customers

Includes customer metadata stored in Metronome including their ingest aliases, which can be joined with the `events` table. The `archived_at` column is used to determine if the customer is active.

> [accordion] customer
>
> ### `customer`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The Metronome ID of the customer |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `name` | `string` | The name of the customer |
> | `ingest_aliases` | `json` | The ingest aliases of the customer |
> | `salesforce_account_id` | `string` | The Salesforce account ID for the customer |
> | `billing_provider_type` | `string` | The billing provider connected to the customer |
> | `billing_provider_customer_id` | `string` | The billing provider ID of the customer |
> | `custom_fields` | `json` | Custom fields attached to the customer |
> | `created_at` | `timestamp` | The timestamp (UTC) of when the customer was created |
> | `updated_at` | `timestamp` | The timestamp (UTC) of when the customer was last updated |
> | `archived_at` | `timestamp` | The timestamp (UTC) of when the customer was archived, if applicable |

> [accordion] customer\_billing\_provider\_configuration
>
> ### `customer_billing_provider_configuration`
>
> One row per billing provider configuration. A customer can have more than one configuration.
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The ID of the billing provider configuration |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `customer_id` | `string` | The Metronome ID of the customer |
> | `billing_provider` | `string` | The billing provider of the configuration (e.g. Stripe) |
> | `configuration` | `string` | JSON-encoded provider-specific settings, such as the customer's ID in the billing provider |
> | `unbillable_invoices_configuration` | `string` | JSON-encoded array of the configuration's unbillable invoice rules, each with an `invoice_type`, `fiat_credit_type_id`, and `max_amount` |
> | `external_account_information` | `string` | JSON-encoded identifiers of the billing provider account or delivery destination, such as the Stripe account ID |
> | `status` | `string` | The configuration status: `PENDING`, `ACTIVE`, `ERROR`, or `ARCHIVED` |
> | `created_at` | `timestamp` | The timestamp (UTC) of when the configuration was created |
> | `updated_at` | `timestamp` | The timestamp (UTC) of when the configuration was last updated |
> | `archived_at` | `timestamp` | The timestamp (UTC) of when the configuration was archived, if applicable |

## Invoicing

All invoice-related data including finalized invoices, drafts, and detailed breakdowns.

### Finalized invoices

Includes all invoices to customers that have been finalized or voided. No further changes can be made to these invoices or their corresponding line items.

> [accordion] invoice
>
> ### `invoice`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The Metronome invoice ID |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `status` | `string` | The Metronome invoice status: `FINALIZED` or `VOID` |
> | `billable_status` | `string` | Billable status of the invoice, `BILLABLE` or `UNBILLABLE` |
> | `total` | `decimal` | The invoice total |
> | `credit_type_id` | `string` | The credit type ID for the invoice |
> | `credit_type_name` | `string` | The name of the credit type associated with the invoice |
> | `customer_id` | `string` | The Metronome ID of the customer |
> | `plan_id` | `string` | Deprecated field - expect to be `NULL` |
> | `plan_name` | `string` | Deprecated field - expect to be `NULL` |
> | `contract_id` | `string` | The contract ID associated with the invoice |
> | `billing_provider_configuration_id` | `string` | The ID of the billing provider configuration Metronome used when it processed the invoice for its billing provider. Joins to `customer_billing_provider_configuration.id`. A later configuration change does not update this ID unless the invoice's billable status also changes |
> | `billing_provider_invoice_id` | `string` | The external invoice ID from the billing provider (e.g., Stripe) |
> | `billing_provider_type` | `string` | The type of external system billing provider (e.g. Stripe) |
> | `billing_provider_invoice_created_at` | `timestamp` | The timestamp (UTC) the external invoice was created by Metronome |
> | `billing_provider_invoice_external_status` | `string` | The status of the invoice in the external system (e.g. Stripe) |
> | `invoice_label` | `string` | The categorical label of the invoice |
> | `metadata` | `json` | [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#metadata) |
> | `start_timestamp` | `timestamp` | Beginning of the usage period that this invoice covers (UTC) |
> | `end_timestamp` | `timestamp` | End of the usage period that this invoice covers (UTC) |
> | `issued_at` | `timestamp` | The timestamp (UTC) of when the invoice was issued |
> | `updated_at` | `timestamp` | The timestamp (UTC) of when this row was last updated |

> [accordion] line\_item
>
> ### `line_item`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The line item ID |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `invoice_id` | `string` | The Metronome invoice ID associated with the line item |
> | `credit_grant_id` | `string` | Deprecated field - expect to be `NULL` |
> | `credit_type_id` | `string` | The credit type ID associated with the line item |
> | `credit_type_name` | `string` | The name of the credit type associated with the line item |
> | `name` | `string` | The line item description |
> | `quantity` | `decimal` | The quantity associated with the line item; this will always be `1` for invoice adjustments |
> | `total` | `decimal` | The line item total |
> | `commit_id` | `string` | The commit ID associated with the line item. Only present for Contract Invoices |
> | `product_id` | `string` | The product ID associated with the line item; this will always be `NULL` for invoice adjustments |
> | `group_key` | `string` | The group key associated with the line item |
> | `group_value` | `string` | The group value associated with the line item |
> | `unit_price` | `decimal` | The price associated with the line item |
> | `pricing_group_values` | `json` | Optional pricing group values array |
> | `metadata` | `json` | [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#metadata) |
> | `subscription_id` | `string` | The subscription ID associated with the line item. Only present for subscription charges. |
> | `is_prorated` | `boolean` | Indicates if the value is prorated over the period. For subscription charges only. |
> | `starting_at` | `timestamp` | The timestamp (UTC) of when the line item is effective from (inclusive) |
> | `ending_before` | `timestamp` | The timestamp (UTC) of when the line item is effective to (exclusive) |
> | `updated_at` | `timestamp` | The timestamp (UTC) of when the line item was last updated |

### Draft invoices

Includes all invoices to customers that are in a draft state. These tables are daily snapshots of invoices based on each customer's configuration and usage at a point-in-time during the day. The `updated_at` column is the time that the invoice row was calculated while the `snapshot_time` corresponds to the start of day (UTC). An invoice row will be populated once per day throughout a billing period until it is finalized or voided.

If an invoice is in a `DRAFT_INCOMPLETE` state, it means that Metronome hasn't fully computed the invoice. There will be no line items or total on the invoice. Exporting these invoices lets you know that the invoice exists, but Metronome has failed to compute it for some reason. Exporting incomplete invoices enables Metronome to send data to the specified destination as soon as possible. We expect these incomplete invoices to be hydrated in future snapshots.

> [accordion] draft\_invoice
>
> ### `draft_invoice`
>
> | Column | Type | Description |
> | - | - | - |
> | `_metronome_metadata_id` | `string` | Unique identifier for each draft invoice ID + snapshot\_time pair |
> | `id` | `string` | The Metronome invoice ID |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `snapshot_time` | `timestamp` | The timestamp (UTC) aligning with the start of the snapshot |
> | `status` | `string` | The Metronome invoice status: `DRAFT` or `DRAFT_INCOMPLETE` (see the `invoice` table for `FINALIZED` and `VOID` invoices) |
> | `total` | `decimal` | The invoice total |
> | `credit_type_id` | `string` | The credit type ID for the invoice |
> | `credit_type_name` | `string` | The name of the credit type associated with the invoice |
> | `customer_id` | `string` | The Metronome ID of the customer |
> | `plan_id` | `string` | Deprecated field - expect to be `NULL` |
> | `plan_name` | `string` | Deprecated field - expect to be `NULL` |
> | `contract_id` | `string` | The contract ID associated with the invoice |
> | `billing_provider_configuration_id` | `string` | The ID of the billing provider configuration for the invoice. Joins to `customer_billing_provider_configuration.id` |
> | `billable_status` | `string` | Billable status of the invoice, `BILLABLE` or `UNBILLABLE` |
> | `billing_provider_invoice_id` | `string` | The external invoice ID from the billing provider (e.g., Stripe) |
> | `billing_provider_invoice_created_at` | `timestamp` | The timestamp (UTC) of when the external invoice was created by Metronome |
> | `label` | `string` | The categorical label of the invoice |
> | `start_timestamp` | `timestamp` | Beginning of the usage period that this invoice covers (UTC) |
> | `end_timestamp` | `timestamp` | End of the usage period that this invoice covers (UTC) |
> | `updated_at` | `timestamp` | The timestamp (UTC) this row was last updated |

> [accordion] draft\_line\_item
>
> ### `draft_line_item`
>
> | Column | Type | Description |
> | - | - | - |
> | `_metronome_metadata_id` | `string` | Opaque unique identifier for each row |
> | `id` | `string` | The line item ID |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `snapshot_time` | `timestamp` | The timestamp (UTC) aligning with the start of the snapshot |
> | `invoice_id` | `string` | The Metronome invoice ID associated with the line item |
> | `credit_grant_id` | `string` | Deprecated field - expect to be `NULL` |
> | `credit_type_id` | `string` | The credit type ID associated with the line item |
> | `credit_type_name` | `string` | The name of the credit type associated with the line item |
> | `name` | `string` | The line item description |
> | `quantity` | `decimal` | The quantity associated with the line item; this will always be `1` for invoice adjustments |
> | `total` | `decimal` | The line item total |
> | `commit_id` | `string` | The commit ID associated with the line item. Only present for Contract Invoices |
> | `product_id` | `string` | The product ID associated with the line item; this will always be `NULL` for invoice adjustments |
> | `group_key` | `string` | The group key associated with the line item |
> | `group_value` | `string` | The group value associated with the line item |
> | `unit_price` | `decimal` | The price associated with the line item |
> | `pricing_group_values` | `json` | Optional pricing group values array |
> | `subscription_id` | `string` | The subscription ID associated with the line item. Only present for subscription charges. |
> | `is_prorated` | `boolean` | Indicates if the value is prorated over the period. For subscription charges only. |
> | `metadata` | `json` | [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#metadata) |
> | `starting_at` | `timestamp` | The timestamp (UTC) of when the line item is effective from (inclusive) |
> | `ending_before` | `timestamp` | The timestamp (UTC) of when the line item is effective to (exclusive) |
> | `updated_at` | `timestamp` | The timestamp (UTC) of when the line item was last updated |

### Invoice breakdowns

Invoice breakdowns are stored in four separate tables that are exported to your warehouse destination daily. The draft invoice data exports in snapshots that contains all month-to-date breakdown periods up to the snapshot timestamp. This ensures that any mid-billing period pricing and packaging changes, as well as backdated usage data, correctly reflect in the most recent draft invoice breakdown snapshot.

Finalized invoice breakdowns export incrementally as invoices finalize.

> [!NOTE]
>
> **INVOICE BREAKDOWN FILTERS**
>
> To reduce the volume of data exported to your data warehouse destination, you can filter invoice breakdown exports to ignore:
>
> * All \$0 total and >0 quantity invoices and line items
> * All \$0 and 0 quantity invoices and line items
>
> To enable filters, contact us via the [Metronome support portal](https://app.metronome.com/support).

> [accordion] breakdowns\_invoices
>
> ### `breakdowns_invoices`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The Metronome invoice breakdown ID |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `snapshot_timestamp` | `timestamp` | The timestamp (UTC) aligning with the start of the snapshot |
> | `invoice_id` | `string` | The Metronome invoice ID associated with the breakdown |
> | `customer_id` | `string` | The Metronome customer ID associated with the breakdown |
> | `transfer_id` | `string` | The Metronome transfer ID for this invoice breakdown |
> | `credit_type_id` | `string` | The ID of the credit type associated with the invoice |
> | `net_payment_term_days` | `integer` | The net payment term in days associated with the invoice |
> | `credit_type_name` | `string` | The name of the credit type associated with the invoice |
> | `subtotal` | `decimal` | Deprecated field—expect to be `NULL` unless using Plans data model |
> | `total` | `decimal` | The total for the invoice |
> | `type` | `string` | The invoice type |
> | `external_invoice` | `json` | The external invoice data |
> | `plan_id` | `string` | Deprecated field—expect to be `NULL` unless using Plans data model |
> | `contract_id` | `string` | The contract ID associated with the invoice |
> | `amendment_id` | `string` | The amendment ID associated with the invoice |
> | `custom_fields` | `json` | Custom fields that apply to the invoice |
> | `billable_status` | `string` | The invoice's billable status |
> | `window_size` | `string` | The size of the breakdown window—typically `DAILY` |
> | `metadata` | `json` | [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#metadata) |
> | `issued_at` | `timestamp` | The timestamp (UTC) when this invoice was issued |
> | `invoice_start_timestamp` | `timestamp` | Beginning of the usage period that this invoice covers (UTC) (inclusive) |
> | `invoice_end_timestamp` | `timestamp` | End of the usage period that this invoice covers (UTC) (exclusive) |
> | `breakdown_start_timestamp` | `timestamp` | The timestamp corresponding with the start of the breakdown window (inclusive) |
> | `breakdown_end_timestamp` | `timestamp` | The timestamp corresponding with the end of the breakdown window (exclusive) |
> | `updated_at` | `timestamp` | The timestamp (UTC) when this row last updated |

> [accordion] breakdowns\_line\_items
>
> ### `breakdowns_line_items`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The Metronome line item breakdown ID |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `snapshot_timestamp` | `timestamp` | The timestamp (UTC) aligning with the start of the snapshot |
> | `watermark_timestamp` | `timestamp` | The timestamp indicating the latest modification to this row |
> | `invoice_breakdown_id` | `string` | The Metronome invoice breakdown ID associated with the line item |
> | `name` | `string` | The name of the line item associated with the breakdown |
> | `transfer_id` | `string` | The Metronome transfer ID for this line item breakdown |
> | `group_key` | `string` | The group key associated with the line item |
> | `group_value` | `string` | The group value associated with the line item |
> | `quantity` | `decimal` | The quantity of this line item breakdown row—always 1 for invoice adjustments |
> | `total` | `decimal` | The total for the line item breakdown |
> | `unit_price` | `decimal` | The unit price for the line item |
> | `product_id` | `string` | The ID of the product for the line item—always NULL for invoice adjustments |
> | `product_type` | `string` | The type of product for the line item breakdown |
> | `credit_type_id` | `string` | The credit type ID associated with the line item |
> | `credit_type_name` | `string` | The name of the credit type associated with the line item |
> | `commit_id` | `string` | The commit ID associated with the line item breakdown |
> | `commit_segment_id` | `string` | The commit segment ID associated with the line item breakdown |
> | `commit_type` | `string` | The commit type associated with the line item breakdown |
> | `subscription_id` | `string` | The subscription ID associated with the line item breakdown—only present for subscription charges. |
> | `is_prorated` | `boolean` | Indicates if the value is prorated over the period. For subscription charges only. |
> | `line_item_id` | `string` | The unique line item id that can be used to join with records in the line\_item table |
> | `line_item_type` | `string` | The unique line item type that defines the type of revenue represented in the line item |
> | `custom_fields` | `json` | Custom fields that apply to the breakdown |
> | `pricing_group_values` | `json` | The pricing group values associated with the line item breakdown |
> | `presentation_group_values` | `json` | The presentation group values associated with the line item breakdown |
> | `billable_metric_id` | `string` | The billable metric ID that applies to the line item breakdown |
> | `metadata` | `json` | Additional metadata in JSON format (see [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#metadata)) |
> | `breakdown_start_timestamp` | `timestamp` | The timestamp corresponding with the start of the breakdown window (inclusive) |
> | `breakdown_end_timestamp` | `timestamp` | The timestamp corresponding with the end of the breakdown window (exclusive) |
> | `updated_at` | `timestamp` | The timestamp (UTC) when this row last updated |

> [accordion] breakdowns\_draft\_invoices
>
> ### `breakdowns_draft_invoices`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The Metronome invoice breakdown ID |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `snapshot_timestamp` | `timestamp` | The timestamp (UTC) aligning with the start of the snapshot |
> | `invoice_id` | `string` | The Metronome invoice ID associated with the breakdown |
> | `customer_id` | `string` | The Metronome customer ID associated with the breakdown |
> | `transfer_id` | `string` | The Metronome transfer ID for this invoice breakdown |
> | `credit_type_id` | `string` | The ID of the credit type associated with the invoice |
> | `net_payment_term_days` | `integer` | The net payment term in days associated with the invoice |
> | `credit_type_name` | `string` | The name of the credit type associated with the invoice |
> | `subtotal` | `decimal` | Deprecated field—expect to be `NULL` unless using Plans data model |
> | `total` | `decimal` | The total for the invoice |
> | `type` | `string` | The invoice type |
> | `external_invoice` | `json` | The external invoice data |
> | `plan_id` | `string` | Deprecated field—expect to be `NULL` unless using Plans data model |
> | `contract_id` | `string` | The contract ID associated with the invoice |
> | `billing_provider_configuration_id` | `string` | The ID of the billing provider configuration for the parent invoice. Joins to `customer_billing_provider_configuration.id` |
> | `amendment_id` | `string` | The amendment ID associated with the invoice |
> | `custom_fields` | `json` | Custom fields that apply to the invoice |
> | `billable_status` | `string` | The parent invoice's billable status |
> | `window_size` | `string` | The size of the breakdown window—typically `DAILY` |
> | `metadata` | `json` | Additional metadata in JSON format |
> | `issued_at` | `timestamp` | The timestamp (UTC) when this invoice was issued |
> | `invoice_start_timestamp` | `timestamp` | Beginning of the usage period that this invoice covers (UTC) (inclusive) |
> | `invoice_end_timestamp` | `timestamp` | End of the usage period that this invoice covers (UTC) (exclusive) |
> | `breakdown_start_timestamp` | `timestamp` | The timestamp corresponding with the start of the breakdown window (inclusive) |
> | `breakdown_end_timestamp` | `timestamp` | The timestamp corresponding with the end of the breakdown window (exclusive) |
> | `updated_at` | `timestamp` | The timestamp (UTC) when this row last updated |

> [accordion] breakdowns\_draft\_line\_items
>
> ### `breakdowns_draft_line_items`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The Metronome line item breakdown ID |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `snapshot_timestamp` | `timestamp` | The timestamp (UTC) aligning with the start of the snapshot |
> | `watermark_timestamp` | `timestamp` | The timestamp indicating the latest modification to this row |
> | `invoice_breakdown_id` | `string` | The Metronome invoice breakdown ID associated with the line item |
> | `name` | `string` | The name of the line item associated with the breakdown |
> | `transfer_id` | `string` | The Metronome transfer ID for this line item breakdown |
> | `group_key` | `string` | The group key associated with the line item |
> | `group_value` | `string` | The group value associated with the line item |
> | `quantity` | `decimal` | The quantity of this line item breakdown row; always 1 for invoice adjustments |
> | `total` | `decimal` | The total for the line item breakdown |
> | `unit_price` | `decimal` | The unit price for the line item |
> | `product_id` | `string` | The ID of the product for the line item; always NULL for invoice adjustments |
> | `product_type` | `string` | The type of product for the line item breakdown |
> | `credit_type_id` | `string` | The credit type ID associated with the line item |
> | `credit_type_name` | `string` | The name of the credit type associated with the line item |
> | `commit_id` | `string` | The commit ID associated with the line item breakdown |
> | `commit_segment_id` | `string` | The commit segment ID associated with the line item breakdown |
> | `commit_type` | `string` | The commit type associated with the line item breakdown |
> | `subscription_id` | `string` | The subscription ID associated with the line item breakdown; only present for subscription charges. |
> | `is_prorated` | `boolean` | Indicates if the value is prorated over the period. For subscription charges only. |
> | `line_item_id` | `string` | The unique line item id that can be used to join with records in the line\_item table |
> | `line_item_type` | `string` | The unique line item type that defines the type of revenue represented in the line item |
> | `custom_fields` | `json` | Custom fields that apply to the breakdown |
> | `pricing_group_values` | `json` | The pricing group values associated with the line item breakdown |
> | `presentation_group_values` | `json` | The presentation group values associated with the line item breakdown |
> | `billable_metric_id` | `string` | The billable metric ID that applies to the line item breakdown |
> | `metadata` | `json` | Additional metadata in JSON format (see [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#metadata)) |
> | `breakdown_start_timestamp` | `timestamp` | The timestamp corresponding with the start of the breakdown window (inclusive) |
> | `breakdown_end_timestamp` | `timestamp` | The timestamp corresponding with the end of the breakdown window (exclusive) |
> | `updated_at` | `timestamp` | The timestamp (UTC) when this row last updated |

## Contracts

Includes contract information. The `archived_at` column defines whether the contract has been archived or not.

> [accordion] contracts\_contracts
>
> ### `contracts_contracts`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | ID of the contract |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `snapshot_id` | `string` | The snapshot ID for the contract row |
> | `name` | `string` | Name of the contract |
> | `customer_id` | `string` | The customer ID of the contract |
> | `package_id` | `string` | The ID of the package the contract was created from, if applicable. |
> | `rate_card_id` | `string` | The rate card ID of the contract |
> | `billing_provider_configuration_id` | `string` | The ID of the contract's billing provider configuration at the time of the snapshot. Joins to `customer_billing_provider_configuration.id`. See `contracts_billing_provider_configuration_schedule` for the full schedule |
> | `stripe_subscription_id` | `string` | The ID of the Stripe subscription that the contract is linked to. Null if the contract is not linked to one |
> | `starting_at` | `timestamp` | The contract start timestamp (UTC) |
> | `ending_before` | `timestamp` | The contract end timestamp (UTC). This timestamp is exclusive. |
> | `archived_at` | `timestamp` | The timestamp (UTC) of when the contract was archived. |
> | `multiplier_override_prioritization` | `string` | The prioritization for a multiplier override. There are two options: • Lowest multiplier (default): The lowest multiplier, aka the biggest discount, is used. • Explicit: The override with the lowest priority will be prioritized. |
> | `net_payment_terms_days` | `integer` | The amount of time a customer has to pay a contract. For example, "net 30" |
> | `usage_statement_schedule_frequency` | `string` | The usage statement generation frequency. For example, "monthly" or "quarterly". |
> | `usage_statement_schedule_billing_anchor_date` | `timestamp` | The timestamp (UTC) that the contract's usage statement periods are aligned to. Period boundaries fall on this date and recur at `usage_statement_schedule_frequency`. This date may be before the contract starts, in which case the first usage statement covers a partial period from the contract start to the next boundary. |
> | `scheduled_charges_on_usage_invoices` | `string` | Valid values are `ALL` if scheduled invoices will be combined with usage invoices on the same date, otherwise null. |
> | `metadata` | [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#metadata) | JSON encoded object |
> | `created_at` | `timestamp` | The timestamp (UTC) of when the contract was created |
> | `created_by` | `string` | The entity the contract was created by |
> | `updated_at` | `timestamp` | The timestamp (UTC) at which this row was exported |

> [accordion] contracts\_billing\_provider\_configuration\_schedule
>
> ### `contracts_billing_provider_configuration_schedule`
>
> One row per interval in a contract's billing provider configuration schedule.
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The ID of the schedule interval |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `customer_id` | `string` | The customer ID of the contract |
> | `contract_id` | `string` | The ID of the contract |
> | `billing_provider_configuration_id` | `string` | The ID of the billing provider configuration for this interval, or null if the interval has none. Joins to `customer_billing_provider_configuration.id` |
> | `effective_at` | `timestamp` | The timestamp (UTC) when the interval starts (inclusive) |
> | `effective_until` | `timestamp` | The timestamp (UTC) when the interval ends (exclusive), or null if the interval has no end |
> | `updated_at` | `timestamp` | The timestamp (UTC) of when the schedule was last updated |

> [accordion] contracts\_commits
>
> ### `contracts_commits`
>
> > [!NOTE]
> >
> > The commits table only includes contract-level **commits**. It does not include customer-level commits or credits, or contract-level credits.
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The commit |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `snapshot_id` | `string` | The snapshot ID of the row |
> | `contract_id` | `string` | The contract ID of the commit |
> | `amendment_id` | `string` | The amendment ID associated with the commit |
> | `type` | `string` | The type of commit: `postpaid` or `prepaid` |
> | `name` | `string` | The name of the commit |
> | `priority` | `float` | The priority that defines the order in which commits should be applied |
> | `description` | `string` | The description of the commit |
> | `product_id` | `string` | The product ID associated with the commit |
> | `amount` | `float` | Deprecated (use the amount from the schedule items instead) |
> | `access_schedule` | `json` | [`AccessSchedule`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#contracts_commits-accessschedule) |
> | `invoice_schedule` | `json` | [`InvoiceSchedule`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#contracts_commits-invoiceschedule) The `invoice_schedule` is always set for "postpaid" commits, sometimes set for "prepaid" commits, and never for "credit" |
> | `rollover_fraction` | `float` | The fraction of the commit that was rolled over |
> | `rate_type` | `string` | Either `COMMIT_RATE` or `LIST_RATE` |
> | `applicable_product_ids` | `json` | JSON encoded list of applicable product IDs |
> | `applicable_product_tags` | `json` | JSON encoded list of applicable product tags |
> | `specifiers` | `json` | [`CommitSpecifier[]`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#contracts_commits-commitspecifier) - JSON encoded list of applicable usage |
> | `ledger` | `json` | [`CommitLedgerEntry[]`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#contracts_commits-commitledgerentry) |
> | `rolled_over_from_commit_id` | `string` | The commit ID the commit was rolled over from |
> | `rolled_over_from_contract_id` | `string` | The contract ID the commit was rolled over from |
> | `recurring_commit_id` | `string` | The ID of the parent config that created this commit (null if this commit was not created by a recurring commit) |
> | `metadata` | `json` | [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#metadata) |
> | `balance` | `float` | The current balance of the commit. This balance reflects the amount of commit that the customer has access to use at this moment. Expired and upcoming commit segments contribute 0 to the balance. The balance matches the sum of all ledger entries except when the sum of negative manual ledger entries exceeds the positive amount remaining on the commit. In that case, the balance is 0. All manual ledger entries associated with active commit segments are included in the balance, including future-dated manual ledger entries. |
> | `cost_basis` | `float` | The ratio of the amount paid for the commit to the amount of credit granted |
> | `updated_at` | `timestamp` | The timestamp (UTC) of when the commit was last updated |
> | `moved_to_history_at` | `timestamp` | The timestamp (UTC) of when the commit was moved to history, or null if it has not been moved to history. |
>
> #### `contracts_commits.AccessSchedule`
>
> ```typescript theme={null}
> interface AccessSchedule {
>   access_type: "quantity" | "spend";
>   credit_type_id: string;
>   credit_type_name: string;
>   schedule_items: Array<{
>     id: string;
>     /** ISO-8601 formatted timestamp */
>     date: string;
>     /** ISO-8601 formatted timestamp */
>     end_date: string | null;
>     /** Float */
>     amount: number;
>   }>;
> }
> ```
>
> #### `contracts_commits.InvoiceSchedule`
>
> ```typescript theme={null}
> interface InvoiceSchedule {
>   credit_type_id: string;
>   credit_type_name: string;
>   do_not_invoice: boolean;
>   schedule_items: Array<{
>     id: string;
>     /** ISO-8601 formatted timestamp */
>     date: string;
>     /** Float */
>     amount: number;
>     invoice_id: string | null;
>   }>;
>   recurring_schedule: {
>     /** ISO-8601 formatted timestamp */
>     start_date: string;
>     /** ISO-8601 formatted timestamp */
>     end_date: string;
>     /** Float */
>     amount: number;
>     amount_distribution: "divided" | "divided_rounded" | "each";
>     frequency: "annual" | "monthly" | "quarterly" | "semi_annual";
>     /** Float */
>     quantity?: number;
>     /** Float */
>     unit_price?: number;
>   } | null;
> }
> ```
>
> #### `contracts_commits.CommitLedgerEntry`
>
> ```typescript theme={null}
> type LedgerEntry =
>   | {
>       /**
>        * Represents the starting balance of a postpaid commit.
>        */
>       type: "postpaid_initial_balance";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>     }
>   | {
>       /**
>        * Represents deductions from the remaining obligation of the
>        * postpaid commit as the result of an invoice with usage that
>        * applies to this commit.
>        */
>       type: "postpaid_automated_invoice_deduction";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       invoice_id: string;
>     }
>   | {
>       /**
>        * Represents a true-up invoice that was issued for this commit to
>        * cover usage that was not covered by automated usage invoices.
>        */
>       type: "postpaid_trueup";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       invoice_id: string;
>     }
>   | {
>       /**
>        * Represents that a prepaid commit segment was started and the customer
>        * now has access to the usage amount for that segment. These segments
>        * are described in the access schedule of the prepaid commit.
>        */
>       type: "prepaid_segment_start";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>     }
>   | {
>       /**
>        * Represents deductions from the prepaid commit segment caused by a
>        * usage invoice that included usage applicable to this commit.
>        */
>       type: "prepaid_automated_invoice_deduction";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>       invoice_id: string;
>     }
>   | {
>       /**
>        * Represents unused usage from the prepaid commit which was rolled
>        * over to a new contract.
>        */
>       type: "prepaid_rollover";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>       new_contract_id: string;
>       new_commit_id: string;
>     }
>   | {
>       type: "prepaid_commit_canceled";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>       invoice_id: string;
>     }
>   | {
>       type: "prepaid_commit_credited";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>       invoice_id: string;
>     }
>   | {
>       /**
>        * Represents commit amount that was unused and expired at the end of
>        * a commit segment. Does not include usage that rolled over to a new
>        * contract.
>        */
>       type: "prepaid_segment_expiration";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>     }
>   | {
>       type: "prepaid_manual";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>       reason: string;
>     }
>   | {
>       type: "postpaid_manual";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>     };
> ```
>
> #### `contracts_commits.CommitSpecifier`
>
> ```typescript theme={null}
> type CommitSpecifier = {
>   product_id?: string;
>   product_tags?: string[];
>   presentation_group_values?: {
>     [key: string]: string;
>   };
>   pricing_group_values?: {
>     [key: string]: string;
>   };
> }
> ```

> [accordion] contracts\_balances
>
> ### `contracts_balances`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The ID of the balance |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `snapshot_id` | `string` | The snapshot ID of the row |
> | `customer_id` | `string` | The customer ID of the balance |
> | `contract_id` | `string` | The contract ID of the balance |
> | `amendment_id` | `string` | The amendment ID of the balance |
> | `type` | `string` | Either `postpaid`, `prepaid`, or `credit` |
> | `name` | `string` | The name of the balance |
> | `priority` | `float` | The priority that defines the order of balance application |
> | `description` | `string` | The description of the balance |
> | `product_id` | `string` | The product ID associated with the balance |
> | `access_schedule` | `json` | [`AccessSchedule`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#contracts_balances-accessschedule) |
> | `invoice_schedule` | `json` | [`InvoiceSchedule`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#contracts_balances-invoiceschedule) - The `invoice_schedule` is always set for "postpaid" commits, sometimes set for "prepaid" commits, and never for "credit" |
> | `rollover_fraction` | `float` | The fraction of the balance that was rolled over |
> | `rate_type` | `string` | Either `COMMIT_RATE` or `LIST_RATE` |
> | `applicable_product_ids` | `json` | JSON encoded list of applicable product IDs |
> | `applicable_product_tags` | `json` | JSON encoded list of applicable product tags |
> | `specifiers` | `json` | [`CommitSpecifier[]`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#contracts_balances-commitspecifier) - JSON encoded list of applicable usage |
> | `applicable_contract_ids` | `json` | JSON encoded list of applicable contract IDs |
> | `invoice_contract_id` | `string` | The invoice contract ID associated with the balance |
> | `ledger` | `json` | [`CommitLedgerEntry[]`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#contracts_balances-commitledgerentry) |
> | `rolled_over_from_commit_id` | `string` | The commit ID the balance was rolled over from |
> | `rolled_over_from_contract_id` | `string` | The contract ID the balance was rolled over from |
> | `recurring_commit_id` | `string` | The ID of the parent config that created this commit / credit (null if this commit was not created by a recurring commit / credit) |
> | `metadata` | `json` | [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#metadata) |
> | `balance` | `float` | The current balance of the credit or commit. This balance reflects the amount of credit or commit that the customer has access to use at this moment. Expired and upcoming credit or commit segments contribute 0 to the balance. The balance matches the sum of all ledger entries except when the sum of negative manual ledger entries exceeds the positive amount remaining on the credit or commit. In that case, the balance is 0. All manual ledger entries associated with active credit or commit segments are included in the balance, including future-dated manual ledger entries. |
> | `cost_basis` | `float` | The ratio of the amount paid for the commit to the amount of credit granted |
> | `updated_at` | `timestamp` | The timestamp (UTC) at which this row was exported |
> | `moved_to_history_at` | `timestamp` | The timestamp (UTC) of when the credit or commit was moved to history, or null if it has not been moved to history. |
>
> #### `contracts_balances.AccessSchedule`
>
> ```typescript theme={null}
> interface AccessSchedule {
>   access_type: "quantity" | "spend";
>   credit_type_id: string;
>   credit_type_name: string;
>   schedule_items: Array<{
>     id: string;
>     /** ISO-8601 formatted timestamp */
>     date: string;
>     /** ISO-8601 formatted timestamp */
>     end_date: string | null;
>     /** Float */
>     amount: number;
>   }>;
> }
> ```
>
> #### `contracts_balances.InvoiceSchedule`
>
> ```typescript theme={null}
> interface InvoiceSchedule {
>   credit_type_id: string;
>   credit_type_name: string;
>   do_not_invoice: boolean;
>   schedule_items: Array<{
>     id: string;
>     /** ISO-8601 formatted timestamp */
>     date: string;
>     /** Float */
>     amount: number;
>     invoice_id: string | null;
>   }>;
>   recurring_schedule: {
>     /** ISO-8601 formatted timestamp */
>     start_date: string;
>     /** ISO-8601 formatted timestamp */
>     end_date: string;
>     /** Float */
>     amount: number;
>     amount_distribution: "divided" | "divided_rounded" | "each";
>     frequency: "annual" | "monthly" | "quarterly" | "semi_annual";
>     /** Float */
>     quantity?: number;
>     /** Float */
>     unit_price?: number;
>   } | null;
> }
> ```
>
> #### `contracts_balances.CommitLedgerEntry`
>
> ```typescript theme={null}
> type LedgerEntry =
>   | {
>       /**
>        * Represents the starting balance of a postpaid commit.
>        */
>       type: "postpaid_initial_balance";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>     }
>   | {
>       /**
>        * Represents deductions from the remaining obligation of the
>        * postpaid commit as the result of an invoice with usage that
>        * applies to this commit.
>        */
>       type: "postpaid_automated_invoice_deduction";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       invoice_id: string;
>     }
>   | {
>       /**
>        * Represents a true-up invoice that was issued for this commit to
>        * cover usage that was not covered by automated usage invoices.
>        */
>       type: "postpaid_trueup";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       invoice_id: string;
>     }
>   | {
>       /**
>        * Represents that a prepaid commit segment was started and the customer
>        * now has access to the usage amount for that segment. These segments
>        * are described in the access schedule of the prepaid commit.
>        */
>       type: "prepaid_segment_start";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>     }
>   | {
>       /**
>        * Represents deductions from the prepaid commit segment caused by a
>        * usage invoice that included usage applicable to this commit.
>        */
>       type: "prepaid_automated_invoice_deduction";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>       invoice_id: string;
>     }
>   | {
>       /**
>        * Represents unused usage from the prepaid commit which was rolled
>        * over to a new contract.
>        */
>       type: "prepaid_rollover";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>       new_contract_id: string;
>       new_commit_id: string;
>     }
>   | {
>       type: "prepaid_commit_canceled";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>       invoice_id: string;
>     }
>   | {
>       type: "prepaid_commit_credited";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>       invoice_id: string;
>     }
>   | {
>       /**
>        * Represents commit amount that was unused and expired at the end of
>        * a commit segment. Does not include usage that rolled over to a new
>        * contract.
>        */
>       type: "prepaid_segment_expiration";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>     }
>   | {
>       type: "prepaid_manual";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>       reason: string;
>     }
>   | {
>       type: "postpaid_manual";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>     }
>   | {
>       /**
>        * Represents that a credit segment was started and the customer
>        * now has access to the usage amount for that segment. These segments
>        * are described in the access schedule of the credit.
>        */
>       type: "credit_segment_start";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>     }
>   | {
>       /**
>        * Represents deductions from the credit segment caused by a
>        * usage invoice that included usage applicable to this credit.
>        */
>       type: "credit_automated_invoice_deduction";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>       invoice_id: string;
>     }
>   | {
>       type: "credit_commit_canceled";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>       invoice_id: string;
>     }
>   | {
>       type: "credit_commit_credited";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>       invoice_id: string;
>     }
>   | {
>       /**
>        * Represents credit amount that was unused and expired at the end of
>        * a credit segment.
>        */
>       type: "credit_segment_expiration";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>     }
>   | {
>       type: "credit_manual";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>       reason: string;
>     };
> ```
>
> #### `contracts_balances.CommitSpecifier`
>
> ```typescript theme={null}
> type CommitSpecifier = {
>   product_id?: string;
>   product_tags?: string[];
>   presentation_group_values?: {
>     [key: string]: string;
>   };
>   pricing_group_values?: {
>     [key: string]: string;
>   };
> }
> ```

> [accordion] contracts\_recurring\_commits\_and\_credits
>
> > [!NOTE]
> >
> > This includes any recurring commits and credits that are defined on contracts.
>
> ### `contracts_recurring_commits_and_credits`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The unique ID of the recurring commit/credit |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `snapshot_id` | `string` | The snapshot ID of the row |
> | `contract_id` | `string` | The contract ID of the recurring commit/credit |
> | `customer_id` | `string` | The customer ID associated with the recurring commit/credit |
> | `type` | `string` | The type: `commit` or `credit` |
> | `name` | `string` | The name that's passed down to created commits/credits |
> | `priority` | `float` | The priority that's passed down to created commits/credits |
> | `description` | `string` | The description that's passed down to created commits/credits |
> | `product_id` | `string` | The product ID that's passed down to created commits/credits |
> | `access_amount` | `json` | [`AccessAmount`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#contracts_recurring_commits_and_credits-accessamount) |
> | `invoice_amount` | `json` | [`InvoiceAmount`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#contracts_recurring_commits_and_credits-invoiceamount) - Not set for recurring credits, but optional for recurring commits |
> | `rollover_fraction` | `float` | The rollover amount that's passed down to created commits/credits. Note that this controls rollover between contracts on contract transition, and not rollover from one period to the next. |
> | `rate_type` | `string` | The rate type that's passed down to created commits/credits |
> | `applicable_product_ids` | `json` | The applicable product IDs passed down to created commits/credits |
> | `applicable_product_tags` | `json` | The applicable product tags passed down to created commits/credits |
> | `specifiers` | `json` | [`CommitSpecifier[]`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#contracts_recurring_commits_and_credits-commitspecifier) - JSON encoded list of applicable usage |
> | `commit_duration` | `json` | [`CommitDuration`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#contracts_recurring_commits_and_credits-commitduration) How long each created commit is valid for starting from the start date. Currently the unit is always `PERIODS`, representing the length of the contract's billing periods (e.g. monthly, quarterly or annual) |
> | `proration` | `string` | Used to control whether the first or last billing periods are prorated. Valid values are `NONE`, `FIRST`, `LAST`, and `FIRST_AND_LAST`. Default is `FIRST_AND_LAST`. |
> | `proration_rounding` | `json` | [`ProrationRounding`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#contracts_recurring_commits_and_credits-prorationrounding) - Optional configuration for improved commit and invoice presentation. |
> | `recurrence_frequency` | `string` | If set, commits or credits are created based on the frequency specified and begin to recur at the start date specified on the recurring commit or credit config. Accepted values are `MONTHLY`, `QUARTERLY`, and `ANNUAL`. |
> | `metadata` | `json` | [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#metadata) |
> | `subscription_config` | `json` | [`SubscriptionConfig`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#contracts_recurring_commits_and_credits-subscriptionconfig) - Configuration for linked subscription |
> | `starting_at` | `timestamp` | The timestamp (UTC) of when the recurring credit or commit starts (inclusive) |
> | `ending_before` | `timestamp` | The timestamp (UTC) of when the recurring credit or commit ends (exclusive) |
> | `updated_at` | `timestamp` | The timestamp (UTC) of when the recurring commit / credit was last updated |
>
> #### `contracts_recurring_commits_and_credits.AccessAmount`
>
> ```typescript theme={null}
> interface AccessAmount {
>   access_type: "quantity" | "spend";
>   unit_price: number;
>   quantity: number;
>   credit_type_id: string;
>   credit_type_name: string;
> }
> ```
>
> #### `contracts_recurring_commits_and_credits.InvoiceAmount`
>
> ```typescript theme={null}
> interface InvoiceAmount {
>   unit_price: number;
>   quantity: number;
>   credit_type_id: string;
>   credit_type_name: string;
> }
> ```
>
> #### `contracts_recurring_commits_and_credits.CommitSpecifier`
>
> ```typescript theme={null}
> type CommitSpecifier = {
>   product_id?: string;
>   product_tags?: string[];
>   presentation_group_values?: {
>     [key: string]: string;
>   };
>   pricing_group_values?: {
>     [key: string]: string;
>   };
> }
> ```
>
> #### `contracts_recurring_commits_and_credits.CommitDuration`
>
> ```typescript theme={null}
> enum CommitDurationUnit {
>   PERIODS = "PERIODS",
> }
>
> interface CommitDuration {
>   unit: CommitDurationUnit;
>   value: number;
> }
> ```
>
> #### `contracts_recurring_commits_and_credits.ProrationRounding`
>
> ```typescript theme={null}
> interface ProrationRounding {
>   access: {
>     rounding_method: "round_up" | "round_down" | "round_half_up";
>     decimal_places: number;
>   };
>   invoice: {
>     rounding_method: "round_up" | "round_down" | "round_half_up";
>     decimal_places: number;
>   };
> }
> ```
>
> #### `contracts_recurring_commits_and_credits.SubscriptionConfig`
>
> ```typescript theme={null}
> enum SubscriptionAllocationForRecurringCommitEnum {
>   POOLED = "pooled",
>   INDIVIDUAL = "individual",
> }
>
> type SubscriptionConfig = {
>   subscription_id: string;
>   apply_seat_increase_config: {
>     is_prorated: boolean;
>   };
>   allocation: SubscriptionAllocationForRecurringCommitEnum;
>   access_policy?: "BILLING_PERIOD_PAID" | "INITIAL_BILLING_PERIOD_PAID_ONLY" | null;
> };
> ```
>
> `access_policy` is null or absent when no access policy is configured.
> With `BILLING_PERIOD_PAID`, the subscription period corresponding to the credit period must be paid in order for access to be granted.
> With `INITIAL_BILLING_PERIOD_PAID_ONLY`, all credits will be released after the subscription's initial period is paid.

> [accordion] contracts\_usage\_filter\_schedule
>
> > [!TIP]
> >
> > Usage filters change over time, so each row represents a distinct version of a usage filter. To determine the correct version of a usage filter at a given point in time, filter the table by:
> >
> > * `contract_id`
> > * `starting_at >= {TIME_PERIOD_START}`
> > * `ending_before <= {TIME_PERIOD_END}`
> >
> > (Filter by all three qualifiers combined.)
>
> ### `contracts_usage_filter_schedule`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The Metronome ID of the contract usage filter |
> | `contract_id` | `string` | The ID of the contract associated with the usage filter |
> | `starting_at` | `timestamp` | The timestamp (UTC) of the starting timestamp the usage filter is active (inclusive) |
> | `ending_before` | `timestamp` | The timestamp (UTC) of the ending timestamp the usage filter is active (inclusive) |
> | `group_key` | `string` | The group key for the usage filter |
> | `group_values` | `json` | Group values for this usage filter row, stored in a JSON encoded list |
> | `metadata` | `json` | [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#metadata) |
> | `updated_at` | `timestamp` | The timestamp (UTC) at which this row was exported |

> [accordion] contracts\_usage\_filters
>
> ### `contracts_usage_filters`
>
> > [!TIP]
> >
> > Usage filters change over time, so each row represents a distinct version of a usage filter. To determine the correct version of a usage filter at a given point in time:
> >
> > * Filter the table by `contract_id` and `starting_at <= {TIME}`
> > * Select the row with the largest `version`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The Metronome ID of the contract usage filter |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `snapshot_id` | `string` | The ID of the snapshot this row was transferred during |
> | `contract_id` | `string` | The ID of the contract associated with the usage filter |
> | `version` | `integer` | The version of the usage filter |
> | `starting_at` | `timestamp` | The timestamp (UTC) of the starting timestamp the usage filter is active (inclusive) |
> | `group_key` | `string` | The group key for the usage filter |
> | `group_values` | `json` | Group values for this usage filter row, stored in a JSON encoded list |
> | `metadata` | `json` | [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#metadata) |
> | `updated_at` | `timestamp` | The timestamp (UTC) at which this row was exported |

> [accordion] contracts\_prepaid\_balance\_threshold\_configurations
>
> ### `contracts_prepaid_balance_threshold_configurations`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | Same as `contract_id` |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `snapshot_id` | `string` | The snapshot ID for the row |
> | `contract_id` | `string` | The contract ID associated with the prepaid balance threshold configuration |
> | `enabled` | `boolean` | Whether prepaid balance threshold billing is enabled |
> | `threshold_amount` | `float` | The prepaid balance threshold at which to trigger threshold commit creation |
> | `recharge_to_amount` | `float` | The amount to recharge the balance to when the threshold is reached |
> | `commit_name` | `string` | The name to use as the line item of the threshold charge |
> | `commit_description` | `string` | The description used in the threshold commit |
> | `commit_product_id` | `string` | The fixed product ID used for prepaid balance threshold commits |
> | `commit_applicable_product_ids` | `json` | JSON encoded list of applicable product IDs for the commit |
> | `commit_applicable_product_tags` | `json` | JSON encoded list of applicable product tags for the commit |
> | `payment_gate_type` | `string` | The payment gate type: `STRIPE`, `EXTERNAL`, or `NONE` |
> | `tax_type` | `string` | The tax provider used: `STRIPE`, `ANROK`, `PRECALCULATED`, or `NONE` |
> | `stripe_payment_type` | `string` | The payment type if using Stripe payment gate: `PAYMENT_INTENT` or `INVOICE` |
> | `metadata` | `json` | [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#metadata) |
> | `updated_at` | `timestamp` | The timestamp (UTC) at which this row was exported |
> | `commit_duration_value` | `integer` | The numeric component of the commit duration, starting from the end of the invoice's service period. If not set, defaults to one year |
> | `commit_duration_unit` | `string` | The unit component of the commit duration: `DAYS`, `WEEKS`, `MONTHS`, or `YEARS`. If not set, defaults to one year |
> | `commit_rollover_fraction` | `float` | Fraction of the created commit's unused balance that will roll over on contract transitions. Between 0 and 1. If not set, defaults to 1 (100%) |
> | `commit_rate_type` | `string` | Either `COMMIT_RATE` or `LIST_RATE` |

> [accordion] contracts\_spend\_threshold\_configurations
>
> ### `contracts_spend_threshold_configurations`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | Same as `contract_id` |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `snapshot_id` | `string` | The snapshot ID for the row |
> | `contract_id` | `string` | The contract ID associated with the spend threshold configuration |
> | `enabled` | `boolean` | Whether spend threshold billing is enabled |
> | `threshold_amount` | `float` | The spend threshold at which to trigger threshold commit creation |
> | `commit_name` | `string` | The name to use as the line item of the threshold charge |
> | `commit_description` | `string` | The description used in the threshold commit |
> | `commit_product_id` | `string` | The ID of the fixed product used for spend threshold commits |
> | `payment_gate_type` | `string` | The payment gate type: `STRIPE`, `EXTERNAL`, or `NONE` |
> | `tax_type` | `string` | The tax provider used: `STRIPE`, `ANROK`, `PRECALCULATED`, or `NONE` |
> | `stripe_payment_type` | `string` | The payment type if using Stripe payment gate: `PAYMENT_INTENT` or `INVOICE` |
> | `metadata` | `json` | [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#metadata) |
> | `updated_at` | `timestamp` | The timestamp (UTC) at which this row was exported |

> [accordion] contracts\_subscriptions
>
> ### `contracts_subscriptions`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The ID of the subscription |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `snapshot_id` | `string` | The snapshot ID for the row |
> | `customer_id` | `string` | The Metronome ID of the customer |
> | `contract_id` | `string` | The current contract ID |
> | `product_id` | `string` | The product ID of the subscription |
> | `name` | `string` | The name of the subscription |
> | `description` | `string` | The description of the subscription |
> | `billing_frequency` | `string` | The billing frequency of the subscription |
> | `billing_cycle_config` | `json` | [`BillingCycleConfig`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#contracts_subscriptions-billingcycleconfig) - Configuration for subscription billing and invoicing |
> | `collection_schedule` | `string` | The collection schedule of the subscription |
> | `is_prorated` | `boolean` | Whether or not the subscription is prorated |
> | `proration_rounding` | `json` | [`ProrationRounding`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#contracts_subscriptions-prorationrounding) - Optional configuration for improved invoice presentation. |
> | `invoice_behavior` | `string` | The invoice behavior of the subscription |
> | `quantity_schedule` | `json` | The quantity schedule of the subscription |
> | `fiat_credit_type_id` | `string` | The fiat credit type ID used by the subscription |
> | `custom_credit_type_id` | `string` | The custom credit type ID the subscription is priced in; null if priced in fiat currency |
> | `metadata` | `json` | [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#metadata) |
> | `starting_at` | `timestamp` | The timestamp (UTC) of when the subscription starts |
> | `ending_before` | `timestamp` | The timestamp (UTC) of when the subscription ends |
> | `created_at` | `timestamp` | The timestamp (UTC) of when the subscription was created |
> | `updated_at` | `timestamp` | The timestamp (UTC) at which this row was exported |
> | `status` | `string` | The subscription status at export time: `NOT_STARTED`, `INCOMPLETE`, `ACTIVE`, `UNPAID`, or `ENDED`. Null for subscriptions without payment gating. |
> | `payment_gate_config` | `json` | [`PaymentGateConfig`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#contracts_subscriptions-paymentgateconfig) - Null for subscriptions without payment gating. |
>
> #### `contracts_subscriptions.BillingCycleConfig`
>
> ```typescript theme={null}
> enum SubscriptionInvoicePlacementEnum {
>   ON_USAGE_INVOICE = "ON_USAGE_INVOICE",
>   ON_SCHEDULED_INVOICE = "ON_SCHEDULED_INVOICE",
> }
>
> interface BillingCycleConfig {
>   anchor_date: timestamp;
>   invoice_placement: SubscriptionInvoicePlacementEnum;
> }
> ```
>
> #### `contracts_subscriptions.ProrationRounding`
>
> ```typescript theme={null}
> interface ProrationRounding {
>   rounding_method: "round_up" | "round_down" | "round_half_up";
>   decimal_places: number;
> }
> ```
>
> #### `contracts_subscriptions.PaymentGateConfig`
>
> The payment gate configuration specifies the payment provider and tax provider for the subscription.
>
> ```typescript theme={null}
> interface PaymentGateConfig {
>   type: "STRIPE";
>   tax: "NONE" | "STRIPE" | null;
> }
> ```
>
> For example:
>
> ```json theme={null}
> {
>   "type": "STRIPE",
>   "tax": "NONE"
> }
> ```

> [accordion] contracts\_subscription\_seat\_balances
>
> ### `contracts_subscription_seat_balances`
>
> One row per subscription seat and seat-specific prepaid commit or credit.
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | Unique row ID formed from the contract ID, seat ID, and commit or credit ID |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `snapshot_id` | `string` | The snapshot ID of the row |
> | `customer_id` | `string` | The customer ID of the contract |
> | `contract_id` | `string` | The contract ID that scopes the seat balance |
> | `seat_id` | `string` | The seat ID specified when the seat was added to the subscription |
> | `commit_or_credit_id` | `string` | The ID of the underlying commit or credit |
> | `type` | `string` | `commit` or `credit` |
> | `balance` | `float` | The current balance remaining for this seat's commit or credit |
> | `starting_at` | `timestamp` | The timestamp (UTC) when the commit or credit becomes active, inclusive |
> | `ending_before` | `timestamp` | The timestamp (UTC) when the commit or credit expires, exclusive; null if no end is set |
> | `access_type` | `string` | How the balance is drawn down: `spend` or `quantity` |
> | `credit_type_id` | `string` | The credit type ID for `spend` access; `00000000-0000-0000-0000-000000000000` for `quantity` access |
> | `ledger` | `json` | [`SeatLedgerEntry[]`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#contracts_subscription_seat_balances-seatledgerentry) |
> | `updated_at` | `timestamp` | The timestamp (UTC) at which this row was exported |
>
> #### `contracts_subscription_seat_balances.SeatLedgerEntry`
>
> ```typescript theme={null}
> type SeatLedgerEntry =
>   | {
>       type: "prepaid_segment_start";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>     }
>   | {
>       type: "prepaid_seat_based_adjustment";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>     }
>   | {
>       type: "prepaid_automated_invoice_deduction";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>       invoice_id: string;
>       contract_id: string;
>     }
>   | {
>       type: "prepaid_manual";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>       reason: string;
>     }
>   | {
>       type: "prepaid_rollover";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>       new_commit_id: string;
>       new_contract_id?: string;
>     }
>   | {
>       type: "prepaid_segment_expiration";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>     }
>   | {
>       type: "credit_segment_start";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>     }
>   | {
>       type: "credit_seat_based_adjustment";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>     }
>   | {
>       type: "credit_automated_invoice_deduction";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>       invoice_id: string;
>       contract_id: string;
>     }
>   | {
>       type: "credit_manual";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>       reason: string;
>     }
>   | {
>       type: "credit_rollover";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>       new_credit_id: string;
>       new_contract_id?: string;
>     }
>   | {
>       type: "credit_segment_expiration";
>       /** ISO-8601 formatted timestamp */
>       timestamp: string;
>       /** Float */
>       amount: number;
>       segment_id: string;
>     };
> ```

> [accordion] contracts\_scheduled\_charges
>
> ### `contracts_scheduled_charges`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The ID of the scheduled charge |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `snapshot_id` | `string` | The snapshot ID for the row |
> | `contract_id` | `string` | The contract ID associated with the scheduled charge |
> | `amendment_id` | `string` | The amendment ID associated with the scheduled charge |
> | `name` | `string` | The name of the scheduled charge |
> | `description` | `string` | The description of the scheduled charge |
> | `product_id` | `string` | The product ID associated with the scheduled charge |
> | `credit_type_id` | `string` | The ID of the credit type or currency |
> | `credit_type_name` | `string` | The name of the credit type or currency |
> | `schedule` | `json` | [`Schedule`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#contracts_scheduled_charges-schedule) |
> | `metadata` | `json` | [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#metadata) |
> | `updated_at` | `timestamp` | The timestamp (UTC) at which this row was exported |
>
> #### `contracts_scheduled_charges.Schedule`
>
> ```typescript theme={null}
> interface Schedule {
>   schedule_items: Array<{
>     id: string;
>     /** ISO-8601 formatted timestamp */
>     date: string;
>     /** Float */
>     amount: number;
>   }>;
>   recurring_schedule: {
>     /** ISO-8601 formatted timestamp */
>     start_date: string;
>     /** ISO-8601 formatted timestamp */
>     end_date: string;
>     /** Float */
>     amount: number;
>     amount_distribution: "divided" | "divided_rounded" | "each";
>     frequency: "annual" | "monthly" | "quarterly" | "semi_annual";
>     /** Float */
>     quantity?: number;
>     /** Float */
>     unit_price?: number;
>   } | null;
> }
> ```

> [accordion] contract\_hierarchy\_configurations
>
> ### `contract_hierarchy_configurations`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | Same as `contract_id` |
> | `contract_id` | `string` | The contract ID associated with the hierarchy configuration |
> | `parent_contract_id` | `string` | The ID of the parent contract in the hierarchy. Only populated for child contracts. |
> | `parent_customer_id` | `string` | The ID of the parent customer in the hierarchy. Only populated for child contracts. |
> | `child_info` | `json` | JSON encoded array of child contract information (each containing contract\_id and customer\_id). Only populated for parent contracts. |
> | `updated_at` | `timestamp` | The timestamp (UTC) at which this row was last updated |
> | `metadata` | `json` | [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#metadata) |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `snapshot_id` | `string` | The snapshot ID for the row |
> | `payer` | `string` | The payer associated with the contract. Only populated for child contracts. |
> | `usage_statement_behavior` | `string` | The usage statement behavior configuration. Only populated for child contracts. |
> | `invoice_consolidation_type` | `string` | The type of invoice consolidation configured. Only populated for parent contracts. |

> [accordion] contracts\_credit\_type\_conversion\_schedules
>
> ### `contracts_credit_type_conversion_schedules`
>
> One row per segment of a contract's conversion rate schedule for a custom pricing unit.
> The table only has rows for custom pricing units with a [conversion rate override](https://docs.metronome.com/guides/pricing-packaging/make-pricing-changes/use-currency-custompricingunits.md#override-the-conversion-rate-on-a-contract) on the contract.
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | Unique row ID formed from the contract ID, custom pricing unit ID, and segment start |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `snapshot_id` | `string` | The snapshot ID of the row |
> | `contract_id` | `string` | The ID of the contract |
> | `custom_credit_type_id` | `string` | The ID of the custom pricing unit |
> | `fiat_per_custom_credit` | `float` | The amount of the rate card's fiat currency that one custom pricing unit converts to during the segment; null if the rate card's conversion rate applies |
> | `starting_at` | `timestamp` | The timestamp (UTC) when the segment starts, inclusive |
> | `ending_before` | `timestamp` | The timestamp (UTC) when the segment ends, exclusive; null if the segment has no end |
> | `metadata` | `json` | [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#metadata) |
> | `updated_at` | `timestamp` | The timestamp (UTC) at which this row was exported |

### Contract modifications

Includes any modifications of contracts. The `contracts_overrides` table holds any overrides on top of an existing contract. The `contracts_transitions` and `contracts_edits` tables contain information about contracts ending, renewing, or changing.

> [accordion] contracts\_overrides
>
> ### `contracts_overrides`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The ID of the override |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `snapshot_id` | `string` | The snapshot ID for the row |
> | `contract_id` | `string` | The contract ID of the override |
> | `amendment_id` | `string` | The amendment ID of the override |
> | `product_id` | `string` | The product ID of the override |
> | `entitled` | `boolean` | Whether or not the override is entitled |
> | `rate_type` | `string` | Either `multiplier`, `overwrite_flat`, or `overwrite_percentage`. `NULL` if this does not override the rate |
> | `multiplier` | `float` | The multiplier of the override |
> | `priority` | `float` | Only defined for contracts with EXPLICIT multiplier override prioritization |
> | `new_rate` | `json` | [`Rate`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#contracts_overrides-rate) |
> | `credit_type_id` | `string` | Only defined for "overwrite\_flat", "overwrite\_tiered", "overwrite\_subscription", or "overwrite\_custom" rate types |
> | `credit_type_name` | `string` | Only defined for "overwrite\_flat", "overwrite\_tiered", "overwrite\_subscription", or "overwrite\_custom" rate types |
> | `applicable_product_tags` | `json` | JSON encoded list of strings |
> | `override_specifiers` | `json` | [`OverrideSpecifier[]`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#contracts_overrides-overridespecifier) |
> | `target` | `string` | Either `COMMIT_RATE` or `LIST_RATE`. Indicates which rate the override applies to |
> | `is_commit_specific` | `boolean` | Whether or not the override is commit specific |
> | `metadata` | `json` | [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#metadata) |
> | `tiered_override` | `json` | Rates and tiers for tiered overrides |
> | `starting_at` | `timestamp` | The timestamp (UTC) of when the override starts (inclusive) |
> | `ending_before` | `timestamp` | The timestamp (UTC) of when the override ends (exclusive) |
> | `created_at` | `timestamp` | The timestamp (UTC) of when the override was created |
> | `updated_at` | `timestamp` | The timestamp (UTC) at which this row was exported |
>
> #### `contracts_overrides.OverrideSpecifier`
>
> ```typescript theme={null}
> type OverrideSpecifier = {
>   commit_ids?: string[];
>   product_id?: string;
>   product_tags?: string[];
>   pricing_group_values?: Array<{
>     name: string;
>     value: string;
>   }>;
>   presentation_group_values?: Array<{
>     name: string;
>     value: string;
>   }>;
>   // If set, the override will only apply to usage that burns down commits / credits that were created by the specified recurring config
>   recurring_commit_ids?: string[];
>   any_commit_or_credit_ids?: string[];
> };
> ```
>
> #### `contracts_overrides.Rate`
>
> ```typescript theme={null}
> type Rate =
>   | {
>       type: "flat";
>       unit_price: number;
>     }
>   | {
>       type: "percentage";
>       fraction: number;
>       use_list_prices: boolean;
>     }
>   | {
>       type: "subscription";
>       unit_price: number;
>       quantity: number;
>     };
> ```

> [accordion] contracts\_transitions
>
> ### `contracts_transitions`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The ID of the transition event |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `snapshot_id` | `string` | The snapshot ID for the row |
> | `type` | `string` | The transition type, e.g. "renewal" |
> | `contract_id` | `string` | The current contract ID |
> | `from_contract_id` | `string` | The contract ID that applies prior to the transition |
> | `to_contract_id` | `string` | The contract ID that applies after the transition |
> | `date` | `timestamp` | The timestamp (UTC) of the transition |
> | `metadata` | `json` | [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#metadata) |
> | `updated_at` | `timestamp` | The timestamp (UTC) at which this row was exported |

> [accordion] contracts\_edits
>
> ### `contracts_edits`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The ID of the contract edit |
> | `contract_id` | `string` | The contract ID of the edit |
> | `timestamp` | `timestamp` | The timestamp (UTC) of the edit |
> | `edits` | `json` | Details of the edits made |
> | `metadata` | `json` | [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#metadata) |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `created_by` | `string` | The entity the contract edit was created by |
> | `updated_at` | `timestamp` | The timestamp (UTC) at which this row was exported |
> | `snapshot_id` | `string` | The snapshot ID for the row |

> [accordion] contracts\_amendments
>
> ### `contracts_amendments`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The ID of the contract amendment |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `snapshot_id` | `string` | The snapshot ID for the row |
> | `contract_id` | `string` | The contract ID of the amendment |
> | `effective_at` | `timestamp` | The timestamp (UTC) of when the contract amendment is effective starting at |
> | `metadata` | `json` | [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#metadata) |
> | `created_at` | `timestamp` | The timestamp (UTC) of when the contract amendment was created |
> | `created_by` | `string` | The entity the contract amendment was created by |
> | `updated_at` | `timestamp` | The timestamp (UTC) at which this row was exported |

### Contract pricing

Includes all information about pricing for a contract.

> [accordion] contracts\_rate\_cards
>
> ### `contracts_rate_cards`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The Metronome contract rate card ID |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `snapshot_id` | `string` | The ID of the snapshot this row was transferred during |
> | `credit_type_conversions` | `json` | The credit type conversions associated with the row |
> | `metadata` | `json` | [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#metadata) |
> | `aliases` | `json` | List of aliases for the rate card |
> | `fiat_credit_type_id` | `string` | The fiat credit type ID associated with the rate card |
> | `fiat_credit_type_name` | `string` | The name of the fiat credit type associated with the rate card |
> | `description` | `string` | The description of the rate card |
> | `name` | `string` | The name of the rate card |
> | `created_by` | `string` | The creator of the rate card |
> | `created_at` | `timestamp` | The timestamp (UTC) this row was created |
> | `updated_at` | `timestamp` | The timestamp (UTC) this row was last updated |
> | `archived_at` | `timestamp` | The timestamp (UTC) this row was archived if applicable |

> [accordion] contracts\_rate\_card\_entries
>
> ### `contracts_rate_card_entries`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The Metronome contract rate card entry ID |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `rate_card_id` | `string` | The Metronome rate card ID associated with this entry |
> | `product_id` | `string` | The product ID associated with this entry |
> | `version` | `integer` | The version of this rate card entry |
> | `entitled` | `boolean` | Whether or not the entry is entitled |
> | `rate` | `string` | The rate that applies to the entry |
> | `commit_rate` | `string` | The commit rate that applies to the entry (if applicable) |
> | `product_order` | `integer` | The product order associated with the entry |
> | `pricing_group_values` | `json` | The pricing group values that apply to the entry |
> | `snapshot_id` | `string` | The ID of the snapshot this row was transferred during |
> | `metadata` | `json` | [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference#metadata) |
> | `credit_type_id` | `string` | The credit type ID associated with the rate card |
> | `credit_type_name` | `string` | The name of the credit type associated with the rate card |
> | `billing_frequency` | `string` | The billing frequency associated with the entry. For subscriptions only. |
> | `starting_at` | `timestamp` | The timestamp (UTC) the rate card entry starts at (inclusive) |
> | `ending_before` | `timestamp` | The timestamp (UTC) the rate card entry ends at (exclusive) |
> | `updated_at` | `timestamp` | The timestamp (UTC) this row was last updated |

> [accordion] contracts\_product\_list\_item\_versions
>
> ### `contracts_product_list_item_versions`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The Metronome product list item version ID |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `snapshot_id` | `string` | The ID of the snapshot this row was transferred during |
> | `product_list_item_id` | `string` | The product list item ID associated with the row |
> | `type` | `string` | The type of the product list item version |
> | `version` | `integer` | The version of the product list item |
> | `name` | `string` | The name of the product list item version |
> | `is_refundable` | `boolean` | Whether or not the product list item version is refundable |
> | `billable_metric_id` | `string` | The billable metric ID associated with the product list item version |
> | `composite_product_ids` | `json` | The list of composite product IDs associated with the row |
> | `composite_scope` | `string` | The scope of the composite product, `CONTRACT` or `CUSTOMER` |
> | `tags` | `json` | The list of tags associated with the row |
> | `composite_tags` | `json` | The list of composite tags associated with the row |
> | `include_composite_spend` | `boolean` | Whether or not the composite product is allowed to include spend from other composite products |
> | `quantity_conversion` | `json` | The quantity conversion for the row |
> | `quantity_rounding` | `json` | The quantity rounding for the row |
> | `pricing_group_key` | `json` | The pricing group key for the row |
> | `presentation_group_key` | `json` | The presentation group key for the row |
> | `metadata` | `json` | [`Metadata`](https://docs.metronome.com/guides/reporting-insights/data-export/database-reference/#metadata) |
> | `starting_at` | `timestamp` | The timestamp (UTC) the version is active starting at (inclusive) |
> | `created_at` | `timestamp` | The timestamp (UTC) this row was created at |
> | `created_by` | `string` | The entity this row was created by |
> | `updated_at` | `timestamp` | The timestamp (UTC) this row was last updated |

## Packages

Includes information related to packages.

> [accordion] packages
>
> ### `packages`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | ID of the package |
> | `name` | `string` | Name of the package |
> | `rate_card_id` | `string` | The ID of the rate card used on the package |
> | `duration_unit` | `string` | The unit of the package duration. Available values are `DAYS`, `WEEKS`, `MONTHS`, `YEARS` |
> | `duration_value` | `integer` | The value of the package duration. `duration_unit` + `duration_value` represent the length of the package |
> | `multiplier_override_prioritization` | `string` | The prioritization for a multiplier override. There are two options:  <ul><li>Lowest multiplier (default): The lowest multiplier, aka the biggest discount, is used.</li><li>Explicit: The override with the lowest priority will be prioritized.</li></ul> |
> | `net_payment_terms_days` | `integer` | The amount of time a customer has to pay a contract. For example, “net 30" |
> | `usage_statement_schedule_frequency` | `string` | The usage statement generation frequency. For example, “monthly” or “quarterly”. |
> | `scheduled_charges_on_usage_invoices` | `string` | Valid values are `ALL` if scheduled invoices will be combined with usage invoices on the same date, otherwise null. |
> | `billing_provider` | `string` | The billing provider used on a contract created from the package. |
> | `delivery_method` | `string` | The delivery method used on a contract created from the package. |
> | `aliases` | `json` | List of scheduled aliases for the package |
> | `created_at` | `timestamp` | The timestamp (UTC) of when the package was created |
> | `created_by` | `string` | The entity the package was created by |
> | `archived_at` | `timestamp` | The timestamp (UTC) of when the package was archived |
> | `updated_at` | `timestamp` | The timestamp (UTC) at which this row was exported |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `snapshot_id` | `string` | The snapshot ID for the contract row |
> | `metadata` | [`Metadata`](#metadata) | JSON encoded object |

## Alerts

Includes alerts and the history of customer alerts triggered.

> [accordion] alert
>
> ### `alert`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The ID of the alert |
> | `name` | `string` | The name of the alert |
> | `alert_type` | `string` | The type of alert |
> | `threshold` | `decimal` | The threshold to trigger the alert |
> | `webhooks_enabled` | `boolean` | Indicates if the alert is configured for webhooks |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `created_at` | `timestamp` | The timestamp (UTC) of when the alert was created |
> | `disabled_at` | `timestamp` | The timestamp (UTC) of when the alert was disabled |
> | `updated_at` | `timestamp` | The timestamp (UTC) of when the alert was last updated |
> | `archived_at` | `timestamp` | The timestamp (UTC) of when the alert was archived |
> | `group_values` | `json` | The group value filters associated with the alert. Only present for `spend_threshold_reached` alerts. |
> | `seat_filter` | `json` | The seat filter associated with the alert. Only present for `low_remaining_seat_balance_reached` alerts. |
> | `customer_id` | `string` | The customer ID associated with the alert. If null, the configured alert applies to all customers. |

> [accordion] customer\_alert\_history
>
> ### `customer_alert_history`
>
> | Column | Type | Description |
> | - | - | - |
> | `id` | `string` | The Metronome ID of the customer alert history |
> | `environment_type` | `string` | The Metronome environment, `SANDBOX` or `PRODUCTION` |
> | `customer_id` | `string` | The name of the customer associated with the alert history |
> | `alert_id` | `string` | The alert ID associated with the row |
> | `alert_status` | `string` | The alert status associated with the row |
> | `additional_data` | `json` | Additional data about the alert |
> | `created_at` | `timestamp` | Timestamp (UTC) when the alert was evaluated and the status changed |

## Metadata

Many tables in the data export include a `metadata` column. Clients using Metronome have a variety of external systems and require different metadata to be stored. This metadata is client-specific and is stored as a JSON object in the `metadata` column of the table.

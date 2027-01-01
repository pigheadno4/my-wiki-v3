<!-- Source URL: https://docs.metronome.com/guides/pricing-packaging/billing-model-guides/bill-parent-for-child-usage.md -->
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

# Bill one customer for usage from many sub-accounts

> Attribute usage from child accounts, workspaces, or sub-organizations to one parent customer with ingest aliases, rate it at the parent's rates, and break it down by child.

When one parent account pays for usage that many child accounts generate, attach each child's identifier to the parent customer as an ingest alias. Metronome attributes every event sent with a child's identifier to the parent, rates it on the parent's contract, and bills it on the parent's invoice. A property on each event keeps the usage broken down by child.

This pattern needs one Metronome customer and one contract. Adding a child or moving a child to a different parent is a customer update. The contract doesn't change.

## Choose between ingest aliases and account hierarchies

Metronome has two ways to model parent-child relationships.

| | Ingest aliases (this guide) | [Account hierarchies](https://docs.metronome.com/guides/pricing-packaging/billing-model-guides/model-hierarchical-customer-relationships.md) |
| - | - | - |
| What a child is | An ingest alias on the parent customer | A separate Metronome customer with its own contract |
| Rates | The parent's contract rates apply to all child usage | Each child's contract sets its own rates |
| Invoices | One invoice for the parent, with line items per child | Separate invoices, or child usage consolidated onto the parent's invoice |
| Commits and credits | The parent's commits and credits apply to all child usage | The parent shares commits with all children or selected children |
| Adding or moving a child | Update ingest aliases | Create or edit contracts |

Use ingest aliases when children share the parent's pricing and the parent pays. Use account hierarchies when children need their own contracts, pricing, or invoices.

## How it works

Three pieces work together:

* **Ingest aliases** map each child's identifier to the parent customer. An event whose `customer_id` matches an alias counts toward the parent.
* **An event property**, such as `child_id`, records which child generated the usage.
* **A group key** on the billable metric and a **presentation group key** on the product split the parent's invoice into line items per child.

> [!NOTE]
>
> The requests and responses in this guide are illustrative. IDs such as `cus_example` are placeholders. Metronome IDs are UUIDs. Amounts are in USD cents.

## Set up the metric and product for per-child breakdowns

Add the child property as a group key when you create the billable metric. Group keys can't be changed after a metric is created, and a new billable metric doesn't apply to usage sent before it existed. Create the metric before you send usage.

[Create a billable metric](https://docs.metronome.com/api-reference/billable-metrics/create-a-billable-metric.md) that sums `api_calls` and groups by `child_id`:

```bash theme={null}
curl https://api.metronome.com/v1/billable-metrics/create \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "API calls",
    "event_type_filter": {
      "in_values": ["api_call"]
    },
    "property_filters": [
      { "name": "api_calls", "exists": true },
      { "name": "child_id", "exists": true }
    ],
    "aggregation_type": "SUM",
    "aggregation_key": "api_calls",
    "group_keys": [["child_id"]]
  }'
```

[Create a product](https://docs.metronome.com/api-reference/products/create-a-product.md) that uses the metric and sets `child_id` as its presentation group key:

```bash theme={null}
curl https://api.metronome.com/v1/contract-pricing/products/create \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "API calls",
    "type": "USAGE",
    "billable_metric_id": "bm_example",
    "presentation_group_key": ["child_id"]
  }'
```

Add a rate for the product to the parent's rate card as usual. See [Group keys](https://docs.metronome.com/guides/implement-metronome/core-concepts/create-products-contracts.md#group-keys%E2%80%8B) for how presentation and pricing group keys combine.

## Attach the children to the parent

Call [Create or update customer ingest aliases](https://docs.metronome.com/api-reference/customers/create-or-update-customer-ingest-aliases.md) (`POST /v1/customers/{customer_id}/setIngestAliases`) on the parent customer with each child's identifier:

```bash theme={null}
curl https://api.metronome.com/v1/customers/cus_example/setIngestAliases \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "ingest_aliases": ["org_parent", "org_alpha", "org_beta"]
  }'
```

This call replaces the customer's full set of ingest aliases. Send every alias the customer needs to keep, not only the new ones. A customer can have up to 2,000 aliases.

## Send usage for each child

Send events to [Ingest events](https://docs.metronome.com/api-reference/usage/ingest-events.md) (`POST /v1/ingest`) with the child's identifier as `customer_id` and as the `child_id` property:

```bash theme={null}
curl https://api.metronome.com/v1/ingest \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '[
    {
      "transaction_id": "2027-01-15T00:00:00Z_org_alpha",
      "customer_id": "org_alpha",
      "event_type": "api_call",
      "timestamp": "2027-01-15T00:00:00Z",
      "properties": {
        "child_id": "org_alpha",
        "api_calls": 600
      }
    },
    {
      "transaction_id": "2027-01-15T00:00:00Z_org_beta",
      "customer_id": "org_beta",
      "event_type": "api_call",
      "timestamp": "2027-01-15T00:00:00Z",
      "properties": {
        "child_id": "org_beta",
        "api_calls": 400
      }
    }
  ]'
```

Both events count toward the parent customer `cus_example` because their `customer_id` values are aliases on that customer.

If you send usage for a child before you add its alias, Metronome associates that usage with the parent after you add the alias. See [Understand ingest aliases](https://docs.metronome.com/guides/customers-billing/manage-customers/provision-a-customer.md#understand-ingest-aliases).

## Check the parent's invoice

The parent's contract rates apply to all child usage. With a flat rate of \$0.01 per API call, the two events above add \$10.00 to the parent's draft invoice, split into one line item per child.

[List invoices](https://docs.metronome.com/api-reference/invoices/list-invoices.md) for the parent with `status=DRAFT`:

```bash theme={null}
curl "https://api.metronome.com/v1/customers/cus_example/invoices?status=DRAFT" \
  -H "Authorization: Bearer <TOKEN>"
```

Each usage line item carries the child in `presentation_group_values`:

```json theme={null}
{
  "data": [
    {
      "id": "inv_example",
      "customer_id": "cus_example",
      "status": "DRAFT",
      "total": 1000,
      "line_items": [
        {
          "type": "usage",
          "name": "API calls",
          "product_id": "prod_example",
          "presentation_group_values": { "child_id": "org_alpha" },
          "quantity": 600,
          "unit_price": 1,
          "total": 600
        },
        {
          "type": "usage",
          "name": "API calls",
          "product_id": "prod_example",
          "presentation_group_values": { "child_id": "org_beta" },
          "quantity": 400,
          "unit_price": 1,
          "total": 400
        }
      ]
    }
  ]
}
```

The line item totals add up to the invoice total, so every child event is billed to the parent.

If the product has a [tiered rate](https://docs.metronome.com/guides/implement-metronome/core-concepts/create-manage-rate-cards.md#tiered-pricing%E2%80%8B), Metronome applies the tiers separately for each presentation group value. Each child moves through the tiers on its own usage.

## Move a child to a different parent

An ingest alias belongs to one customer at a time. To move a child, remove its alias from the current parent, then add it to the new parent:

1. Call `setIngestAliases` on the current parent with its alias list, leaving out the child.
2. Call `setIngestAliases` on the new parent with its alias list, including the child.

Adding an alias that still belongs to another customer returns `409 Conflict`.

Moving an alias associates all of the usage sent with that alias with the new parent, not only usage sent after the move. Metronome rates that usage on the new parent's contract. Neither contract needs an edit. [Finalized invoices](https://docs.metronome.com/guides/implement-metronome/core-concepts/how-invoicing-works.md#finalized-invoices%E2%80%8B) don't change.

## See also

* [Provision a customer](https://docs.metronome.com/guides/customers-billing/manage-customers/provision-a-customer.md)
* [Model hierarchical customer relationships](https://docs.metronome.com/guides/pricing-packaging/billing-model-guides/model-hierarchical-customer-relationships.md)
* [Send usage events](https://docs.metronome.com/guides/events/send-usage-events.md)

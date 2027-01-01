<!-- Source URL: https://docs.metronome.com/guides/pricing-packaging/make-pricing-changes/make-a-pricing-change.md -->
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

# Launch new pricing​

> Schedule new products and list price changes for all customers on a rate card, for specific cohorts, or for individual customers, without recreating contracts.

In traditional billing systems, preparing for a new product or pricing launch can require significant cross-functional coordination and months of work to ensure the change takes place at the right moment for the right customers.

Metronome’s unique model streamlines this process by allowing you to schedule changes for a specified time period, with the ability to flexibly introduce new pricing across all customers, specific cohorts, or to individual customers, depending on your needs.

## Make a pricing change for all customers

Use the rate card to easily introduce new products or schedule rate changes for all customers.

### Schedule a rate change

To introduce a new product or schedule a rate change for all customers through the API, make a POST request to `/contract-pricing/rate-cards/addRates`. This is the same endpoint used to create new rates.

Imagine you are launching a new product to all customers, and you know that you will need to increase prices after a year. The example below showcases how you can use Metronome to easily add a new product and schedule a pricing change in a year, in a single API call. This allows you to make pricing changes across all your customers in advance, so your teams can focus on your customers rather than on billing.

```bash theme={null}
curl https://api.metronome.com/v1/contract-pricing/rate-cards/addRates \  
-H "Authorization: Bearer <TOKEN>" \  
-H "Content-Type: application/json" \  
-d '{  
"rate_card_id": "d7abd0cd-4ae9-4db7-8676-e986a4ebd8dc",  
"rates": [  
  {  
    "product_id": "13117714-3f05-48e5-a6e9-a66093f13b4d",  
    "starting_at": "2024-01-01T00:00:00.000Z",  
    "entitled": true,  
    "rate_type": "FLAT",  
    "price": 100,  
    "pricing_group_values": {  
      "region": "us-west-2",  
      "cloud": "aws"  
    }  
  },  
  {  
    "product_id": "13117714-3f05-48e5-a6e9-a66093f13b4d",  
    "starting_at": "2024-01-01T00:00:00.000Z",  
    "entitled": true,  
    "rate_type": "FLAT",  
    "price": 120,  
    "pricing_group_values": {  
      "region": "us-east-2",  
      "cloud": "aws"  
    }  
  }  
]  
}'
      
```

### Change list prices for every customer on a rate card

To change the list price of a product for every customer on a rate card, add a rate for the same product with a future `starting_at`. From that time, the new rate applies to every contract that uses the rate card.

A list price change made this way has these properties:

* **No contract changes.** You don't recreate or edit contracts, and you don't create a new version of the rate card. The rate card keeps one schedule of rates over time.
* **No new invoices.** Adding a rate updates the rate card. It doesn't create an invoice.
* **Contract overrides stay in place.** An overwrite override keeps its fixed price. A multiplier override keeps its multiplier and applies it to the new list price. See [Override types](https://docs.metronome.com/guides/pricing-packaging/make-pricing-changes/edit-or-override-a-contract.md#override-types%E2%80%8B).

> [!NOTE]
>
> The requests and responses in this example are illustrative. IDs such as `rc_example` are placeholders. Metronome IDs are UUIDs. Prices are in USD cents.

In this example, a rate card has two products. Compute lists at \$1.00 and Storage lists at \$0.50. One contract on the rate card has an overwrite override that sets Compute to \$0.75, and a multiplier override of `0.8` on Storage.

Call [Add rates](https://docs.metronome.com/api-reference/rate-cards/add-rates.md) (`POST /v1/contract-pricing/rate-cards/addRates`) to raise Compute to \$1.50 and Storage to \$0.80 from February 1, 2027:

```bash theme={null}
curl https://api.metronome.com/v1/contract-pricing/rate-cards/addRates \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "rate_card_id": "rc_example",
    "rates": [
      {
        "product_id": "prod_compute_example",
        "starting_at": "2027-02-01T00:00:00.000Z",
        "entitled": true,
        "rate_type": "FLAT",
        "price": 150
      },
      {
        "product_id": "prod_storage_example",
        "starting_at": "2027-02-01T00:00:00.000Z",
        "entitled": true,
        "rate_type": "FLAT",
        "price": 80
      }
    ]
  }'
```

The response contains the ID of the rate card:

```json theme={null}
{
  "data": {
    "id": "rc_example"
  }
}
```

If the product uses [dimensional pricing](https://docs.metronome.com/guides/implement-metronome/core-concepts/create-manage-rate-cards.md#dimensional-pricing%E2%80%8B), include the same `pricing_group_values` as the rate you're replacing.

To confirm what a customer pays after the change, call [Get the rate schedule for a contract](https://docs.metronome.com/api-reference/contracts/get-the-rate-schedule-for-a-contract.md) (`POST /v1/contracts/getContractRateSchedule`) with `at` set to a time on or after the new `starting_at`. This endpoint combines the rate card, including scheduled changes, with the overrides on the contract:

```bash theme={null}
curl https://api.metronome.com/v1/contracts/getContractRateSchedule \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "cus_example",
    "contract_id": "ctr_example",
    "at": "2027-02-01T00:00:00.000Z"
  }'
```

For the contract with the two overrides, `list_rate` shows the new list prices and `override_rate` shows the price the customer pays:

```json theme={null}
{
  "data": [
    {
      "rate_card_id": "rc_example",
      "product_id": "prod_compute_example",
      "product_name": "Compute",
      "product_tags": [],
      "product_custom_fields": {},
      "starting_at": "2027-02-01T00:00:00.000Z",
      "entitled": true,
      "list_rate": { "rate_type": "FLAT", "price": 150 },
      "override_rate": { "rate_type": "FLAT", "price": 75 }
    },
    {
      "rate_card_id": "rc_example",
      "product_id": "prod_storage_example",
      "product_name": "Storage",
      "product_tags": [],
      "product_custom_fields": {},
      "starting_at": "2027-02-01T00:00:00.000Z",
      "entitled": true,
      "list_rate": { "rate_type": "FLAT", "price": 80 },
      "override_rate": { "rate_type": "FLAT", "price": 64 }
    }
  ],
  "next_page": null
}
```

| Product | List price before | List price after | Override | Customer pays after |
| - | - | - | - | - |
| Compute | \$1.00 | \$1.50 | Overwrite to \$0.75 | \$0.75 |
| Storage | \$0.50 | \$0.80 | Multiplier of `0.8` | \$0.64 |

Contracts on the rate card without overrides pay the new list prices from February 1, 2027.

## Make a pricing change for specific cohorts

Use [packages](https://docs.metronome.com/guides/get-started/core-concepts/packages-overview.md) to easily introduce new pricing to specific cohorts of new customers. This is especially useful in scenarios where you are rolling out consistently defined pricing packages for new customers and want existing customers to maintain grandfathered prices.

### Grandfather in existing customers

Imagine that instead of launching to all customers, you want to launch your new product for new customers only. Legacy customers can opt in to the new product as needed. To do this, you can add the new product to the rate card but default the entitlement to `false`.

```bash theme={null}
curl https://api.metronome.com/v1/contract-pricing/rate-cards/addRates \  
-H "Authorization: Bearer <TOKEN>" \  
-H "Content-Type: application/json" \  
-d '{  
"rate_card_id": "d7abd0cd-4ae9-4db7-8676-e986a4ebd8dc",
"rates": [
  {
    "product_id": "13117714-3f05-48e5-a6e9-a66093f13b4d",
    "starting_at": "2024-01-01T00:00:00.000Z",
    "entitled": false,
    "rate_type": "FLAT",
    "price": 100,
    "pricing_group_values": {
      "region": "us-west-2",
      "cloud": "aws"
    }
  }
]
}'
      
```

Create a package with the default rates for new customers with the new product entitled:

```bash theme={null}
curl <https://api.metronome.com/v1/packages/create> \
-H "Authorization: Bearer <TOKEN>" \
-H "Content-Type: application/json" \
-d '{
	"name": "2024 Compute Pricing",
	"rate_card_id": "d7abd0cd-4ae9-4db7-8676-e986a4ebd8dc",
	"aliases": [{
	  "name": "New Customer Pricing",
	  "starting_at": "2024-01-01T00:00:00.000Z"
	}],
	"net_payment_terms_days": 15,
	"duration": {
	  "value": 12,
	  "unit": "MONTHS"
	},
	"overrides": [{
	  "starting_offset": {
		"value": 0,
		"unit": "MONTHS"
		},
	  "override_specifiers": [{
		"product_id": "13117714-3f05-48e5-a6e9-a66093f13b4d",
		"pricing_group_values": {
		  "region": "us-west-2",
		  "cloud": "aws"
		}
	  }],
	  "entitled": true
	}]
}'
```

Provision your customers with the '/contracts/create' endpoint:

```bash theme={null}
curl https://api.metronome.com/v1/contracts/create \  
  -H "Authorization: Bearer <TOKEN>" \  
  -H "Content-Type: application/json" \  
  -d '{  
    "customer_id": "aa58107d-162f-407e-9f09-940f16adbb1c",  
    "starting_at": "2025-10-01T00:00:00.000Z",
    "package_alias": "New Customer Pricing"
   }'
```

New customers will be provisioned with the new product while existing customers see no change to their contracted pricing.

> [!NOTE]
>
> **INFO**
>
> Package rates are applied on top of rate card changes. Customers provisioned on a package with a rate card will still inherit most pricing changes made to the rate card. This enables flexibility in being able to launch pricing changes both at the rate card level for all customers, and at the package level for specific cohorts. The only exception is if the package contains an overwrite override, in which case [standard override rules](https://docs.metronome.com/guides/pricing-packaging/make-pricing-changes/edit-or-override-a-contract.md#override-types​) apply.

### Make pricing changes easy with package aliases

Use package aliases to future-proof pricing changes without updating your provisioning infrastructure. For example, imagine you want to update the price of your new compute product in a year and want to continue grandfathering existing clients to their original price.

To do this, you can create a new package with the same alias:

```bash theme={null}
curl <https://api.metronome.com/v1/packages/create> \\
-H "Authorization: Bearer <TOKEN>" \\
-H "Content-Type: application/json" \\
-d '{
	"name": "2025 Compute Pricing",
	"rate_card_id": "d7abd0cd-4ae9-4db7-8676-e986a4ebd8dc",
	"aliases": [
	  {
	  "name": "New Customer Pricing",
	  "starting_at": "2025-01-01T00:00:00.000Z"
	  }
	],
	"net_payment_terms_days": 15,
	"duration": {
	  "value": 12,
	  "unit": "MONTHS"
	 },
	"overrides": [
	{
	  "starting_offset": {
	    "value": 0,
		"unit": "MONTHS"
	  },
	  "override_specifiers": [
	  {
		"product_id": "13117714-3f05-48e5-a6e9-a66093f13b4d",
		"pricing_group_values": {
		  "region": "us-west-2",
		  "cloud": "aws"
		}
	  }
	  ],
	  "type": "OVERWRITE",
	  "overwrite_rate": {
		"rate_type": "FLAT",
		"price": 120
	  }
	}
  ]
}'

```

The “New Customer Pricing” package now points to the newly created package with an increase in price from \$1 → \$1.20. The original package will automatically show an alias schedule of “New Customer Pricing” from Jan. 1, 2024 - Jan 1, 2025. New customers will automatically be provisioned on the updated package starting on Jan. 1, 2025 without any need to change the above provisioning flow, since Metronome manages the transition of aliases across packages.

## Make a pricing change for individual customers

If any of your grandfathered customers want to migrate to the new package, you can either end their contract and re-provision their contract with the new pricing, or edit the contract directly to make changes scoped individually. In many cases, individual customers may negotiate specific pricing changes that you will want to reflect separately from your standard rate card or package. Metronome’s contract flexibility allows you to introduce custom overrides to contracts to enable individually-scoped changes. See the following page on [contract editing](https://docs.metronome.com/guides/pricing-packaging/make-pricing-changes/edit-or-override-a-contract.md) for more details.

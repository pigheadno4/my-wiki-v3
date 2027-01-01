<!-- Source URL: https://docs.metronome.com/guides/customers-billing/manage-customers/schedule-billing-provider-change.md -->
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

# Schedule a billing provider change

> Switch billing providers on an existing contract without creating a new one.

Schedule the addition, removal, correction, or switching of a billing provider on a contract. A contract stores a **billing provider configuration schedule** — an ordered list of segments each with an `effective_at` timestamp aligned to a billing period boundary or, for `TODAY`, to the start of the current day in UTC. A segment never starts before the contract does: if that time is before the contract start, the segment starts at the contract start. The active configuration for a given invoice is the segment with the latest `effective_at` date before the service period end date or `issued_at` date if there is no service period end date. An invoice dated before the contract starts uses the configuration in effect at the contract start.

## Supported transitions

| From → To | Current period | Next period | Today |
| :- | :-: | :-: | :-: |
| null → Stripe | ✅ | ✅ | ✅ |
| Stripe → Stripe | ✅ | ✅ | ✅ |
| Stripe → NetSuite | ✅ | ✅ | ❌ |
| Stripe → null | ✅ | ✅ | ✅ |
| NetSuite → Stripe | ✅ | ✅ | ❌ |
| NetSuite → null | ✅ | ✅ | ❌ |
| Stripe → Marketplace (AWS / Azure / GCP) | ❌ | ✅ | ❌ |
| Marketplace → Stripe | ❌ | ✅ | ❌ |
| Marketplace → Marketplace | ❌ | ✅ | ❌ |
| NetSuite → Marketplace | ❌ | ✅ | ❌ |
| Marketplace → NetSuite | ❌ | ✅ | ❌ |
| Marketplace → null | ❌ | ✅ | ❌ |

## Schedule a change

Use the `add_billing_provider_configuration_update` field on `POST v2/contracts/edit`. The `effective_at` controls when the new configuration takes effect: `START_OF_CURRENT_PERIOD`, `START_OF_NEXT_PERIOD`, or `TODAY`.

**Example: Correct a Stripe misconfiguration, effective immediately**

Switch from one Stripe configuration to another at the start of the current period. The current draft invoice and any finalized invoices from the current period, that were not previously sent to a downstream provider, will be routed based on the new configuration. All invoices are guaranteed to be sent exactly once.

```bash theme={null}
curl https://api.metronome.com/v2/contracts/edit \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "8cecbf69-960f-4f66-9575-edebb7d95e88",
    "contract_id": "6058587f-763c-400f-a822-3edb3eb2b86b",
    "add_billing_provider_configuration_update": {
      "billing_provider_configuration": {
        "billing_provider_configuration_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890"
      },
      "schedule": {
        "effective_at": "START_OF_CURRENT_PERIOD"
      }
    }
  }'
```

**Example: Switch to a different Stripe configuration, effective today**

`TODAY` takes effect at the start of the current day in UTC, or at the contract start if that's later. A usage invoice will inherit the new configuration if its service period ends after that time. A scheduled invoice will inherit the new configuration if it was finalized after that time and was not previously sent to Stripe.

```bash theme={null}
curl https://api.metronome.com/v2/contracts/edit \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "8cecbf69-960f-4f66-9575-edebb7d95e88",
    "contract_id": "6058587f-763c-400f-a822-3edb3eb2b86b",
    "add_billing_provider_configuration_update": {
      "billing_provider_configuration": {
        "billing_provider_configuration_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890"
      },
      "schedule": {
        "effective_at": "TODAY"
      }
    }
  }'
```

**Example: Transition from Stripe to AWS Marketplace, effective next period**

All invoices from the current billing period are routed based on the existing Stripe configuration. The marketplace configuration takes effect at the start of the next period.

```bash theme={null}
curl https://api.metronome.com/v2/contracts/edit \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "8cecbf69-960f-4f66-9575-edebb7d95e88",
    "contract_id": "6058587f-763c-400f-a822-3edb3eb2b86b",
    "add_billing_provider_configuration_update": {
      "billing_provider_configuration": {
        "billing_provider_configuration_id": "b2c3d4e5-f6a7-8901-bcde-f12345678901"
      },
      "schedule": {
        "effective_at": "START_OF_NEXT_PERIOD"
      }
    }
  }'
```

**Example: Transition from Stripe to no billing provider, effective current period**

All invoices that have previously been sent to Stripe remain unchanged. All new finalized invoices will **not** be sent to Stripe.

```bash theme={null}
curl https://api.metronome.com/v2/contracts/edit \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "8cecbf69-960f-4f66-9575-edebb7d95e88",
    "contract_id": "6058587f-763c-400f-a822-3edb3eb2b86b",
    "add_billing_provider_configuration_update": {
      "billing_provider_configuration": {
        "billing_provider_configuration_id": null
      },
      "schedule": {
        "effective_at": "START_OF_CURRENT_PERIOD"
      }
    }
  }'
```

## View the billing provider configuration schedule

Fetch a contract using `POST v2/contracts/get` to view the full schedule. The `customer_billing_provider_configuration` field returns the currently-active configuration unchanged, or the configuration the contract starts with if it hasn't started yet. The `billing_provider_configuration_schedule` field returns an ordered list of all past, current, and future segments.

```json theme={null}
{
  "data": {
    "id": "6058587f-763c-400f-a822-3edb3eb2b86b",
    "customer_id": "8cecbf69-960f-4f66-9575-edebb7d95e88",
    "customer_billing_provider_configuration": {
      "id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
      "billing_provider": "stripe",
      "delivery_method": "direct_to_billing_provider"
    },
    "billing_provider_configuration_schedule": [
      {
        "billing_provider_configuration": {
          "id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
          "billing_provider": "stripe",
          "delivery_method": "direct_to_billing_provider"
        },
        "effective_at": "2025-01-01T00:00:00.000Z",
        "effective_until": "2025-06-01T00:00:00.000Z"
      },
      {
        "billing_provider_configuration": {
          "id": "b2c3d4e5-f6a7-8901-bcde-f12345678901",
          "billing_provider": "aws_marketplace",
          "delivery_method": "direct_to_billing_provider"
        },
        "effective_at": "2025-06-01T00:00:00.000Z",
        "effective_until": null
      }
    ]
  }
}
```

## Constraints and considerations

> [!NOTE]
>
> **Changes align to billing period boundaries.** `START_OF_CURRENT_PERIOD` resolves to the start of the current usage invoice service period. `START_OF_NEXT_PERIOD` resolves to the start of the following service period. `TODAY` is the exception: it resolves to the start of the current day in UTC, and is only supported when the current and new billing providers are each Stripe or null. Each of these resolves to the contract start if that's later, so a change made before the contract starts replaces the configuration the contract starts with. Each invoice maps to exactly one billing provider configuration, based on the end of its service period (exclusive), or on its issue date when it has no service period.

> [!NOTE]
>
> **Marketplace transitions require `START_OF_NEXT_PERIOD`.** Marketplace billing is metered from the start of a period, so mid-period transitions are not supported. When transitioning to a marketplace, the current period completes fully on the existing configuration. When transitioning away, the marketplace continues to bill through the end of the current period.

> [!NOTE]
>
> **Threshold billing must be disabled before switching to a marketplace provider.** If a contract has an active threshold billing configuration, it must be removed before scheduling a transition to any marketplace provider.

> [!NOTE]
>
> **`customer_billing_provider_configuration` is unchanged and backward compatible.** The existing field on `contracts/get` and `contracts/list` responses continues to return the currently-active configuration. No changes are required to existing integrations that read this field.

> [!NOTE]
>
> **A maximum of 10 schedule segments per contract.** If you need additional capacity on a specific contract, contact your account team.

> [!NOTE]
>
> **To cancel a scheduled future change**, schedule a new segment covering the same period. The latest segment takes precedence.

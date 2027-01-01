<!-- Source URL: https://docs.metronome.com/guides/pricing-packaging/apply-credits-and-commits/manual-payment-gated-commits/metronome-api.md -->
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

# Create payment-gated commits with the Metronome API

If you have your own purchase interface, or you already create payment-gated commits with the Metronome API, you can continue to use this integration path. To build a new on-session credit purchase flow, use [Checkout](https://docs.stripe.com/payments/checkout/metronome-credit-purchases) instead.

When a payment-gated commit is created, Metronome facilitates the following:

1. Metronome immediately triggers a payment attempt based on the invoice amount of the commit.
2. If the payment succeeds, Metronome releases the commit and the customer is granted access to the associated balance.
3. If the payment fails, Metronome voids the resource and sends a webhook notification.
4. If further action is required (e.g. for 2F authentication), Metronome sends a webhook notification.

> [!NOTE]
>
> **IMMEDIATELY**
>
> Metronome initiates payment with your configured billing provider and monitors for completion. In most success cases, payment is completed and credits are released within seconds, but actual timing depends on the payment provider, payment method, and potential authentication challenges.

## Before you begin

* If you use Stripe as the payment provider, make sure the customer has a default payment method in Stripe. Otherwise, the payment fails and Metronome does not create the commit.
* If you use an external payment provider, make sure that system stores all the information it needs to take the payment.
* If you set `tax_type` to `STRIPE`, also:
  * Store a valid address for the customer in Stripe. Stripe Tax needs the address to calculate tax.
  * **Map the Metronome commit product to the associated Stripe product.** Without this mapping, the payment attempt fails. To configure this mapping, create a `stripe_product_id` custom field on the Metronome product entity, set its value to the corresponding Stripe Product ID, and add a Stripe integration mapping rule from `stripe_product_id` to `invoiceitem.price`. See [Assign line items to Stripe products](https://docs.metronome.com/integrations/invoice-integrations/stripe.md#create-optional-entity-mapping-rules) in the Stripe invoicing guide for step-by-step instructions.

## Add a payment-gated commit to an existing contract

Payment gated commits can only be added to existing contracts. You can create a payment-gated commit by [editing the user's contract](https://docs.metronome.com/api-reference/contracts/edit-a-contract.md). Make sure the contract has a valid billing configuration.

Each payment-gated commit must meet these limits:

* The invoice schedule must have exactly one item.
* The item's amount must be more than 0 and at least the Stripe minimum charge for the currency (for example, 0.50 USD).
* By default, each customer can have at most 5 payment-gated commits waiting for payment, across all contracts. More requests fail with `Too many pending payments.`

> [!NOTE]
>
> **SET TIMESTAMP TO NOW**
>
> Given payment is attempted immediately, you must set the `invoice_schedule.schedule_items.timestamp` to the time of or before the request.

See below for an example API call:

```json theme={null}
{
    "customer_id": "8cecbf69-960f-4f66-9575-edebb7d95e88",
    "contract_id": "d7abd0cd-4ae9-4db7-8676-e986a4ebd8dc",
    "add_commits": [
        {
            "product_id": "d6be3bf4-1669-40c9-a8b1-388bb167ab16",
            "type": "prepaid",
            "invoice_schedule": {
                "schedule_items": [
                    {
                        "timestamp": "2025-04-01T00:00:00.000Z",
                        "amount": 2000
                    }
                ]
            },
            "access_schedule": {
                "schedule_items": [
                    {
                        "amount": 2000,
                        "starting_at": "2025-04-01T00:00:00.000Z",
                        "ending_before": "2026-04-01T00:00:00.000Z"
                    }
                ]
            },
            "payment_gate_config": {
                "payment_gate_type": "STRIPE",
                "tax_type": "STRIPE"
            },
            "priority": 100
        }
    ]
}
```

## Manage notifications

Two types of webhook notifications are emitted when creating a payment-gated commit:

* `payment_gate.payment_status` after payment has been attempted. The status of that payment, `paid` or `failed` , is denoted in the `payment_status` field.
* `payment_gate.payment_pending_action_required` if intervention is required to process payment.

See our full set of our webhook notifications [here](https://docs.metronome.com/guides/platform-configuration/webhooks/webhook-types.md#payment-gating-notifications).

## Handle failed payments

If payment fails, the associated invoice in Metronome and Stripe is voided and no commit is created. To retry the payment, send a new API request with the relevant commit information.

> [!NOTE]
>
> **NO AUTOMATIC RETRIES**
>
> Metronome does not automatically retry failed payments (as any automatic
> retries would likely fail, too).

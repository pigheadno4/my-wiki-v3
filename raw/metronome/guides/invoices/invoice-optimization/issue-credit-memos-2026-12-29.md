<!-- Source URL: https://docs.metronome.com/guides/invoices/invoice-optimization/issue-credit-memos.md -->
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

# Issue credit memos

> Correct usage or pricing in an open or closed billing period: re-rate a draft invoice, void and regenerate a finalized invoice, or credit the customer.

This use case describes how to issue customer credit memos for future and historical billings.

Metronome focuses on the complexities of usage-based rating at scale, in real time. For most Metronome clients, accounts receivable (A/R) functions are handled upstream or downstream from Metronome in an Enterprise Resource Platform (ERP) or Customer Relationship Management (CRM) application. While Metronome provides an invoice that represents the charges and commitment draw-downs related to usage, there's no corresponding credit memo entity that you'd typically see in an ERP. That said, there are a variety of ways to handle adjusting a customer's A/R using Metronome.

This doc explores some scenarios that explain how to adjust a customer's A/R in Metronome or in your A/R system.

## Correct usage or pricing in an open or closed billing period

How you correct a charge depends on what's wrong and on the status of the invoice for that period. The invoice for an open billing period is in `DRAFT`. After the period closes, the invoice stays in `DRAFT` through the [grace period](https://docs.metronome.com/guides/implement-metronome/core-concepts/how-invoicing-works.md#grace-period%E2%80%8B), then becomes `FINALIZED`. Check the invoice `status` before you choose a correction.

| What's wrong | Invoice status | What to do | API calls |
| - | - | - | - |
| Pricing or contract terms | `DRAFT` | Edit the contract and backdate the change to when it should have started. Metronome re-rates the draft invoice in place. | [`POST /v2/contracts/edit`](https://docs.metronome.com/api-reference/contracts/edit-a-contract) |
| Pricing or contract terms | `FINALIZED` | Edit the contract, then void and regenerate the invoice. Or leave the invoice as it is and issue a credit note for the difference in your invoicing system. | [`POST /v2/contracts/edit`](https://docs.metronome.com/api-reference/contracts/edit-a-contract), [`POST /v1/invoices/void`](https://docs.metronome.com/api-reference/invoices/void-an-invoice), [`POST /v1/invoices/regenerate`](https://docs.metronome.com/api-reference/invoices/regenerate-an-invoice) |
| Usage quantity | `DRAFT` | Send an event with a negative value to cancel the incorrect usage, then send the correct usage. | [`POST /v1/ingest`](https://docs.metronome.com/api-reference/usage/ingest-events) |
| Usage quantity | `FINALIZED` | For usage in the last 34 days, send correcting events, then void and regenerate the invoice. See [Credit and re-bill](#example-credit-and-re-bill). For older usage, grant a credit toward future billing or issue a credit note in your invoicing system. | [`POST /v1/ingest`](https://docs.metronome.com/api-reference/usage/ingest-events), [`POST /v1/invoices/void`](https://docs.metronome.com/api-reference/invoices/void-an-invoice), [`POST /v1/invoices/regenerate`](https://docs.metronome.com/api-reference/invoices/regenerate-an-invoice) |

The sections below this one cover the usage and credit options in detail. The examples in this section cover pricing corrections.

> [!NOTE]
>
> The requests and responses in this section are illustrative. IDs such as `cus_example` are placeholders. Metronome IDs are UUIDs. Prices are in USD cents.

### Re-rate a draft invoice

A customer's January 2027 usage of one unit is rated at \$0.70, but their contract should price the product at \$1.40 from January 1. The January invoice is still a draft.

[Edit the contract](https://docs.metronome.com/api-reference/contracts/edit-a-contract.md) to add an overwrite override that starts on January 1:

```bash theme={null}
curl https://api.metronome.com/v2/contracts/edit \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "cus_example",
    "contract_id": "ctr_example",
    "add_overrides": [
      {
        "starting_at": "2027-01-01T00:00:00.000Z",
        "type": "OVERWRITE",
        "product_id": "prod_example",
        "overwrite_rate": {
          "rate_type": "FLAT",
          "price": 140
        }
      }
    ]
  }'
```

The response contains the ID of the edit:

```json theme={null}
{
  "data": {
    "id": "edit_example"
  }
}
```

Draft invoices update immediately to reflect the edit. To confirm, [list the customer's invoices](https://docs.metronome.com/api-reference/invoices/list-invoices.md) with `status=DRAFT` before and after the edit:

```bash theme={null}
curl "https://api.metronome.com/v1/customers/cus_example/invoices?status=DRAFT" \
  -H "Authorization: Bearer <TOKEN>"
```

| | Invoice `id` | Invoice `total` |
| - | - | - |
| Before the edit | `inv_example` | `70` |
| After the edit | `inv_example` | `140` |

The draft invoice keeps its ID and Metronome doesn't create a second invoice.

### Correct a finalized invoice

Finalized invoices don't change when you edit a contract. After you make the edit, choose one of these options:

* **Void and regenerate.** [Void the invoice](https://docs.metronome.com/api-reference/invoices/void-an-invoice.md), then [regenerate it](https://docs.metronome.com/api-reference/invoices/regenerate-an-invoice.md). Metronome recalculates the invoice from the current contract terms, rates, and balances, and returns a new invoice ID. If the contract has a billing provider, Metronome sends the regenerated invoice to it.

  ```bash theme={null}
  curl https://api.metronome.com/v1/invoices/void \
    -H "Authorization: Bearer <TOKEN>" \
    -H "Content-Type: application/json" \
    -d '{ "id": "inv_example" }'

  curl https://api.metronome.com/v1/invoices/regenerate \
    -H "Authorization: Bearer <TOKEN>" \
    -H "Content-Type: application/json" \
    -d '{ "id": "inv_example" }'
  ```

  The regenerate response contains the ID of the new invoice:

  ```json theme={null}
  {
    "data": {
      "id": "inv_regenerated_example"
    }
  }
  ```

* **Issue a credit note for the difference.** Leave the Metronome invoice finalized and issue a credit note in the system that manages your accounts receivable. With the Stripe integration, issue a [Stripe credit note](https://docs.stripe.com/invoicing/dashboard/credit-notes) against the Stripe invoice. See [Credit historical billings](#credit-historical-billings).

Void and regenerate have these requirements:

* [Void an invoice](https://docs.metronome.com/api-reference/invoices/void-an-invoice.md) accepts only `FINALIZED` invoices. A `DRAFT` invoice doesn't need a void, because contract edits and usage corrections update it in place.
* [Regenerate an invoice](https://docs.metronome.com/api-reference/invoices/regenerate-an-invoice.md) accepts only an invoice that belongs to a contract and has the status `VOID`. The contract can't be archived.

> [!WARNING]
>
> Voiding an invoice in Metronome doesn't void the invoice in a downstream system. Void it there separately.

## Credit future billings

Credit memos can help resolve customer disputes. Rather than adjusting a past transaction or invoice with a credit memo, you can issue the customer a credit towards future billings. To accomplish this, first decide if you want to offer a customer-level credit or a contract-specific credit. The distinction between the two is that customer-level credits can be used against any existing contract associated with their account instead of a single contract.

### Example: Customer satisfaction credit

Companies give customer satisfaction credits to appease an unsatisfied customer. Typical reasons for this include a poor in-app customer experience, customer complaints, or to credit for downtime and unavailability.

As an example, assume that your application, which provides access to an AI model, was unavailable for an hour during the past billing period. A customer calls to express their frustration with the unavailability, explaining how it led to a loss of revenue and potential customer churn.

To satisfy the customer, you agree to provide a \$100 credit towards future billings.

#### Create a credit

To create a customer-level credit with the Metronome API, use the [Create a Credit](https://docs.metronome.com/api-reference/credits-and-commits/create-a-credit.md) action.

As the customer agreed to receive a \$100 credit for the hour of downtime, create the credit for an *amount* of 10000 (for USD, amounts are in **cents**, so 10000 = \$100.00). Use today's date as the starting date and the date you want the customer to use this credit by as the ending date. To grant them a recurring credit, create a separate `schedule_item` element for each billing period you want to grant them credit for.

> [!NOTE]
>
> USD amounts are always in cents. Other supported currencies use whole units. See [currency denomination](https://docs.metronome.com/guides/pricing-packaging/make-pricing-changes/use-currency-custompricingunits.md#currency-denomination) for details.

This call shows an example of the create a credit action:

```json theme={null}
{  
  "customer_id": "13117714-3f05-48e5-a6e9-a66093f13b4d",  
  "name": "My Credit",  
  "priority": 5,  
  "product_id": "f14d6729-6a44-4b13-9908-9387f1918790",  
  "access_schedule": {  
    "credit_type_id": "2714e483-4ff1-48e4-9e25-ac732e8f24f2",  
    "schedule_items": [  
      {  
        "amount": 10000,  
        "starting_at": "2024-09-01T00:00:00.000Z",  
        "ending_before": "2020-09-30T00:00:00.000Z"  
      }  
    ]  
  }  
}
```

If a customer has multiple active credits on their account/contract, set an appropriate `priority`. The priority dictates which credits get burned down first. To learn more, see [Manage credits and commits](https://docs.metronome.com/guides/pricing-packaging/apply-credits-and-commits/create-a-pre-paid-commit.md).

`credit_type_id` is the currency that the credit should be entered in. Find the list of currency IDs in the [Metronome app](https://app.metronome.com/) under **General Settings → Pricing Units.**

> [!NOTE]
>
> **INFO**
>
> The ID for USD is `2714e483-4ff1-48e4-9e25-ac732e8f24f2`.

`product_id` is the ID of the product you want to **show** on the invoice. In the example, you have a product called `Customer Satisfaction Credit`. If you want the credit to apply to specific products on the account instead of any and all products, include those IDs in the `applicable_product_ids` container.

## Credit historical billings

If the customer isn't amenable to a credit against future billings, you have different ways to correct the recorded revenue, outlined in these examples.

### Example: Invoice correction (and reduction in revenue)

You may find yourself in a situation where billings are incorrect. You need to fully reverse the charges AND reduce the revenue associated with those charges. For example, a customer gets set up incorrectly to receive and get billed for products they didn't order. In other situations, the customer becomes completely unsatisfied with the service or product shortly after signing up. They want you to relieve them of any outstanding charges for that service. The end result is to reverse the charges and revenue as if they never occurred in the first place.

In this case, since Metronome is not the management system for customer A/R, create a credit memo directly in the system that manages your A/R. As a result, the adjusted customer invoice and the invoice line amount in Metronome will vary from that in the invoicing system. This discrepancy is acceptable from an audit perspective as the credit memo provides the necessary audit record(s) to justify the difference.

### Example: Customer has incorrect usage (current billing period)

If you notice that a customer has incorrect usage for the current billing period with an invoice in the `DRAFT` state, you can correct this in Metronome by passing in an event that negates the original usage. To do so, pass an event with a *negative* quantity/value that matches the billable metric of the product you want to credit.

For example, if your billable metric aggregates by a property of `token_count`, where you normally pass positive values, negate the relevant usage by passing a negative value to `token_count`. For example:

```json theme={null}
{  
  "timestamp": "2024-07-30T23:46:24.343000+00:00",  
  "transaction_id": "e88c64c4-7b14-4703-8d5b-df514506cba9",  
  "customer_id": "43ae3f41-480b-412b-9b05-1c4d11169c08",  
  "event_type": "output_tokens",  
  "properties": {  
    "project_id": "Project 1",  
    "token_count": "-50"  
  }  
}
```

### Example: Customer has incorrect usage (previous billing period)

If you notice that a customer has incorrect usage for a previous billing period with an invoice in the `FINALIZED` state, correcting usage events don't change that invoice. For usage in the last 34 days, follow [Credit and re-bill](#example-credit-and-re-bill) to void the invoice and regenerate it from the corrected usage. For older usage, grant the customer a credit towards future billings or create a credit memo directly in your customer A/R management system.

### Example: Credit and re-bill

In situations where the *entire* invoice is incorrect, you should credit and re-bill. If your A/R system doesn't support invoice voiding or cancellations, you need to create a credit memo. To do this in Metronome:

1. Negate the incorrect usage following the steps in the previous example.

2. After you negate the original usage, submit the corrected usage records.

3. Void the incorrect invoice with the API ([Void Invoice](https://docs.metronome.com/api-reference/invoices/void-an-invoice.md)) or in the Metronome app. To void with the Metronome app, navigate to the invoice in question, select the overflow menu, and choose **Void Invoice.** Take note of the Invoice ID.

![Void invoice screenshot](https://mintcdn.com/metronome-b35a6a36/TrrblT2KR7zYyGbN/images/docs/Invoices/void-invoice-2327efe6cbdb93c2eb421a9b5d5fa25d.png?fit=max\&auto=format\&n=TrrblT2KR7zYyGbN\&q=85\&s=63663fb1d89867cd7764eeb7f5b60c05)

> [!WARNING]
>
> **VOIDING IN METRONOME DOESN’T VOID DOWNSTREAM**
>
> Voiding the invoice in Metronome does **not** automatically void invoices in any downstream application. You must perform a similar function in that application manually.

4. After the previous invoice gets voided, regenerate a new invoice with the API [(Regenerate Invoice)](https://docs.metronome.com/api-reference/invoices/regenerate-an-invoice.md) or in the Metronome app. This causes Metronome to recalculate a new invoice based on the associated usage sent. If using the Metronome Stripe integration, this new invoice gets sent to Stripe automatically.

> [!NOTE]
>
> **34 DAY WINDOW**
>
> Metronome has a limit of **34 Days** where you can submit historical usage. If the credit and re-bill action you want to take is *beyond* 34 days in the past, your only option is to complete the voiding, canceling, and regeneration of invoices directly within your invoicing and customer A/R application.

### How Metronome handles refunds

Customer refunds, defined as the act of sending back all or a portion of a customer's payment, are outside the scope of current Metronome functionality. The exact steps to refund a customer depend on your existing technology stack. They typically get handled through your ERP, CRM or directly within your chosen payment processor application.

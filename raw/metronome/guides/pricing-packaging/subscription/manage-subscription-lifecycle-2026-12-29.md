<!-- Source URL: https://docs.metronome.com/guides/pricing-packaging/subscription/manage-subscription-lifecycle.md -->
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

# Manage subscription lifecycle

Use the Metronome API to manage your customer's subscription lifecycle including pricing changes, free trials, upgrades, and downgrades.

## Update pricing​

A core benefit of using Metronome subscriptions is centralized management of pricing via the rate card. To change the price of a subscription, change the price of the associated subscription rate on the rate card. All contracts inherit the new pricing and customers are billed at the new rate at the start of the next billing period.

> [!NOTE]
>
> **INFO**
>
> If you apply an overwrite override to the price of the subscription on the contract, the contract won't inherit changes made on the rate card. It keeps the price assigned on the overwrite.

## Configure a free trial​

Creating a free trial in Metronome follows the general pattern for discounts: apply a rate override on the customer’s contract. If you want to offer a free trial for a subscription you have two options, depending on the desired behavior:

* **If the trial period is less than a full billing cycle.**
  * Create one subscription on the contract that starts on the start date of the contract and ends after the free trial period. Add an override to the subscription rate to change the price to \$0.
  * Create a second subscription on the contract that starts after the first one ends.
* **If the trial period is a full billing cycle.**
  * Create one subscription on the contract that starts when the contract starts.
  * Add an override for the trial period to change the rate to \$0 for that period. Once that period ends, the customer is automatically billed at the list rate on the rate card at the start of the next period.

**RATE CHANGES**

In Metronome, subscriptions can only have one rate per billing period. This enables you to schedule price changes on the rate card without interrupting mid-cycle customers.

## Add a subscription to an existing contract​

Add a new subscription to an existing contract using the `add_subscription` action on the [edit contract end point](https://docs.metronome.com/api-reference/contracts/edit-a-contract.md). Make sure the `entitlement` for the relevant subscription rate is set to `true`. This is most often used to model subscription add-ons.

## Upgrade or downgrade a subscription​

Facilitate a contract transition by using the [create contract endpoint](https://docs.metronome.com/api-reference/contracts/edit-a-contract.md) and specifying the `transition` object `type` to`renewal`.

Metronome recommends facilitating upgrade and downgrade motions using contract transitions for a few reasons:

* End your first subscription and start the second one with a single API call - automatically handling proration.
* Oftentimes different subscription packages might have different rates. Ending one contract and starting a new one provides a clean separation and audit of the original and new rates.
* If using credit based subscription models, contract transitions will automatically handle roll-over logic.

**DOWNGRADES**

Metronome only supports prorating for upgrade motions, such as increasing quantity or adding a new subscription mid-period. For downgrade motions, such as decreasing quantity, the change takes effect at the start of the next billing period.

## Cancel a subscription​

End a subscription in Metronome by either:

* Ending the contract by moving the contract end date to the time of cancellation using the [edit contract endpoint](https://docs.metronome.com/api-reference/contracts/edit-a-contract.md).
* Ending the subscription on the contract by moving the subscription end date to the time of cancellation using the [edit contract endpoint](https://docs.metronome.com/api-reference/contracts/edit-a-contract.md). If using this method to cancel a hybrid subscription, you must also end the recurring credit separately.

For most cancellations, Metronome recommends ending the contract. If the same customer restarts the subscription in the future, create a new contract at that point in time. This enables the Metronome contract to be the source of truth for whether a customer has an active plan for your product.

> [!WARNING]
>
> **WARNING**
>
> Extending or removing a contract's end date does **not** automatically update the subscription end date if the most recent service period has already been finalized. For in-advance subscriptions, create a new subscription using the [EditContract](https://docs.metronome.com/api-reference/contracts/edit-a-contract.md) endpoint when extending the contract to ensure that the customer will have an active subscription in future service periods.

## Get notified about subscription lifecycle events

Metronome can notify your [webhooks](https://docs.metronome.com/guides/platform-configuration/webhooks/webhook-types.md) when a subscription is created, starts, or ends. Use these notifications to keep your product, CRM, and customer communications in sync with Metronome without polling the API. There are two ways to use them:

* [System notifications](https://docs.metronome.com/guides/customers-billing/set-up-notifications/system-notifications.md) fire when the subscription event happens.
* [Offset notifications](https://docs.metronome.com/guides/customers-billing/set-up-notifications/offset-notifications.md) fire at a set time before or after the subscription event.

### React to subscription events with system notifications

| **Notification** | **When it fires** | **Example workflows** |
| - | - | - |
| `subscription.create` | A new subscription is created on a contract | Record the new plan or add-on in your CRM or data warehouse. Alert the account team when a customer adds a subscription to an existing contract. |
| `subscription.start` | A subscription reaches its start date | Grant access to the plan's features. Send a welcome email when a future-dated subscription takes effect, such as the paid subscription that follows a free trial. |
| `subscription.end` | A subscription reaches its end date | Revoke access to the plan's features. Start an offboarding or win-back flow after a customer cancels. |

Each notification includes the subscription, contract, and customer IDs along with their custom fields, so your webhook handler can match the event to the right account in your system.

### Plan ahead with offset notifications

Offsets let you act before a subscription event happens, or follow up after it. See [enabling and managing offset notifications](https://docs.metronome.com/guides/customers-billing/set-up-notifications/offset-notifications.md#enabling-and-managing-offset-notifications) to set one up.

| **Scenario** | **When it fires** | **Workflow details** |
| - | - | - |
| Trial ending reminder | 3 days before `subscription.end` | If you model a free trial as a separate \$0 subscription, email the customer before the trial ends and their paid subscription starts. |
| Renewal outreach | 30 days before `subscription.end` | Alert the account owner so they can start a renewal conversation before a fixed-term subscription expires. |
| Onboarding nudge | 2 days after `subscription.start` | Send setup tips or remind the customer to invite teammates to their seats. |
| Post-purchase check-in | 14 days after `subscription.create` | Send a satisfaction survey or schedule a call with customer success. |

System and offset notifications apply to all customers. If a workflow should only run for some subscriptions, such as trials, tag those subscriptions with a [custom field](https://docs.metronome.com/api-reference/custom-fields.md), such as `trial`, and check `subscription_custom_fields` in your webhook handler before acting.

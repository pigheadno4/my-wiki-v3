<!-- Source URL: https://docs.stripe.com/workflows/define-workflows -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# How Workflows work

Learn about the features and components of Workflows.

Workflows provides a visual builder in the [Stripe Dashboard](https://dashboard.stripe.com/workflows), to help you automate tasks and processes by defining a series of actions that happen sequentially. Workflows is ideal for multi-step processes and is compatible across multiple Stripe products, allowing you to streamline processes, enforce business rules, and reduce manual effort.

Each workflow consists of a trigger and a series of steps that run in order. A step is either an action or a condition. A workflow is made up of the following components:

| **Component** | **Description** |
| --- | --- |
| [Trigger](https://docs.stripe.com/workflows/define-workflows.md#triggers) | A Stripe event, a recurring schedule, or an on-demand invocation that starts a workflow. Each workflow has one trigger. Trigger conditions filter which events start the workflow but don’t count as steps. |
| **Step** | An action that the workflow executes. |
| [Action](https://docs.stripe.com/workflows/define-workflows.md#actions) | An automated task that runs after the workflow triggers, such as refunding a payment or sending an email. Each action counts as a step. Actions inside loops count once per iteration. |
| [Conditions](https://docs.stripe.com/workflows/define-workflows.md#conditions) | A control flow construct that uses data to determine how a workflow proceeds. Conditions create branching paths but don’t count as steps. Only the actions within each branch count as steps. |
| [Loop](https://docs.stripe.com/workflows/define-workflows.md#loops) | A for-each construct that iterates over a collection of Stripe objects. The loop itself doesn’t count as a step. Only the actions inside the loop body count as steps, once per iteration. See [Loop over collections](https://docs.stripe.com/workflows/loops.md) for details. |

Workflows automate tasks by running a series of actions sequentially based on triggers and conditions. If multiple workflows share the same trigger event, each workflow runs independently, following its own defined steps and business logic.

## Active versus inactive workflows

You can activate, deactivate, or delete workflows. After you deactivate a workflow, Stripe considers it as inactive and it can no longer respond to triggers. You can reactivate an inactive workflow at any time. You can maintain up to 50 active workflows at a time and have a combined total of 50 active and inactive workflows.

If you have 50 workflows, you can’t create another one. If you have 50 active workflows and want to activate a new one, you must first deactivate an existing active workflow.

## Versioning

Each time you activate a workflow, Stripe saves a numbered version of its configuration. You can also annotate each version with a description explaining the reason for the change.

Over time, this builds a clear, shared record of updates across your team. The workflow itself becomes a central repository of contextual information.

You can view all past versions in the workflow’s history.

If you need to revert to a previous version, you can restore the configuration back into the Workflow editor and reactivate it.

## Drafts

Draft mode provides you a separate workspace for editing your active workflow. To use draft mode, click **Save draft** in the editor.

This feature allows you to modify conditions, add steps, and reorganize branches without impacting the live version. By separating the iteration process from production logic, you can refine your workflow safely and at your own pace before deployment.

## Triggers

Workflows are started by Stripe API events, by a recurring schedule, or on demand. For details on each type, see [Triggers](https://docs.stripe.com/workflows/triggers.md). Each workflow has one trigger, and it’s always the first step of a workflow. The trigger provides data to the workflow: either the event payload (for event triggers) or custom input data (for [on-demand triggers](https://docs.stripe.com/workflows/triggers.md#on-demand-triggers)). This data is passed into the workflow so subsequent steps can use it. After a trigger fires and provides its data, the workflow moves on to perform its actions using that data. Workflows with a recurring schedule trigger start without input data.

If you want to trigger a workflow related to a customer, these triggers can apply to you:

| **Trigger** | **Description** |
| --- | --- |
| [Customer created](https://docs.stripe.com/api/events/types.md#event_types-customer.created) | Emitted when a new customer is created |
| [Customer updated](https://docs.stripe.com/api/events/types.md#event_types-customer.updated) | Emitted when a customer’s details were changed, such as their email address or metadata. |

If you’re using Stripe to accept payments (such as [Stripe Checkout](https://docs.stripe.com/payments/checkout.md) or the CheckoutSessions API), these triggers can apply to you:

| **Trigger** | **Description** |
| --- | --- |
| [Checkout session is complete](https://docs.stripe.com/api/events/types.md#event_types-checkout.session.completed) | Emitted when a customer has successfully completed the checkout process. This indicates that the payment is successfully processed, and the necessary customer, payment, and order details have been collected. It’s a confirmation that the transaction went through as expected and the funds are ready to be captured or have already been captured, [depending on your setup](https://docs.stripe.com/checkout/fulfillment.md?payment-ui=embedded-page#immediate-versus-delayed-payment-methods). |
| [Checkout session is expired](https://docs.stripe.com/api/events/types.md#event_types-checkout.session.expired) | Emitted when a Checkout session expires without completion, preventing the transaction from occurring. By default, sessions expire 24 hours after creation. |
| [Payment intent failed](https://docs.stripe.com/api/events/types.md#event_types-payment_intent.payment_failed) | Emitted when a payment attempt fails at any point during processing. Causes can include an expired card, insufficient funds, authentication failures, or other issues. |
| [Payment intent succeeded](https://docs.stripe.com/api/events/types.md#event_types-payment_intent.succeeded) | Emitted when a payment is fully completed including authentication (3D Secure), authorization, and fund capture. It represents the entire payment lifecycle, and is ideal for workflows that rely on confirmed, completed payments. This is the most common trigger for successful payments. |
| [Invoice payment failed](https://docs.stripe.com/api/events/types.md#event_types-invoice.payment_failed) | Emitted when a customer’s invoice payment attempt fails, often due to an expired card or insufficient funds. |

If you’re using Stripe to accept async payment methods, such as [bank transfers](https://docs.stripe.com/payments/payment-methods/overview.md#bank-transfers) and [BNPL](https://docs.stripe.com/payments/payment-methods/overview.md#buy-now-pay-later) (which requires additional time to confirm payment details), these triggers can apply to you:

| **Trigger** | **Description** |
| --- | --- |
| [Async checkout session payment failed](https://docs.stripe.com/api/events/types.md#event_types-checkout.session.async_payment_failed) | Emitted when a payment using a delayed method, such as a bank debit, fails. Businesses can use the event to take action, such as notifying the customer or retrying the payment, to address issues such as user error or insufficient funds. |
| [Async checkout session payment succeeded](https://docs.stripe.com/api/events/types.md#event_types-checkout.session.async_payment_succeeded) | Emitted when a payment using a delayed method, such as a bank debit, succeeds, confirming that conditions such as fund availability and verification are met. Some businesses might fulfill the order immediately and later revoke access if the payment fails. |

If you want to trigger a workflow based on the outcome of money movement or on whether a charge succeeds or fails, the following triggers can apply to you. Most Stripe integrations use Checkout or PaymentIntent events (for example, [Checkout session is complete](https://docs.stripe.com/api/events/types.md#event_types-checkout.session.completed)) instead of directly listening to charge events.

| **Trigger** | **Description** |
| --- | --- |
| [Charge failed](https://docs.stripe.com/api/events/types.md#event_types-charge.failed) | Emitted when an attempt to charge a customer’s payment method fails. A charge represents an attempt at money movement. This event can occur as part of the payment intent lifecycle, for example when a payment fails at the charge stage. |
| [Charge succeeded](https://docs.stripe.com/api/events/types.md#event_types-charge.succeeded) | Emitted when a payment is successfully processed. This confirms that the payment has been authorized and captured, ensuring funds have moved from the customer’s card to your account according to your payout schedule. |

### Supported triggers

Workflows support most events as triggers for both Stripe [v1](https://docs.stripe.com/api/events/types.md) and [v2](https://docs.stripe.com/api/v2/core/events.md). Unsupported events aren’t available in the Dashboard.

### Connected account events

If you use [Connect](https://docs.stripe.com/connect.md), you can configure a workflow to trigger on events from your connected accounts instead of your platform account. When you create or edit a trigger, select whether the workflow monitors events from your platform account or from connected accounts.

A workflow listens to events from one source — either the platform account or connected accounts, not both. If you need the same workflow logic for both, create separate workflows for each event source.

When a workflow triggers on a connected account event, the connected account ID is available as context throughout the workflow. You can reference it in subsequent actions to operate on that connected account’s resources.

### Recurring schedule triggers

You can run workflows automatically on a schedule, such as every hour, every Monday at 9:00 am, or on the last day of each month. Recurring schedule triggers are useful for recurring batch jobs, reports, and checks. For details, see [Recurring schedule triggers](https://docs.stripe.com/workflows/triggers.md#recurring-schedule-triggers).

### On-demand triggers

You can trigger workflows on demand from the Dashboard or through the API with custom input data. On-demand triggers are useful when a human needs to initiate a process or when an external system needs to invoke Stripe logic. For details, see [On-demand triggers](https://docs.stripe.com/workflows/triggers.md#on-demand-triggers).

## Actions

An action is a task that’s performed automatically based on data from the trigger or from previous steps. Every workflow must have at least one action, and most workflows contain several actions in sequence.

Use [Wait](https://docs.stripe.com/workflows/define-workflows.md#wait) to pause a run before it continues with the next step.

Some common actions include:

- [Update a customer](https://docs.stripe.com/api/customers/update.md): Modify an existing customer’s details, such as adding custom data using the metadata field for tracking or reporting purposes.
- [Retrieve an invoice](https://docs.stripe.com/api/invoices/retrieve.md): Get the invoice’s latest details, including its status. Use these details in later steps to update the invoice or make a decision based on its current state.
- [Retrieve a subscription](https://docs.stripe.com/api/subscriptions/retrieve.md): Fetch the latest details of a customer’s subscription, including their plan and billing cycle. This is typically used to gather subscription data for use in later steps such as updating the subscription or applying condition logic.
- [Update a subscription](https://docs.stripe.com/api/subscriptions/update.md): Modify an active subscription such as changing the plan, updating the billing cycle, or applying a discount.

Workflow steps run in sequence, starting after the trigger event. Each step can access information from the trigger and previous steps through dynamic fields. These fields act as smart placeholders, automatically filling with real-time data as the workflow progresses. This system allows each step to adapt to the data flowing through the workflow, enabling flexible and responsive workflows.

Actions operate on the most recent state of an object at the time the action runs. This means if an object changes between the initial trigger and a subsequent action, the action will affect the latest version of the object. Dynamic references, however, use the state of the object at the time that it was last retrieved.

### Supported actions

Workflows supports most API actions for both Stripe [v1](https://docs.stripe.com/api.md) and [v2](https://docs.stripe.com/api/v2/core/events.md). Unsupported actions aren’t available in the Dashboard.

List actions (for example, list customers, list subscriptions, list invoices) are regular steps you can add anywhere in a workflow. You can use the returned collection directly in later steps or conditions, for example, to check whether a matching transfer already exists. You can also pass the collection to a loop to act on each item. See [Loop over collections](https://docs.stripe.com/workflows/loops.md) for details.

### Actions on connected accounts

When a workflow triggers on a connected account event, actions can operate on the connected account’s resources. The workflow sends API calls with the `Stripe-Account` header set to the connected account that triggered the event.

You can configure each action to operate in one of these contexts:

- **Platform account**: The action runs against your platform account (default behavior)
- **Connected account**: The action runs against the connected account that triggered the workflow, using the `Stripe-Account` header

Not all connected accounts have the same permissions. If a connected account lacks permissions for an action, the action fails at runtime with a permission error.

Actions can operate on both platform and connected account resources. See [Connected account events](https://docs.stripe.com/workflows/define-workflows.md#connected-account-events) for details on configuring triggers and actions for Connect.

### Unique action to Workflows

The following is a unique action to Workflows, meaning it’s only available using the visual builder in the Dashboard and isn’t a part of the public API.

| **Action** | **Description** | **Purpose** | **Result** | **Example** |
| --- | --- | --- | --- | --- |
| **Email a team member** | Generates and sends an email to any internal email associated with your Stripe account | To notify internal team members after a workflow triggers and particular conditions are satisfied | Your team is notified when a workflow runs | If a customer’s total spend is greater than 1,000 USD, send a notification email to your internal team. |

## Conditions

Conditions let you add logic to your workflow by defining rules that control whether and how the workflow must proceed. A condition is a check that typically evaluates data from the trigger or earlier steps. Depending on how you use them, conditions can determine whether a workflow runs at all, whether it continues, or which path it must take. The conditions that are available to you depend on which data the workflow plans to reference.

### Trigger conditions

Trigger conditions filter which events start your workflow. They’re available only for event triggers. Your workflow only runs if the trigger conditions are true. These are useful for narrowing your workflow to specific use cases, for example only running a workflow for successful payments above a certain amount. Their primary purpose is to determine if the workflow needs to run at all.
![Trigger condition](https://b.stripecdn.com/docs-statics-srv/assets/trigger-condition.b9ed9f06218d15b81ea93e33f98583f3.png)

Trigger condition configuration in the Dashboard

Here’s how it works:

1. An event happens in your Stripe account.
2. The trigger condition checks if this event meets specific criteria.
3. If the criteria are met, the workflow starts. If not met, nothing happens.

You can create and apply a single condition to a trigger. For example:

| **Trigger** | An invoice is created |
| --- | --- |
| **Trigger condition** | The invoice status *is equal to* finalized. This means the invoice can no longer be modified. |
| **Result** | The workflow only runs for finalized invoices. |

You can also create and apply multiple conditions to a trigger. For example:

| **Trigger** | A payment failed |
| --- | --- |
| **Trigger condition** | The payment amount *is greater* than 100 USD. |
| **Trigger condition** | The last payment error code *is equal to* insufficient funds. |
| **Result** | The workflow runs only for failed payments greater than 100 USD with an error code, due to insufficient funds. |

Conditions help you target your workflows to specific situations, to help refine the precision of your workflows.

### Conditions as steps

In addition to trigger conditions, you can add condition steps within your workflow. These condition steps give you control over how the workflow behaves after it starts.

For example, you can add a condition in your workflow as a step to check whether or not specific criteria are met, to determine if the workflow must continue. By adding a condition step, you can evaluate a value and decide whether to proceed. If the condition is true, the workflow advances to the next step; but if false, the workflow stops and is marked as successful. Use this approach to verify outcomes after completing actions.

### Branch conditions

Another example of a condition step is using a condition as a branch. This allows you to introduce decision points within a workflow, letting it diverge into multiple paths based on specified criteria. You can build multiple paths from a condition step, allowing the workflow to follow different paths that take different actions based on different criteria. Use this approach for handling multiple scenarios, such as sending different emails to different account teams based upon the customer’s country or purchase amount.

#### Example of a condition that creates two branches:

| **Trigger** | Customer created |
| --- | --- |
| **Action** | Add a condition: - If the condition is true (the customer’s address has their country as `US` or `CA`). - If the condition is false (the customer’s address is anything other than `US` or `CA`). |
| **Action** | If the following condition is true: We update the customer’s metadata to assign them a location of North America (metadata key: `Location` and value: `North America`). |
| **Action** | If the following condition is false: We update the customer’s metadata to assign them a location of Global (metadata key: `Location` and value: `Global`). |
| **Result** | This workflow uses a condition step to check the customer’s country and route them down different paths. Each path includes an action to update the customer’s metadata with a region-specific label, which might be used downstream such as for reporting or logic. |

You can also create more than two branches by adding more conditions. This allows your workflow to handle multiple scenarios from a single decision point.

#### Example of conditions that create 3 branches:

| **Trigger** | Customer created |
| --- | --- |
| **Action** | Add a condition: - If the customer’s address has their country as `US` or `CA`. - If the customer’s address has their country as `FR`, `DE`, or `IT`. |
| **Action** | If the following condition is true: We update the customer’s metadata to assign them a location of North America (metadata key: `Location` and value: `North America`). |
| **Action** | If the following condition is true: We update the customer’s metadata to assign them a location of Europe (metadata key: `Location` and value: `Europe`). |
| **Action** | If neither condition is true: We update the customer’s metadata to assign them a location of Global (metadata key: `Location` and value: `Global`). |
| **Result** | This workflow uses a condition step to check the customer’s country and route them down different paths. Each path includes an action to update the customer’s metadata with a region-specific label, which might be used downstream such as for reporting or logic. |

Each condition is evaluated in order from left to right in the visual builder. The workflow follows the first matching path and skips the others. Trigger conditions determine whether the workflow needs to run at all. Condition steps control what happens after the workflow starts, either by deciding whether to continue or by branching into different paths.

In many cases, the same condition logic might be used at the trigger or step level. Where you apply a condition depends on what you want to control, whether the workflow must start, whether it must continue after starting, or which path it must take during its run.

## Loops

Loops let you iterate over a collection of Stripe objects and run a sequence of actions for each item. For example, you can loop over all subscriptions for a customer and update metadata on each one.

You add a loop by selecting a for-each step in the workflow builder. The loop takes a collection as input (typically the result of a list API action) and executes the actions inside the loop body once per item.

For details on configuring loops, supported collections, failure handling, and limits, see [Loop over collections](https://docs.stripe.com/workflows/loops.md).

## Wait

Use a **Wait** step to pause a workflow run for a set duration, until a specific date and time, or until an event occurs for an object. Wait steps work the same way in sandboxes.

In the workflow builder, select **Add wait**. In the configuration drawer, choose a **Wait type**:

- **Duration**: Under **Wait for**, enter a whole number and choose **Minutes**, **Hours**, **Days**, or **Weeks**. The duration starts when the run reaches the step and must be at least 5 minutes and at most 90 days.
- **Target time**: Under **Wait until**, choose a date and time in the future, no more than 90 days ahead. Select a **Timezone**, which defaults to your account’s time zone.
- **Trigger**: Under **Wait until**, open **Select trigger**, select an object under **Select object**, then choose one trigger for that object. Set the required **Timeout** by entering a whole number and selecting **Minutes**, **Hours**, **Days**, or **Weeks**. The timeout must be between 5 minutes and 90 days.

The trigger list shows events for the selected object. It excludes creation events because the object already exists when the wait starts. If the object has specific events, such as **Invoice is paid**, the list omits its generic update event, such as **Invoice is updated**. Select the specific event instead.

The **Timeout** determines how long the step waits for the selected event for the matched object. If the event doesn’t arrive before the timeout ends, the step and the run fail. Later steps don’t run.

When the event arrives, the wait continues and outputs the event’s data. Use dynamic fields to reference this data in later steps.

The combined configured wait time across all **Wait** steps in a workflow can’t be more than 365 days. A wait can’t be the last step of a workflow. You can place a wait at the end of a loop body to pace each iteration.

For **Trigger** waits, the configured **Timeout** counts toward the 365-day total.

While a run is paused, the **Wait** step displays **Waiting** and the elapsed time in the run details. Deactivating a workflow doesn’t stop runs that are already waiting. To stop a waiting run, open it in the Dashboard, select **Cancel run**, and confirm in the **Cancel run?** dialog. The run stops immediately, and incomplete steps don’t run.

### Retrieve updated data

A **Trigger** wait outputs the event’s data, but other values can change during any wait. To refresh data after a wait, select it under **Retrieve updated data** in the wait’s configuration drawer. This adds retrieval steps after the wait. Reference their results in later steps to use current values.

For example, to notify a team member about an invoice that remains unpaid after 3 days:

1. Use the **Invoice is finalized** trigger (`invoice.finalized`).
2. Add a **Wait** step with a **Duration** of 3 **Days**.
3. Under **Retrieve updated data**, select the invoice to add a retrieval step after the wait.
4. Add a condition that checks whether the retrieved invoice’s `status` is `open`, and add **Email team member** on the matching path.

## Custom actions

Custom actions are user-defined actions that appear in the workflow builder alongside built-in Stripe actions. App developers build custom actions using the `extend.workflows.custom_action` extension interface.

Custom actions can be implemented as TypeScript scripts that run in Stripe’s sandbox, or as remote functions that call your own HTTP endpoints. They support dynamic configuration like dropdowns, conditional fields, and validation.

For details on building and deploying custom actions, see [Create custom actions](https://docs.stripe.com/workflows/custom-actions.md).

## See also

- [Use cases](https://docs.stripe.com/workflows/use-cases.md)
- [Set up workflows](https://docs.stripe.com/workflows/set-up.md)
- [Loop over collections](https://docs.stripe.com/workflows/loops.md)
- [Create custom actions](https://docs.stripe.com/workflows/custom-actions.md)
- [Triggers](https://docs.stripe.com/workflows/triggers.md)

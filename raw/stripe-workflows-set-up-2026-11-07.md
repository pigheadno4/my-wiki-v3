<!-- Source URL: https://docs.stripe.com/workflows/set-up -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Set up workflows

Learn how to set up workflows in the Dashboard.

Create a workflow to automate a task. You can trigger workflows with Stripe events, run them on a recurring schedule, or start them on demand from the Dashboard or the API.

## Before you begin

- You can run up to 50 active workflows at a time.
- Create a [sandbox](https://docs.stripe.com/sandboxes.md) to test creating and running workflows. This allows you to experiment with new features, troubleshoot, and fix issues without impacting any live operations.
- Make sure you understand [how Workflows work](https://docs.stripe.com/workflows/define-workflows.md).

## Create a workflow

1. Go to [Workflows](https://dashboard.stripe.com/workflows) in the Dashboard.
2. Click **New workflow** to open the workflow builder.
3. Click **Untitled workflow**, and enter a name for the workflow.
4. Click **Add a trigger**.
   - Each workflow can only have one trigger.
   - A [trigger](https://docs.stripe.com/workflows/triggers.md) starts your workflow. You can use a Stripe event, a recurring schedule, or an on-demand trigger that you start from the Dashboard or the API. See [Trigger types](https://docs.stripe.com/workflows/triggers.md#trigger-types).
   - Select one of the suggested triggers. You can search or browse by category.
5. If you chose an event trigger, you can specify when you want your workflow to run by adding a [trigger condition](https://docs.stripe.com/workflows/define-workflows.md#trigger-conditions).
   - List conditions evaluate up to 100 items. For example, When setting up conditions on a field containing a list of items, the workflow only evaluates the first 100 items to determine whether the condition is met. We don’t evaluate any items beyond the limit.
   - Your workflow only runs if the trigger conditions are true.
6. Click **Add a step**. You can select either an [action](https://docs.stripe.com/workflows/define-workflows.md#actions), a [condition](https://docs.stripe.com/workflows/define-workflows.md#conditions), or a [loop](https://docs.stripe.com/workflows/loops.md).
   - Dynamic values are pulled from a specific step, which might become outdated if the object changes after that step runs or triggers an event. However, each action runs using the object’s current, most up-to-date version.
7. Next, configure the action by adding values to the parameters. You must fill in all required fields for the workflow to run. These properties are marked as **Required**.
8. Add additional steps as needed.
9. Click **Publish**.

### Select an event source (Connect platforms)

If you’re a Connect platform, you see an additional option when configuring your trigger: **Monitor trigger on**. This controls which account’s events trigger the workflow.

- **Your account**: The workflow triggers on events from your platform account (default).
- **Connected account**: The workflow triggers on events from any of your connected accounts.

Select the event source that matches your use case. You can’t select both. A workflow monitors one event source.

You can also configure individual actions to run against the connected account or your platform account. See [Actions on connected accounts](https://docs.stripe.com/workflows/define-workflows.md#actions-on-connected-accounts) for details.

For example workflows you can create, see [Use cases](https://docs.stripe.com/workflows/use-cases.md).

## Test a workflow

After you save and activate your workflow, test your workflow. You need to test the trigger, trigger conditions (if applicable), and the sequential steps you applied.

For example, to test a workflow that triggers whenever a new customer is created:

1. Create a [sandbox](https://docs.stripe.com/sandboxes.md) to test your workflow safely without affecting your live account.
2. Go to [Customers](https://dashboard.stripe.com/customers) in the Dashboard.
3. Click **+ New Customer**.
4. Enter the customer details, and verify the name starts with the customer’s first name (for example, “John”).
5. Click **Add Customer**.

### Test with connected accounts

To test a workflow that triggers on connected account events:

1. Use a Sandbox environment with at least one connected account.
2. Create or simulate an event on the connected account that matches your trigger. For example, if your workflow triggers on `payment_intent.succeeded`, create a test payment on a connected account.
3. Verify the workflow run appears in **Run history**. The run details show which connected account triggered the run.

If you don’t have connected accounts in your Sandbox, create test connected accounts first. See [Test Connect integrations](https://docs.stripe.com/connect/testing.md) for guidance.

> Actions that operate on connected accounts might fail if the account lacks the required permissions. Check run details to diagnose permission errors.

## Observe a workflow

After triggering the workflow, check its run details:

1. Go to [Workflows](https://dashboard.stripe.com/workflows) in the Dashboard.

2. Click the applicable workflow.

3. Under **Recent runs**, view the most recent run entry that represents the test workflow you created and triggered.

   - If the workflow ran successfully, the status displays a **Succeeded** badge.
   - If the workflow failed, the status displays a **Failed** badge.

4. Click the run to see the details of each step run by the workflow. If you click a step, you can also click **Inspect in Workbench** to see developer-focused [Workbench](https://docs.stripe.com/workbench.md) logs generated from the actions taken in the workflow.

   - Workbench is available for trigger events, allowing you to navigate directly to the event tab in Workbench, and for actions where you can access the applicable request log.
   - This isn’t available for Workflows-specific steps such as sending emails or evaluating conditions including branching.

5. In the **Run history** view, click the overflow menu (⋯) > **Inspect resource** to explore a JSON view of the object that triggered the workflow using [Workbench](https://docs.stripe.com/workbench/overview.md#inspector).

### Failed workflows

If the workflow fails:

1. In the **Run history** view, click the steps that failed to see the error message.
2. Use the error messages to fix the steps. You can also click **Inspect in Workbench** to see developer-focused [Workbench](https://docs.stripe.com/workbench.md) logs generated by the workflow.
3. After fixing the issue, create a new workflow run to verify the fix.
![Workbench view using Workflows](https://b.stripecdn.com/docs-statics-srv/assets/workbench.d7d4401e2bd1fcd3e0884433acbf33a2.png)

Workbench view using Workflows

### Monitor runs with webhook events

Stripe emits webhook events when workflow runs change status. You can listen for these events to trigger downstream actions or monitor run outcomes without polling. These events fire for all workflow runs, including event-triggered, scheduled, and on-demand runs.

| **Event** | **Fires when** | **Notes** |
| --- | --- | --- |
| `v2.extend.workflow_run.started` | A workflow run begins executing | Fires for all workflow runs. |
| `v2.extend.workflow_run.succeeded` | A workflow run completes successfully | Output values are not included (they can contain PII). |
| `v2.extend.workflow_run.failed` | A workflow run fails | Pull model includes failure details (`error_message`, `dashboard_url`). Push model omits error details (PII risk). |

## Deactivate a workflow

You have the ability to activate, deactivate, or delete workflows. After you deactivate a workflow, Stripe considers it as inactive and it no longer responds to triggers.

You can maintain up to 50 active workflows at a time and have a combined total of 50 active and inactive workflows. If you have 50 workflows, you can’t create another one. If you have 50 active workflows and want to activate a new one, you must first deactivate an existing active workflow.

To deactivate a workflow:

1. Go to [Workflows](https://dashboard.stripe.com/workflows), and select the applicable workflow.
2. Click **Deactivate**. If you want to reactivate the workflow, click **Activate**.

### Delete a workflow

Deleting a workflow is permanent. After deletion, a workflow is unrecoverable. Double check before deleting any workflow. Consider deactivating instead of deleting if you’re unsure.

To delete a workflow:

1. Go to [Workflows](https://dashboard.stripe.com/workflows), and select the applicable workflow.
2. Next to **Deactivate**, click the overflow menu (⋯) > **Delete workflow**.
3. Click **Delete** in the modal.

The workflow is now permanently deleted along with its run details.

## Optional: View past versions

You can view all previously activated versions of a workflow directly in the Workflow Editor:

1. Open the workflow in the editor.
2. Click the version dropdown next to the workflow name.
3. Select any past version to view its complete configuration in the canvas.

This allows you to see how a workflow was configured at any point in its history. This helps you understand changes or debugging issues with past runs.

## See also

- [Workflows](https://docs.stripe.com/workflows/define-workflows.md)
- [Use cases](https://docs.stripe.com/workflows/use-cases.md)
- [Loop over collections](https://docs.stripe.com/workflows/loops.md)
- [Create custom actions](https://docs.stripe.com/workflows/custom-actions.md)
- [Triggers](https://docs.stripe.com/workflows/triggers.md)

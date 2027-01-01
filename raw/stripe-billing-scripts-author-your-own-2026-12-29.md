<!-- Source URL: https://docs.stripe.com/billing/scripts/author-your-own -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Author your own scripts

Write custom billing logic in TypeScript and run it on Stripe.

Before you author your own script, start with a [Stripe-authored script](https://docs.stripe.com/billing/scripts/stripe-authored.md).

Author custom billing scripts in TypeScript to implement billing logic specific to your business. You write a function that targets a specific billing decision, package it as a Stripe app, and upload it using the [Stripe CLI](https://docs.stripe.com/cli.md). Stripe runs your script as part of the billing flow. You can create a new script or use a [Stripe-authored script](https://docs.stripe.com/billing/scripts/stripe-authored.md#use-cases) as a starting point.

Browse the [Stripe Billing Extensions repository](https://github.com/stripe/billing-extensions) for example scripts that you can adapt to your use case.

> #### Start building with the step-by-step guide
> 
> For a complete walkthrough with prerequisites and CLI commands, see [Create a prorations extension with a script](https://docs.stripe.com/extensions/scripts/build-prorations-extension.md). The same steps apply to any billing extension point.

> You’re responsible for ensuring your configuration is correct. Stripe doesn’t take responsibility for any issues that arise as a result of your configuration.
> 
> If your script raises an error (for example, returns an invalid result, throws an exception, or times out), Stripe defaults to standard functionality for the operation that caused the failure.

[Set up real-time failure notifications](https://docs.stripe.com/extensions/scripts/monitor-and-debug.md#receive-failures-in-real-time) to understand when and why Billing scripts fail.

## Available extension points 

Stripe exposes the logic that determines the behavior at specific steps in the billing flow called [extension points](https://docs.stripe.com/extensions/extension-points.md). You can replace the default logic at these points with your own custom logic. Each extension point defines a typed interface: the inputs Stripe provides to your function and the output your function must return.

For example, when Stripe is about to apply a customer’s balance to an invoice, the customer balance extension point calculates the invoice total and the current balance. Your function decides how much of that balance to apply and returns the amount. Stripe uses your result and continues the billing flow.

When you author a script, you choose which extension point to target. Your function must conform to that extension point’s interface. Each extension point has its own reference page with the full interface definition, input and output types, and example implementations.

This page lists the extension points available for Stripe Billing. For extension points across all Stripe products such as [Workflows custom actions](https://docs.stripe.com/workflows/custom-actions.md) and Stripe Open Payments Interface, see [Extension points](https://docs.stripe.com/extensions/extension-points.md).

Here are the available extension points for billing:

- [Customer balance](https://docs.stripe.com/billing/scripts/customer-balance.md)
- [Recurring billing item handling](https://docs.stripe.com/billing/scripts/item-handling.md)

## Before you begin

Before you start working with scripts, be aware of their current limitations and their behavior.

### Limitations

Scripts have the following limitations:

- You can only run one script for each billing behavior or extension point at a time.
- Billing scripts run for subscriptions with [flexible billing mode](https://docs.stripe.com/billing/subscriptions/billing-mode.md) (available for API versions [2025-06-30.basil](https://docs.stripe.com/changelog/basil/2025-06-30/billing-mode.md) and later). They also run for pricing plan and license fee subscriptions.
- **Discount calculation:** The [discount calculation extension point](https://docs.stripe.com/extensions/extension-points.md) also supports classic billing mode.
- Scripts don’t support invoices that require e-mandates for India off-session payments (invoices with INR for their currency).
- Scripts don’t affect standalone invoices that aren’t associated with a subscription.
- For Checkout Sessions, scripts that require flexible billing mode only run if [mode](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-mode) is set to `subscription` and [billing_mode](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-subscription_data-billing_mode) is set to `flexible`.
- Scripts can’t be shared to [connected accounts](https://docs.stripe.com/connect/saas/tasks/create.md) through [Stripe Connect](https://docs.stripe.com/connect.md).

### Verify your script

When you create your own script, you’re responsible for verifying that your script reflects your intended functionality. Don’t enter any proprietary information, confidential information (for example, *PII* (Personally identifiable information (PII) is information that, when used alone or with other relevant data, can identify an individual. Examples include passport numbers, driver's license, mailing address, or credit card information)), or malicious code.

### Versioning

When you upload a user-authored script, each upload creates a new version. You can switch between versions at any time from the Billing customizations page.

Switching between script versions takes effect immediately on all future billing operations for that extension point. Invoices and billing events that were already processed under a previous version aren’t retroactively affected. Frequently switching back and forth between versions can introduce inconsistencies in billing behavior across cycles, so we recommend testing new versions thoroughly in a sandbox before going live and minimizing version changes mid-cycle.

## Build and upload your script

Scripts are packaged as Stripe Apps. Each app can contain one or more extensions, where each extension targets a specific extension point.

1. Create a Stripe app using the Stripe CLI.

2. Generate an extension inside the app for the extension point you want to customize.

3. Write your logic in TypeScript. Define a configuration schema for any values that are adjustable per instance.

4. Upload the app using the Stripe CLI.

5. Wait for Stripe to finish processing and reviewing your script before installing the app, including for sandbox testing. Stripe starts with an automated review. If your script extension requires additional review, Stripe completes the initial review within two business days. Approval can take longer if Stripe requests changes or your script requires further review, including review for production traffic.

   Check the **Status** field for the specific **Version** of your app in [Created apps](https://dashboard.stripe.com/apps/created). If Stripe requests changes, update your code and upload the app again.

   To receive review emails, enable **Review decisions on apps you publish** under **Account updates** in your [communication preferences](https://dashboard.stripe.com/settings/communication-preferences#account). Approval emails have the subject `{app_name} {app_version} is ready to test`. Emails requesting changes have the subject `Changes requested for {app_name} {app_version}`.

6. After approval for sandbox testing, install the app in a [sandbox](https://docs.stripe.com/sandboxes.md) from the Dashboard. For instructions, see [Upload and install your app](https://docs.stripe.com/stripe-apps/upload-install-app.md).

   To install your own private app programmatically instead, use the [App Install API](https://docs.stripe.com/api/apps/installs/create.md). Set `channel` to `private_test` for a sandbox or `private_live` for live mode, matching the mode of your API key. Script review requirements apply to API installation as well as Dashboard installation.

7. Follow the steps to [configure a script in the Dashboard](https://docs.stripe.com/billing/scripts/configure.md) to activate it, then test your script in the sandbox.

8. Wait for Stripe to approve your script for production traffic, then install the app in live mode and configure the script in the Dashboard to activate it. Approval for sandbox testing doesn’t necessarily include live mode.

For a step-by-step guide with a proration extension example, see [Create a prorations extension with a script](https://docs.stripe.com/extensions/scripts/build-prorations-extension.md).

## See also

- [Stripe-authored scripts](https://docs.stripe.com/billing/scripts/stripe-authored.md)
- [Configure a script in the Dashboard](https://docs.stripe.com/billing/scripts/configure.md)

<!-- Source URL: https://docs.stripe.com/billing/scripts -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Customize Billing with scripts

Use scripts to program custom billing logic that runs directly on Stripe.

You can use [script extensions](https://docs.stripe.com/extensions/how-extensions-work.md#scripts) to customize how Stripe Billing behaves at specific steps in the billing flow. Scripts let you modify the Stripe default behavior when it doesn’t match your billing requirements. Add custom logic to change how to calculate proration amounts, control how to apply customer balances, or define how to route items across invoices. You can configure this and similar behavior through scripts, without building or maintaining anything outside of Stripe.

You can use two types of scripts, both of which run on the Stripe infrastructure as part of the billing workflow. Stripe packages both as apps.

| Type | Description | When to use |
| --- | --- | --- |
| **Stripe-authored scripts** | Prebuilt, ready to use scripts you can activate and configure in the Dashboard. | - When you need to start quickly with a prebuilt solution.
- You don’t want to write or maintain any code. |
| **User-authored scripts** | You create the scripts in TypeScript to support logic specific to your business. | - Your use case requires custom logic to support business rules unique to your operations.
- You need full control over the behavior. |

## Get started

[Stripe-authored scripts](https://docs.stripe.com/billing/scripts/stripe-authored.md): Activate and configure a prebuilt script directly from the Dashboard without writing any code.

[User-authored scripts](https://docs.stripe.com/billing/scripts/author-your-own.md): Create a custom script with TypeScript and package it as an app.

[Configure a script in the Dashboard](https://docs.stripe.com/billing/scripts/configure.md): Activate and configure a script in the Dashboard.

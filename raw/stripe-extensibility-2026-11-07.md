<!-- Source URL: https://docs.stripe.com/extensibility -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Extend and customize Stripe

Use apps and custom logic to extend Stripe products.

## Make Stripe work the way your business does

Extensibility makes Stripe work the way your business does, accounting for its unique rules, workflows, and data. With extensibility, you can replace default product behavior with your own logic, connect Stripe to the rest of your systems, and customize product behavior on top of the platform. You package and distribute your customizations as [Stripe Apps](https://docs.stripe.com/stripe-apps.md).
[Get started](https://docs.stripe.com/stripe-apps/create-app.md)
## What you can extend

[Billing (Public preview)](https://docs.stripe.com/billing/scripts/item-handling.md): Override how Stripe calculates prorations and discounts, applies customer balances, and handles subscription invoice items. Replace default billing behavior with your business logic.

[Workflows (Public preview)](https://docs.stripe.com/extensions/custom-actions/how-custom-actions-work.md): Create custom actions that connect Stripe events to any external system. Trigger emails in your marketing platform, update records in your CRM, or call any API when something happens in Stripe.

[Dashboard](https://docs.stripe.com/stripe-apps/build-ui.md): Build React components that render in Stripe Dashboard pages. Display data from your own systems, add new functionality, and give your team the context they need without switching tools.

[Your data model (Private preview)](https://docs.stripe.com/custom-objects.md#what-you-can-build): Define structured business objects, such as policies, contracts, or fulfillment records, and store them alongside your Stripe resources. Reference Stripe objects from your records, search them through the API, and react to changes with Workflows.

For the full list of available extension points, see [extension points](https://docs.stripe.com/extensions/extension-points.md). For the full list of places where you can plug in custom UI, see available [viewports](https://docs.stripe.com/stripe-apps/reference/viewports.md).

## How you can extend

[Scripts (Private preview)](https://docs.stripe.com/extensions/scripts/build-prorations-extension.md): Write TypeScript that runs on the Stripe managed runtime. No infrastructure to manage, and you deploy through the Stripe CLI. Use scripts for billing customizations and workflow actions that call external APIs.

[Remote functions (Private preview)](https://docs.stripe.com/extensions/custom-actions/build-with-remote-function.md): Host HTTP endpoints on your own infrastructure. Stripe calls them when an extension point is reached. Use any language, connect to your own systems, and manage your own auth and deployment.

[UI extensions](https://docs.stripe.com/stripe-apps/how-ui-extensions-work.md): Write React components that appear inside the Stripe Dashboard. Display custom UI, pull in data from external services, and extend Dashboard pages for your team or customers.

[Custom objects (Private preview)](https://docs.stripe.com/custom-objects.md#how-custom-objects-work): Define your own objects in TypeScript and package them in a Stripe app. Create and manage records through the API, view them in the Dashboard, and automate them with Workflows.

To understand how these building blocks fit together, see [how extensions work](https://docs.stripe.com/extensions/how-extensions-work.md).

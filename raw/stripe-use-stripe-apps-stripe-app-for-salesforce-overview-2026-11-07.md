<!-- Source URL: https://docs.stripe.com/use-stripe-apps/stripe-app-for-salesforce/overview -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Stripe app for Salesforce Platform

Automate and integrate directly within Salesforce by accessing the Stripe API through Flow Builder and Apex.

> The Stripe app for Salesforce Platform works best with Salesforce instances on core clouds such as Sales, Revenue, Service, Commerce, and Experience Cloud.

The Stripe app for Salesforce Platform operates as an integration builder within Salesforce. You can use the [Salesforce Flow Builder](https://help.salesforce.com/s/articleView?id=platform.automate_flow_about.htm&type=5) and [Salesforce Apex](https://developer.salesforce.com/docs/atlas.en-us.apexcode.meta/apexcode/apex_dev_guide.htm) to build your integration. It offers flexible integration options to fit your business needs. Whether you’re looking to build custom payment workflows with Stripe actions and events, implement a comprehensive billing integration using our prebuilt data models, or automate subscription management processes, this app provides the necessary tools and templates. The modular architecture allows you to start simple and expand functionality as your requirements grow.
![](https://b.stripecdn.com/docs-statics-srv/assets/sf_platform_app_flow_builder_actions.4d51dce20cc26450a0602c3ea26153a8.png)

The Stripe app for Salesforce Platform enables:

- **Support for Stripe Billing data model**: Access native representations of Stripe billing objects as custom objects in Salesforce, with prebuilt page layouts and default mapping to Salesforce Sales Cloud objects.
- **1-click Billing data sync**: Enable real-time or scheduled Stripe billing data synchronization to Salesforce with a single click, simplifying integration maintenance.
- **Opportunity-to-subscription conversion (order to cash)**: Extend out-of-the box flow templates that use Stripe API actions in Flow or Apex to automatically create or update Stripe subscriptions when `orders` are activated in Salesforce.
- **Quote-to-subscription automation**: Convert complex or negotiated Salesforce quotes directly into active subscriptions within Stripe Billing.
- **Subscription management**: Manage the complete subscription lifecycle (creation, upgrades, downgrades, cancellations) directly from Salesforce without platform switching through the subscription management helper mapper tool
- **Stripe API access**: Use Stripe API `2025-04-30.basil` directly within Salesforce through custom Apex classes and prebuilt Flow actions.
- **Event-driven integration**: Subscribe to Stripe events directly from Salesforce and map them to Salesforce objects and fields of your choice.
- **Customizable workflows**: Design tailored payment and subscription management flows using Salesforce Flow Builder with Stripe actions.
- **Bidirectional data synchronization**: Keep critical data consistent between Salesforce and Stripe with configurable synchronization patterns.
- **Payment acceptance and management**: Process and reconcile payments within Salesforce using the app’s Stripe API actions and objects, backed by Stripe’s secure payment infrastructure.
![](https://b.stripecdn.com/docs-statics-srv/assets/sfPlatform_billing_sync_new.44b9df48fbf756f5cafd6ddaf0ea38ea.png)

## Map Stripe API Actions to Salesforce Objects

Salesforce Flow Builder lets you integrate with Stripe in the following ways:

- Include Stripe API actions and your own business logic in flows.
- Use Stripe events to trigger flows in Salesforce.
![](https://b.stripecdn.com/docs-statics-srv/assets/sf_platform_app_invocable_apex.ac160c293722eb7698d925319f0619b7.png)

Additionally, access Stripe objects and methods directly from Salesforce Apex. You can also use `AgnosticInvocable` method to integrate with any Stripe endpoints that aren’t included in the API extensions pack, or that aren’t available through Stripe API actions.

## Extensions

A Salesforce extension is a separate package that enhances the functionality of an existing managed package. It adds features or customizations without altering the original package, enabling a modular approach to enriching the current app experience.

The Stripe app for Salesforce supports multiple extensions. Some are core extensions that are required to install (for example, API Extension to power the API actions and objects), whereas others are optional and based on specific use cases:

[Salesforce Billing Extension](https://docs.stripe.com/use-stripe-apps/salesforce-billing-extension.md): Provides support for ACH and credit card payments through Salesforce Billing and Payment Center

[Stripe Billing flows Extension](https://docs.stripe.com/use-stripe-apps/stripe-billing-flows-extension.md): Extend out-of-the-box flow templates that use Stripe API actions in Salesforce Flow or Apex to automatically create or update Stripe subscriptions when `orders` are activated in Salesforce.

## Changelog

View the changelog in the **About** section of the app.

## See also

- [Installation guide](https://docs.stripe.com/use-stripe-apps/stripe-app-for-salesforce/installation-guide.md)
- [Configuration](https://docs.stripe.com/use-stripe-apps/stripe-app-for-salesforce/configuration.md)
- [Configure events](https://docs.stripe.com/use-stripe-apps/stripe-app-for-salesforce/configure-events.md)
- [Training](https://docs.stripe.com/use-stripe-apps/stripe-app-for-salesforce/training.md)

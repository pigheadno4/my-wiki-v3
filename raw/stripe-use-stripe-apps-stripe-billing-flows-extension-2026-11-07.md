<!-- Source URL: https://docs.stripe.com/use-stripe-apps/stripe-billing-flows-extension -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Stripe Billing Flows Extension

Learn about the Stripe Billing flows Extension that you can install on top of the Stripe app for Salesforce Platform.

The Stripe Billing Flows Extension is an unmanaged package that you install on top of the [Stripe app for Salesforce Platform](https://docs.stripe.com/use-stripe-apps/stripe-app-for-salesforce/overview.md). It enables you to automate [subscription schedule](https://docs.stripe.com/billing/subscriptions/subscription-schedules.md) creation based on Salesforce `Order` activation using out-of-the-box flows. Being an unmanaged package, this extension allows you to customize:

- Existing flows and Apex code for subscription schedule management
- Default object mappings
- Underlying logic for the trigger based flows
![](https://b.stripecdn.com/docs-statics-srv/assets/sf_billing_pre_packaged_flows.98f55a6d2fe66ba371a20a822de77466.png)

The extension can be adapted based on your current setup, whether you’re using Revenue Cloud or Sales Cloud, with or without CPQ implementation. In addition to the pre-packaged automation flows, this extension also includes a Subscription Schedule Management Helper (a custom property editor). This helper:

- Simplifies object mapping
- Unifies all subscription schedule management operations under a single wrapper function:
  - Create
  - Update (Replace/Amend)
  - Cancel
![](https://b.stripecdn.com/docs-statics-srv/assets/sf_billing_CPE_Susbscription_Manager.320ff68d4eb85099ff1c0dff7ec0afdc.png)

## Next steps

- [Installation](https://docs.stripe.com/use-stripe-apps/stripe-billing-flows-extension/install.md)
- [Configuration](https://docs.stripe.com/use-stripe-apps/stripe-billing-flows-extension/configuration.md)

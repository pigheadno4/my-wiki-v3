<!-- Source URL: https://docs.stripe.com/stripe-apps/embedded-apps/marketing-integrations -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Marketing software integrations

Embed marketing software integrations on your platform.

Let your users automate their customer email workflows by synchronizing their customer and purchases data to Mailchimp for more effective email marketing sequences.

Stripe provides the integration with [Mailchimp](https://marketplace.stripe.com/apps/mailchimp) through Connect embedded components for Stripe Apps built by a third party developer. This allows you to offer the capability to your users without needing to build or maintain your own integration.

Follow the embedded apps [integration guide](https://docs.stripe.com/stripe-apps/embedded-apps.md?app-embedded-use-case=marketing) to begin integrating.

## Mailchimp
![Mailchimp Stripe App](https://docs.stripecdn.com/Mailchimp_\(1\).038250ea7162daab04abd5ca7dc5b0a30fad377b4c29d8b2e29c5be614d71135.png)

### Features

Mailchimp supports the following features:

- Send current and future customer data to Mailchimp automatically.
- Trigger automations and manage audience tags in Mailchimp in response to activities such as purchases, subscriptions, or refunds
- Enhance their marketing by targeting segments based on historical data and spending

### Supported Connect types and funds flows

Mailchimp sync supports all Connect types and funds-flows, including Standard, Express, Custom, and Unified Accounts - with Direct Charges or Destination Charges and On-behalf-of.

The app synchronizes all relevant Stripe objects that exist on the connect account. The data is augmented by writing to metadata per the [metadata schema](https://docs.stripe.com/stripe-apps/embedded-apps.md?app-embedded-use-case=marketing#destination-obo).

### Pricing

Mailchimp provides the following pricing:

- Free trial for paid tiers
- Paid tiers
- Direct (self-serve) user billing *or* platform billing options which retroactively charge the Connect platform based on user activity

See the Mailchimp [pricing table](https://data-mapper-for-mailchimp.thisdot.co/pricing) for tiers.

### Developer information

- [Data Mapper for Mailchimp](https://data-mapper-for-mailchimp.thisdot.co/)
- [This Dot Labs](https://www.thisdot.co/)

### Interested in the preview of embedded components for Apps?

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/stripe-apps/embedded-apps/marketing-integrations" \
  -d '{"email": "EMAIL", "preview": "stripe_apps_for_platforms_preview"}'
```

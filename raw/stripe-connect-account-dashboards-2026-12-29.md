<!-- Source URL: https://docs.stripe.com/connect/account-dashboards -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Configure account Dashboards

Choose which tasks connected accounts can perform on Stripe and on your platform.

Dashboard access determines what your connected accounts can manage directly on Stripe. You can also offer Stripe features in your own interface, regardless of the Dashboard access you choose.

You can provide connected accounts with the following types of dashboard interfaces.

- [Full Stripe Dashboard](https://docs.stripe.com/connect/stripe-dashboard.md): Connected accounts can manage payments, customers, and account settings, and download reports. With [platform controls](https://docs.stripe.com/connect/platform-controls-for-stripe-dashboard-accounts.md), your platform can manage some settings, such as payout schedules.
- [Express Dashboard](https://docs.stripe.com/connect/express-dashboard.md): Connected accounts can track earnings, view payouts, and update their bank account. You can [link to the Express Dashboard](https://docs.stripe.com/connect/integrate-express-dashboard.md) from your platform and [customize its branding and features](https://docs.stripe.com/connect/customize-express-dashboard.md).
- **No Stripe Dashboard access**: Your platform must provide the Stripe features your connected accounts need.

If you create indirect charges on your platform, consider Express or no Dashboard access. In the [recommended configurations for indirect charges](https://docs.stripe.com/connect/integration-recommendations.md), your platform pays Stripe fees and covers negative balances.

## Offer Stripe features on your platform

[Connect embedded components](https://docs.stripe.com/connect/get-started-connect-embedded-components.md) let connected accounts complete tasks on your website. For example, a seller with full Dashboard access can also check a payout on your website. Choose the [components your accounts need](https://docs.stripe.com/connect/supported-embedded-components.md) and [customize their appearance](https://docs.stripe.com/connect/customize-connect-embedded-components.md).

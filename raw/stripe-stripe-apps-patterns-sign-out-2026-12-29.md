<!-- Source URL: https://docs.stripe.com/stripe-apps/patterns/sign-out -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Sign out for Stripe Apps

Learn how to sign users out of your app.

Make sure users can sign out of your app.

## Before you begin

[Create an app](https://docs.stripe.com/stripe-apps/create-app.md).

## Suggested use

- In drawer views, place a sign out link below the content on every page. For example:
![Sign out link](https://b.stripecdn.com/docs-statics-srv/assets/signout.0c59daf04a6ae959a63a674cb7853005.png)

- In [full-page apps](https://docs.stripe.com/stripe-apps/patterns/full-page-apps.md), place the sign out link on your [app settings page](https://docs.stripe.com/stripe-apps/app-settings.md), which users reach from the settings button in the [FullPageView](https://docs.stripe.com/stripe-apps/components/fullpageview.md) header. Also place a sign out link in your full-page view, because users without access to app settings don’t see this button.

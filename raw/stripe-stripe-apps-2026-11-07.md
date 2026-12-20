<!-- Source URL: https://docs.stripe.com/stripe-apps -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Stripe Apps

Extend Stripe with third-party services or build custom user interfaces in the Stripe Dashboard.

## Stripe Apps

Stripe Apps allows you to develop and distribute apps privately or publish them on the global [Stripe Apps Marketplace](https://marketplace.stripe.com/) to authenticate users for third-party services, listen for events, or automate workflows. You can also design custom user interfaces that operate in the Stripe Dashboard.
[Get started](https://docs.stripe.com/stripe-apps/create-app.md)
## Get started

[Create an app](https://docs.stripe.com/stripe-apps/create-app.md): Learn the basics of app development by building an app in the Stripe Dashboard.

[How Stripe Apps work](https://docs.stripe.com/stripe-apps/how-stripe-apps-work.md): Learn about different app patterns.

[Sample apps](https://docs.stripe.com/stripe-apps/sample-apps.md): Browse examples of Stripe Apps.

[Build with a coding agent](https://docs.stripe.com/stripe-apps/create-app.md#use-a-coding-agent): Use the Stripe Apps skill to build, preview, and test an app.

## Build an app

[Store secrets](https://docs.stripe.com/stripe-apps/store-secrets.md): Learn how to use the Secret Store API to persist sensitive data, like authentication credentials.

[API authentication methods](https://docs.stripe.com/stripe-apps/api-authentication.md): Select the API authentication method that works best for your app’s use case.

[Server-side logic](https://docs.stripe.com/stripe-apps/build-backend.md): Validate and process user actions and data in your app using back-end code.

[App settings page](https://docs.stripe.com/stripe-apps/app-settings.md): Create an app settings page for your users in the Stripe Dashboard.

[Build a UI](https://docs.stripe.com/stripe-apps/build-ui.md): Build, test, and edit a custom UI that extends the functionality of the Stripe Dashboard.

[Full-page apps](https://docs.stripe.com/stripe-apps/patterns/full-page-apps.md): Build a custom page in the Stripe Dashboard for your app.

[Onboarding](https://docs.stripe.com/stripe-apps/onboarding.md): Learn the best practices for guiding your users through your app’s sign in and initial setup flows.

## Distribute an app

[Distribution options](https://docs.stripe.com/stripe-apps/distribution-options.md): Learn about the options to share or distribute your app.

[Upload your app](https://docs.stripe.com/stripe-apps/upload-install-app.md): Learn how to make your app privately available.

[Versions and releases](https://docs.stripe.com/stripe-apps/versions-and-releases.md): Learn about app versioning and releases to ship new versions of your app.

[Test your app](https://docs.stripe.com/stripe-apps/test-app.md): Set up and distribute test versions of your app before publication.

[Publish your app](https://docs.stripe.com/stripe-apps/publish-app.md): Make your app discoverable to any user by publishing it on the Stripe App Marketplace.

[Promote your app](https://docs.stripe.com/stripe-apps/promote-app.md): Learn how to partner with Stripe to improve the discoverability of your app.

## Migrate to Stripe Apps

[Migrate a Connect extension](https://docs.stripe.com/stripe-apps/migrate-connect-extension.md): Learn why and how to migrate your Connect extensions to Stripe Apps.

[Migrate a plugin to Stripe Apps or Stripe Connect](https://docs.stripe.com/stripe-apps/plugins/decide-migration.md): Learn why and how to migrate your plugin to Stripe Apps or Stripe Connect.

## Reference

[App manifest](https://docs.stripe.com/stripe-apps/reference/app-manifest.md): Learn about the app manifest, an index of all fields, types, and descriptions for your app manifest file.

[CLI](https://docs.stripe.com/stripe-apps/reference/cli.md): Install the Stripe Apps command line interface and use it to manage your app.

[Extension SDK](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md): Review an index of all fields, types, and descriptions for the Extension SDK API.

[Permissions](https://docs.stripe.com/stripe-apps/reference/permissions.md): Learn about the permissions that a Stripe App can request.

[Viewports](https://docs.stripe.com/stripe-apps/reference/viewports.md): Review a list of available viewports for Stripe Apps and how your end users see them.

[Components](https://docs.stripe.com/stripe-apps/components.md): Use the Stripe library of components to build your user interface.

### Interested in the preview of new app components and capabilities?

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/stripe-apps" \
  -d '{"email": "EMAIL", "preview": "stripe_apps_private_preview"}'
```

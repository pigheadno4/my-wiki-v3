<!-- Source URL: https://docs.stripe.com/stripe-apps/enable-sandbox-support -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Enable sandbox support for your public app

Enable your public app for sandbox installation.

[Sandboxes](https://docs.stripe.com/sandboxes.md) are Stripe’s testing environment. Your users can install apps in sandboxes to evaluate app features and functionality.

## General sandbox support

Stripe supports live mode and sandboxes. Some existing Stripe accounts also have a test mode sandbox. See [Handle different modes](https://docs.stripe.com/stripe-apps/handling-modes.md) for the differences between sandbox types.

To support more businesses to evaluate your app before they go live, add support for general sandboxes.

### Enable general sandbox support for your app

You can enable sandbox installs by first updating the [app manifest](https://docs.stripe.com/stripe-apps/reference/app-manifest.md), then updating your keys in your back-end app, and updating your webhooks.

After you enable sandbox support, [submit your app for review](https://docs.stripe.com/stripe-apps/publish-app.md). Stripe verifies sandbox support as part of the [app review process](https://docs.stripe.com/stripe-apps/review-requirements.md).

### Managed sandbox

A *managed sandbox* is a sandbox that Stripe automatically creates in your account when you enable general sandbox installs for your public app. It handles API requests and webhook events from users’ general sandbox installs.

- The public ID of your app becomes the name of your managed sandbox.

- When a user installs your app into their sandbox, it establishes a connection to your managed sandbox.

- You can [debug and monitor](https://docs.stripe.com/workbench/guides.md) events from user sandbox installs inside your managed sandbox.

- You can set up [connect webhooks](https://docs.stripe.com/connect/webhooks.md) in your managed sandbox for your sandbox users.

- Changes made to a managed sandbox don’t affect users installing your app in live mode or test mode sandboxes.

- You can’t delete a managed sandbox.

## Enable general sandbox installs for your public app

1. Run `stripe -v` to verify you’re on the latest version of the [Stripe CLI](https://docs.stripe.com/cli/update), and run `stripe apps -v` to verify you’re on the latest version of the [Stripe Apps plugin](https://docs.stripe.com/stripe-apps/create-app.md#install-stripe-apps-cli). You must be on version 1.19.0 or later before uploading your app.
   ```bash
   $ stripe plugin upgrade apps
   ✔ upgrade to v1.19.0 complete.
   $ stripe -v
   stripe version 1.25.1
   $ stripe apps -v
   apps version 1.19.0
   ```
2. Update the app manifest to support sandbox installs.
3. Use the [API keys in your managed sandbox](https://docs.stripe.com/sandboxes/dashboard/manage-access.md) when making Stripe API calls for a sandbox install.
4. If you use webhooks, create sandbox-specific event hooks inside your managed sandbox. Update server-side logic to listen for these new endpoints.
5. Upload a new version of your app to your live account (*not* your managed sandbox).
6. From your main account, [create an external test link](https://docs.stripe.com/stripe-apps/test-app.md) for the sandbox-enabled version you just uploaded.
7. Create and open a new sandbox to test your updated app.
8. In a browser window, visit the external test link you created earlier to install your app.
9. Test that your app works as expected when installed in a sandbox.
10. Submit your new version for marketplace review.

### Update the app manifest

To support installing your app in a sandbox, declare sandbox support in the [app manifest](https://docs.stripe.com/stripe-apps/reference/app-manifest.md#schema) with `sandbox_install_compatible`.

The following example code declares sandbox support:

```json
{
  "id": "com.invoicing.[YOUR_APP]",
  "version": "1.2.3",
  "name": "[YOUR APP] Shipment Invoicing",
  "icon": "./[YOUR_APP]_icon_32.png",
  "distribution_type": "public",
  "sandbox_install_compatible": true
}
```

### Configure API keys

Your managed sandbox has its own set of [API keys](https://docs.stripe.com/keys.md) for making calls for sandbox installs. When responding to sandbox-specific webhooks or events you must use these [managed sandbox keys](https://docs.stripe.com/sandboxes/dashboard/manage-access.md).

Keep track of the environment of the installed account to know which API keys to use. For example, if you’re listening to the [account.application.authorized event](https://docs.stripe.com/api/events/types.md#event_types-account.application.authorized), make sure the authorized accounts in your sandbox endpoint use the sandbox keys.

If you build an app with UI extensions, you can determine if the installed user is a sandbox using the account.isSandbox boolean in the [UserContext](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md#user-context).

You can find the correct API keys to use for sandbox installs inside your managed sandbox.

For test mode sandbox installs, use your app developer account’s test mode API keys. For general sandbox installs, use your app’s managed sandbox API keys.

### Configure webhook events

If your app listens to events from your users’ installs, there is additional setup to handle apps installed in sandboxes.

- Switch to your managed sandbox in the dashboard.

- Create new webhooks for sandbox events in [Workbench](https://docs.stripe.com/workbench.md).

- If a user installs your app into a sandbox, Stripe sends any applicable events only to your managed sandbox endpoints.

- Update your server-side logic to handle events from the managed sandbox endpoints.

> See [event behavior](https://docs.stripe.com/stripe-apps/build-backend.md#event-behavior-depends-on-install-mode) to learn more about how the install mode affects event behavior.

### Retrieve signing secrets

For webhooks, also [retrieve the signing secret](https://docs.stripe.com/events/manage-webhook-endpoints.md#check-endpoint-secret) from inside the managed sandbox, and validate the secret in your endpoints.

### Find install links for OAuth apps

You can find your live mode, test mode sandbox, and general sandbox OAuth URLs on the app details page. Your published app in the install links section and the [External testing](https://docs.stripe.com/stripe-apps/test-app.md) section have separate URLs.

Use different redirect URIs for your sandbox install links so that you know which key to use in the [OAuth authorization code exchange](https://docs.stripe.com/stripe-apps/api-authentication/oauth.md#obtain-access-token).

## Test your app in a sandbox

After you’ve updated your app to handle sandbox installs, you can test your app in your own sandbox.

1. From your main account, [create an external test link](https://docs.stripe.com/stripe-apps/test-app.md) for the sandbox-enabled version you just uploaded.

2. Create a new sandbox to test your updated app. Open the new sandbox.

3. In a new browser window visit the external test link you created earlier to install your app.

4. Test your app works as expected installed in a sandbox.

### Validate sandbox API keys and webhook behavior

You can use [Workbench](https://docs.stripe.com/workbench.md) to validate that your sandbox installation works correctly.

- Inside your *test sandbox* where you installed the app, perform some example actions.

- Next, inside your *managed sandbox*, open Workbench.

Use Workbench to inspect your app behavior, including [reviewing API logs](https://docs.stripe.com/workbench/guides.md#view-logs-by-source), and [filtering events](https://docs.stripe.com/workbench/guides.md#filter-events). If you’ve updated your app correctly you can see all the API calls and webhook events for your example actions.

If you don’t see the expected events or responses, double-check you’re inside your managed sandbox. Also check you’ve set up your sandbox-specific webhook endpoints, and that your app is using the correct sandbox API keys as appropriate.

### Submit your app for review

After you enable sandbox support and validate your app works as expected inside a sandbox, you can [submit your app for review](https://docs.stripe.com/stripe-apps/publish-app.md). App sandbox support is verified as part of the [app review process](https://docs.stripe.com/stripe-apps/review-requirements.md) and listed on the details page for your app listing.

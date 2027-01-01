<!-- Source URL: https://docs.stripe.com/stripe-apps/how-stripe-apps-work -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# How Stripe Apps work

Learn how to build apps on Stripe.

Stripe Apps lets you embed custom functionality directly in the Stripe Dashboard and orchestrate the Stripe API. You can build an app to:

- Create and modify Stripe data, such as customer information, orders, and invoices
- Sync Stripe data into other systems
- Customize the Stripe Dashboard or give your app its own Dashboard page

For more examples of what you can build with Stripe Apps, see [Sample apps](https://docs.stripe.com/stripe-apps/sample-apps.md).

The basic components of Stripe Apps:

The basic components of Stripe Apps (See full diagram at https://docs.stripe.com/stripe-apps/how-stripe-apps-work)

```text
[Stripe API] --> [UI extension]
[UI extension] --> [Stripe API]
[Your servers] --> [UI extension]
[UI extension] --> [Your servers]
[Stripe API] -- Get events --> [Your servers]
[Your servers] -- Push data to Stripe --> [Stripe API]
```

Using Stripe Apps, you can create custom apps for your own account, or you can make your apps available to other Stripe users through the [Stripe App Marketplace](https://docs.stripe.com/stripe-apps/distribution-options.md).

Use this guide to learn about the three types of Stripe Apps you can build and where an app’s UI can appear in the Dashboard. It also explains how to use permissions to access the information your app needs.

## Full-stack applications

Most Stripe Apps have two components:

- A front-end component in the Stripe Dashboard, using *UI extensions* (A set of APIs that allow you to inject user interface elements into the Stripe Dashboard using TypeScript and React)
- A back-end component that’s responsible for saving the state and performing background operations
![The components of a full-stack application](https://b.stripecdn.com/docs-statics-srv/assets/stripe-apps-full-stack-app.2a8251568ced0f8fa10193d8150aad23.png)

The components of a full-stack application

Authentication between an app’s UI and its corresponding back-end services works by using either [OAuth](https://docs.stripe.com/stripe-apps/pkce-oauth-flow.md) or a [shared secret](https://docs.stripe.com/stripe-apps/build-backend.md#authenticate-ui-to-backend).

> When building a full-stack Stripe App, first see [How UI extensions work](https://docs.stripe.com/stripe-apps/how-ui-extensions-work.md) and then [Server-side logic](https://docs.stripe.com/stripe-apps/build-backend.md) as needed.

## Back-end-only applications

You can build a Stripe App without a UI. For example, an app might collect order data from Stripe and send that data to another service for fulfillment.

The components of a back-end-only application:

Components of a back-end only app (See full diagram at https://docs.stripe.com/stripe-apps/how-stripe-apps-work)

```text
[Stripe API] -- Get events --> [Your servers]
[Your servers] -- Push data to Stripe --> [Stripe API]
```

For more information on what you can do with the back end of your app, see [Server-side logic](https://docs.stripe.com/stripe-apps/build-backend.md).

## Front-end-only applications

You can build an app that extends the Stripe Dashboard and doesn’t include any additional back-end functionality. A Stripe app can consist solely of a *UI* (A set of APIs that allow you to inject user interface elements into the Stripe Dashboard using TypeScript and React). With UI extensions, you create a custom UI and control how and [where it appears](https://docs.stripe.com/stripe-apps/how-stripe-apps-work.md#where-your-app-appears) in the Stripe Dashboard.
![The components of a frontend-only application](https://b.stripecdn.com/docs-statics-srv/assets/stripe-apps-frontend-only-app.f8a4611260e353f1d19028ad5efda70f.png)

The components of a front-end-only application

Front-end-only applications using UI extensions are a good choice if:

- Your application doesn’t need to communicate with a back-end service.
- Your application only needs to communicate with the Stripe API on behalf of a user signed in to the Stripe Dashboard.
- Your application uses an OAuth provider to authenticate users and interact with other services.

For more information, see [How UI extensions work](https://docs.stripe.com/stripe-apps/how-ui-extensions-work.md).

## Where your app appears in the Dashboard 

Full-stack and front-end-only apps both use UI extensions to add UI to the Dashboard. The app type determines where your code runs, not where your UI appears. The [viewport](https://docs.stripe.com/stripe-apps/reference/viewports.md) you assign to each view determines where it appears. Most views appear in one of these places:

- **App drawer**: The view opens next to the current Dashboard page. On a details page, such as a customer’s details page, your view can access that page’s Stripe object if your app has the required [permissions](https://docs.stripe.com/stripe-apps/how-stripe-apps-work.md#application-permissions). Use the drawer to add context and actions to an existing Stripe workflow.
- **Full page**: The `stripe.dashboard.fullpage` viewport gives your app its own Dashboard page, which users open from the left navigation. With [routing](https://docs.stripe.com/stripe-apps/routing.md), each view gets its own URL path, so users can bookmark and share views such as overviews, lists, and details pages.
- **Settings page**: The `settings` viewport shows a [SettingsView](https://docs.stripe.com/stripe-apps/components/settingsview.md) on your app’s settings page, where users configure your app.

An app can appear in more than one place. For example, a drawer view on a customer’s details page can link to that customer’s record in your full-page app. To choose where your app appears, see [Design your app](https://docs.stripe.com/stripe-apps/design.md#available-surfaces). To build a full-page app, see [Full-page apps](https://docs.stripe.com/stripe-apps/patterns/full-page-apps.md).

## Stripe Apps limitations

### Connected Account access

When a Connect platform installs an app, the app has access to the data of the platform. It doesn’t have access to the data of the platform’s connected accounts, and can’t make API calls on behalf of those connected accounts.

If the connected account installs the app directly, the app has full functionality. Only certain connected accounts have the ability to install apps, such as accounts with access to the full Stripe Dashboard (including [Standard accounts](https://docs.stripe.com/connect/standard-accounts.md)) or through [Embedded Stripe Apps](https://docs.stripe.com/stripe-apps/embedded-apps.md).

### Install an app in the developer’s account

When a developer installs an app in the same account they used to create it, Stripe doesn’t create a `Connection` object between the developer and installer. As a result, Stripe doesn’t send Connect webhooks for the installed app.

To reproduce the webhook behavior of installations on connected accounts, the developer must configure webhooks for their own account. Stripe also doesn’t apply `Connection` permission grants to the app because the developer already has all the requested permissions in their account. If the app uses [restricted API key authentication](https://docs.stripe.com/stripe-apps/api-authentication/rak.md), Stripe still creates a restricted API key for the installation. That key has only the permissions that the app requests.

## Application permissions

All Stripe Apps, regardless of type, require explicit permission to access data. These permissions fall into two categories:

- Stripe permissions, which determine what Stripe objects the application can read and write
- Third-party permissions, which determine what other services have access to a user’s Stripe data

The *app manifest* (In a Stripe App, the app manifest is a stripe-app.json file in your app's root directory. It defines your app's ID, views, permissions, and other essential properties) stores the Stripe and third-party permissions granted to an app.

### Stripe permissions

Before an app can access any Stripe data, you must grant permission for that data to the app. See a complete list of all [permissions](https://docs.stripe.com/stripe-apps/reference/permissions.md).

Permissions apply in several ways:

- Apps can listen for *webhook events* (A configurable endpoint that executes when it receives certain event notifications from an event destination) on a Stripe object only if they have permission to read the object.
- Apps can make Stripe API calls only if that API grants permission to the application.
- When an app calls a Stripe API from a UI extension, both the app and the signed-in user must have permission to access the API.

UI extensions call the Stripe API on behalf of the signed in user. The app can’t access data or perform actions that the signed in user can’t also do. If the signed in user has permissions that the app didn’t request, the app is still unable to read or write that data. However, if the app has permissions that the signed in user doesn’t have, the app can still perform the action, if the app has permission to do so. In this case, the backend service is responsible for checking the user’s permissions.

### Third-party services

Stripe Apps must also explicitly list the URLs for any non-Stripe services that could potentially receive Stripe data.

In UI extensions, accessible URLs are enforced by applying a Content Security Policy (CSP). This policy causes any `fetch` call to fail unless it’s explicitly listed in the *app manifest* (In a Stripe App, the app manifest is a stripe-app.json file in your app's root directory. It defines your app's ID, views, permissions, and other essential properties).

### Granting permissions

The *app manifest* (In a Stripe App, the app manifest is a stripe-app.json file in your app's root directory. It defines your app's ID, views, permissions, and other essential properties) stores all permissions for an application. To grant permissions to a specific Stripe object or back-end service, use the `stripe apps grant` command before you upload the app. For more information, see a list of all [permissions](https://docs.stripe.com/stripe-apps/reference/permissions.md).

## See also

- [Create an app](https://docs.stripe.com/stripe-apps/create-app.md)
- [Stripe App CLI reference](https://docs.stripe.com/stripe-apps/reference/cli.md)
- [How UI extensions work](https://docs.stripe.com/stripe-apps/how-ui-extensions-work.md)
- [Server-side logic](https://docs.stripe.com/stripe-apps/build-backend.md)
- [Authentication flows](https://docs.stripe.com/stripe-apps/pkce-oauth-flow.md)

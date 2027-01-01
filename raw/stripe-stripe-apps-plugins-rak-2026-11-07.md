<!-- Source URL: https://docs.stripe.com/stripe-apps/plugins/rak -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Migrate a plugin to a RAK app

Learn how to migrate your plugin to RAK authentication through Stripe Apps.

Use this guide to migrate your existing plugin to a Stripe App that uses Restricted API Keys (RAKs) for authentication, also known as a RAK App. For more information about RAKs, see [Customize API access with restricted API keys](https://docs.stripe.com/keys-best-practices.md#limit-access).

Previously, Stripe allowed plugins to request the standard API keys of a user to integrate with their products. As of September 30, 2024, Stripe requires all plugin developers to adopt secure authentication methods (restricted API Key, OAuth 2.0, or Stripe Connect) to protect users against fraud. All existing and new plugin developers must use one of these secure authorization methods. Migrating your plugin to a RAK app meets this requirement.

## Before you begin

- Review [Migrate a plugin to Stripe Apps or Stripe Connect](https://docs.stripe.com/stripe-apps/plugins/decide-migration.md).
- If you use Stripe Connect and want to migrate an existing plugin through Stripe Apps, you must create a new Stripe account. Currently, a Stripe account with Connect enabled can’t publish an app.
- You can only create one public app per account. If your account already has a public app and you want to publish another one, you must create a new Stripe account. You can still create multiple private apps in tandem with the public app on the same account.

## Install the Stripe CLI plugin

1. Sign in to the [Stripe Dashboard](https://dashboard.stripe.com).
2. If you haven’t already, install the Stripe CLI and log in using the same account.
   Install the Stripe CLI with [npm](https://www.npmjs.com/):

   ```bash
   npm install -g @stripe/cli@latest
   ```

   After installation, log in to your Stripe account:

   ```bash
   stripe login
   ```

   After you install the CLI, you can also install [agent tooling](https://docs.stripe.com/cli/agent/setup), or set up [autocompletion](https://docs.stripe.com/cli/completion).

   > For more installation options for Windows, macOS, Linux, and Docker, see the [Stripe CLI readme](https://github.com/stripe/stripe-cli#installation) on GitHub.

3. Verify that you’re using CLI version 1.12.4 or newer. You can check by running:
   ```bash
   stripe version
   ```
If your Stripe CLI version is older than 1.12.4, [update to the latest Stripe CLI version](https://docs.stripe.com/cli/upgrade).
4. Verify that [Node.js](https://nodejs.org/) is installed by running:
   ```bash
   node -v
   ```
Stripe Apps requires Node.js version `>=14`. We recommend using an [Active LTS version](https://nodejs.org/en/about/previous-releases) (18 or later). If you don’t have Node.js installed, [download and install it](https://nodejs.org/en/download/). You can manage your app’s dependencies with NPM or Yarn. If you plan to [publish your app to the App Marketplace](https://docs.stripe.com/stripe-apps/publish-app.md), there are additional restrictions:
   - You must have an [activated account](https://docs.stripe.com/get-started/account/set-up.md).
   - You can’t publish an app on a Connect enabled Stripe account.

## Develop your app

1. Install the Stripe Apps CLI plugin: To start building a Stripe app, install the Stripe Apps CLI plugin:

   ```bash
   stripe plugin install apps
   ```

   If you already have the `apps` plugin installed, verify that you’re on version `1.19.0` or later.

   ```bash
   stripe apps -v
   # apps version 1.19.0
   ```

   If you need to upgrade the `apps` plugin, run:

   ```bash
   stripe plugin upgrade apps
   ```

2. Create your app using our template:

   ```bash
   stripe apps create <app-name> --template restricted-api-key-app
   ```

   - When naming your app, Stripe prohibits the following terms: Authenticator, RAK, Generator, RAK Auth, App, Generator App, Stripe.
   - If you’re developing an app for a third-party service, use this naming convention: [App Functionality] by [Developer Name]. For example, Hubspot Sync by Boomi, Analytics Pro by DataWiz, or Invoice Manager by PayFlow.

3. Add all the [permissions](https://docs.stripe.com/stripe-apps/reference/permissions.md) that your app requires.

4. Edit your [app settings page](https://docs.stripe.com/stripe-apps/app-settings.md). If you use the template above, Stripe automatically creates a settings view. Add instructions or links to your own documentation on the settings page for your users to reference when they set up your app.

5. [Upload your app](https://docs.stripe.com/stripe-apps/upload-install-app.md). After you upload your RAK app, you can’t change the [API authentication method](https://docs.stripe.com/stripe-apps/api-authentication.md).

## Test your app

In the Dashboard, test the restricted API key on your own account:

1. Install your app in a general sandbox using the path for its distribution type:
   - **Private app**: Use the Stripe CLI to log in to the sandbox and upload the app. Then, in the sandbox Dashboard, go to [Created apps](https://dashboard.stripe.com/test/apps/created), select your app, open the **Versions** tab, and click **Install** or **Change version**.
   - **Public app**: [Enable general sandbox support](https://docs.stripe.com/stripe-apps/enable-sandbox-support.md), upload the updated app to your live account, and [create an external test link](https://docs.stripe.com/stripe-apps/test-app.md) for that version. Open a general sandbox, then visit the external test link to install the app in that sandbox.
2. View your [installed apps](https://dashboard.stripe.com/settings/apps), and click your recently installed app.
3. From the app settings page, click **View API keys**. Copy this secret key to test your integration.

For a public app, test your app with other live accounts before you publish it. Use the external testing feature to invite up to 25 users to test your app on their accounts:

1. From the [Developer’s Dashboard](https://dashboard.stripe.com/developers) > [Apps](https://dashboard.stripe.com/apps), select the app you want to test externally.
2. On the app’s details page, click the **External test** tab, and click **Get Started**.
   - If you don’t see this tab, verify if you’ve selected public distribution from **Create a release**.
3. Complete the following fields to configure external testing (which you can edit at any time):
   - **Link access**: Choose whether anyone can install the app using the link or to restrict to invited users only.
   - **Version**: Select a version for users to install. Changing the version updates all current users to the new version.
4. Click the invite link to copy and send it to your users so they can install the app on their account. These users must have Apps administrator rights to install the app. After a user installs the test version of your app, all members of the account can use it.

For more information about external testing, see [Test your app externally](https://docs.stripe.com/stripe-apps/test-app.md).

## Publish and distribute your app

To publish your app to the Stripe App Marketplace:

1. [Submit your app for review](https://docs.stripe.com/stripe-apps/publish-app.md#submit-app-for-review).
2. After we approve it, [publish your app](https://docs.stripe.com/stripe-apps/publish-app.md#app-review-decision-and-publication) to the Stripe App Marketplace.

To distribute your app:

1. View your [installed apps](https://dashboard.stripe.com/settings/apps), and click the app you want to distribute. On the app’s details page, click the **Settings** tab.
2. Copy the [install link](https://docs.stripe.com/stripe-apps/install-links.md) for your app. Any user who clicks this link is directed to the install flow for your app.
3. Consistently use the same install link across your product and in user communications. Some examples to consider include:
   - Update your documentation to instruct users to install the Stripe RAK app. Your users must copy and paste the restricted API key into your website or plugin configuration.
   - Add the install link to your plugin onboarding to help users install the app and copy the restricted API key more easily.
   - Use the install link in email communications with users to help them update their existing installations.

## Migrate your existing users

After you migrate your plugin to a Stripe App, you must migrate your existing users. The approach might vary depending on how you usually interact with your users, but here are some general guidelines that apply to most plugins:

1. Notify your users. Inform your existing users to update their connection to Stripe using your install link by email, within your plugin’s UI, using in-product notifications, in release notes, or any other communication method.
2. Update API Keys. After a user installs your app and provides their new restricted API key, delete their previous secret API key.
3. Track user migration progress. If possible, track the progress of user migrations. Follow up with users who haven’t migrated to ensure a smooth transition over time.

## Optional: Monitor and improve the health of your app

You can explore and implement the following actions to proactively improve the health of your app:

- To promote your app, consider joining the [Stripe Partner Ecosystem](https://docs.stripe.com/partners.md) as part of the [Apps Track](https://docs.stripe.com/partners/apps.md). All app developers are eligible to join the partner program, and apps that achieve certain milestones can unlock additional partner benefits as they grow.
- To extend the Stripe Dashboard and provide customized functionality for your users, [Build a UI Extension](https://docs.stripe.com/stripe-apps/how-ui-extensions-work.md).
- Track your [App Analytics](https://docs.stripe.com/stripe-apps/analytics.md) to gain insights into the performance of your App Marketplace listing, including user installation metrics.

## Optional: Configure payments

If you’re building an app that helps users process payments, review these guidelines:

### Securely collect payment details 

Stripe users are subject to [PCI compliance](https://stripe.com/guides/pci-compliance), which specifies how to securely store, process, and transmit credit card data. Businesses face penalties for non-compliance or potential breaches.

Because you’re making API calls on behalf of a Stripe user, you must transmit credit card data securely using client-side tokenization. Customers submit their personal information through their web browser or mobile app directly to Stripe, and in return, Stripe sends a simple token to you. This allows your users to securely collect card details without sensitive data ever touching their server.

If your plugin includes a client-side payment form in the browser, we recommend that you use either:

- [Stripe Elements](https://docs.stripe.com/payments/elements.md): A set of prebuilt UI components for building your web checkout flow. It’s available as a feature of [Stripe.js](https://docs.stripe.com/js.md), our foundational JavaScript library for building payment flows.
- [Stripe Checkout](https://docs.stripe.com/payments/checkout.md): A low-code payment integration that creates a customizable form for collecting payments. You can embed Checkout directly in your website or redirect customers to a Stripe-hosted payment page.

Both of these options provide client-side tokenization.

If your plugin only operates in a back-end environment, include a note in your documentation asking users to tokenize payment details using Elements or Checkout. Tokenization helps Stripe users process as safely as possible on our platform.

### Add the Express Checkout Element 

The [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md) provides a single integration for accepting payments through one-click payment buttons, including Apple Pay, Google Pay, Link, or PayPal. This integration allows you to display multiple buttons at the same time. Customers see different payment buttons depending on what their device and browser combination supports.

### Enable multiple payment methods 

Stripe supports multiple payment methods, aside from credit cards. To learn more about payment methods, see [Payment methods](https://docs.stripe.com/payments/payment-methods/overview.md).

The [Payment Methods API](https://docs.stripe.com/payments/payment-methods.md) enables your users to collect payments using additional payment methods (for example, Alipay, iDEAL, Sofort). You can add these [payment methods](https://docs.stripe.com/payments/payment-methods.md#supported-payment-methods) using one integration path.

### Verify that HTTPS is enabled 

If your plugin presents a payment form in a web browser, it must check that the form is being served over HTTPS. We require our users to enable HTTPS. Present a clear error to your user if they’re not properly secured.

The following example shows how to verify whether your users have HTTPS enabled:

```javascript
// This example uses Express
const express = require('express');
const app = express();

app.get('/', function(request, response) {
 if (!request.secure) {
   // Present an error to the user
 }
});


app.listen(3000);
```

If your plugin has a front-end component, check whether HTTPS is being used from the browser. For example, using JavaScript:

```javascript
// This example checks for HTTPS from the browser
if (window.location.protocol !== "https:") {
 // Present an error to the user
}
```

## See also

- [Migrate a plugin to Stripe Apps or Stripe Connect](https://docs.stripe.com/stripe-apps/plugins/decide-migration.md).
- [Migrate a plugin to an OAuth app](https://docs.stripe.com/stripe-apps/plugins/oauth.md)

<!-- Source URL: https://docs.stripe.com/stripe-apps/create-app -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Getting started with Stripe Apps

Learn the basics of app development by building, previewing, and updating a Stripe app.

Build a [full-page](https://docs.stripe.com/stripe-apps/patterns/full-page-apps.md) “Hello, world!” sample app with a *UI extension* (A set of APIs that allow you to inject user interface elements into the Stripe Dashboard using TypeScript and React) in the Stripe Dashboard.

## Use a coding agent 

The Stripe Apps skill helps your coding agent scaffold, build, preview, and test a Stripe app using Stripe’s latest guidance. [Install Stripe’s agent skills](https://docs.stripe.com/skills.md), then start a new agent session in the directory where you want to create your app and use this prompt:

```bash
Use the Stripe Apps skill to build a full-page Stripe app, then walk me through how to preview and test it.
```

You can also follow the step-by-step guide below.

## Before you begin

> **Developing an app when you have an existing Stripe extension**
> 
> If you have an existing *Connect* (Connect is Stripe's solution for multi-party businesses, such as marketplace or software platforms, to route payments between sellers, customers, and other recipients) extension, see [Migrate to Stripe Apps](https://docs.stripe.com/stripe-apps/migrate-connect-extension.md).

1. [Sign in to the Stripe Dashboard](https://dashboard.stripe.com), or [create an account](https://dashboard.stripe.com/register/stripe_apps).

2. [Install the Stripe CLI](https://docs.stripe.com/cli/install). If you already have it installed, verify that you’re using version 1.52.0 or newer by running:

   ```bash
   stripe version
   ```

   If your version is older than 1.52.0, [update the Stripe CLI](https://docs.stripe.com/cli/update).

3. Log in to the Stripe CLI by running:

   ```bash
   stripe login
   ```

   Follow the prompts to log in to your Stripe account or a sandbox.

   - **Private apps**: Select the account or sandbox where you want to install and test your app.
   - **Public apps**: For live publication, select your live account. After uploading, you can share an external testing link with live or sandbox accounts, provided your app supports sandbox installs. Uploading from a supported sandbox is also supported, and restricts external testing to other sandbox or test-only accounts.

   For upload prerequisites and installation instructions, see [Upload and install your Stripe App](https://docs.stripe.com/stripe-apps/upload-install-app.md).

4. Verify that [Node.js](https://nodejs.org/) is installed by running:

   ```bash
   node -v
   ```

   Stripe Apps requires Node.js version `>=22`. We recommend using an [Active LTS version](https://nodejs.org/en/about/previous-releases) (22 or later). If you don’t have Node.js installed, [download and install it](https://nodejs.org/en/download/).

5. Install [pnpm](https://pnpm.io/installation). Stripe Apps uses pnpm as the package manager:

   ```bash
   brew install pnpm
   ```

   Verify the installation:

   ```bash
   pnpm --version
   ```

If you plan to [publish your app to the App Marketplace](https://docs.stripe.com/stripe-apps/publish-app.md), there are additional restrictions:

- You must have a [live Stripe account](https://docs.stripe.com/get-started/account/set-up.md), with a verified email address and business details.
- A [Connect platform account](https://docs.stripe.com/connect.md) can’t publish an app on the Stripe Marketplace.

If you’re authoring an [extension](https://docs.stripe.com/extensions/how-extensions-work.md), make sure you have:

| Prerequisite | Setup |
| --- | --- |
| [Stripe account](https://docs.stripe.com/get-started/account/set-up.md) | If the feature you want to use is in private preview, [request access](https://docs.stripe.com/stripe-apps/create-app.md#scripts_preview). |
| [Stripe CLI](https://docs.stripe.com/cli.md) v1.52.0 or later, logged into your account | `stripe version` to check. [Install](https://docs.stripe.com/cli/install) or [update](https://docs.stripe.com/cli/update) if needed. |
| A [sandbox](https://docs.stripe.com/sandboxes.md) (recommended for first-time setup) | Create one in the Dashboard if you don’t have one. |
| [Node.js](https://nodejs.org) v22 or later | `node --version` |
| [pnpm](https://github.com/pnpm/pnpm/releases) v10 or later | `pnpm --version` |
| [Stripe Apps CLI plugin](https://docs.stripe.com/stripe-apps/create-app.md#install-stripe-apps-cli) v1.19.0 or later | `stripe plugin install apps` then confirm with `stripe apps -v` |
| Generate plugin v0.11.5 or later | Confirm with `stripe generate --version` |

## Install the Stripe Apps CLI plugin

To start building a Stripe app, install the Stripe Apps CLI plugin:

```bash
stripe plugin install apps
```

If you already have the `apps` plugin installed, verify that you’re on version `1.19.0` or later.

```bash
stripe apps -v
# apps version 1.19.0
```

If you already have the `apps` plugin installed, we recommend upgrading to the latest version by running:

```bash
stripe plugin upgrade apps
```

## Verify the Generate CLI plugin version

The Generate plugin adds code-generation commands to the Stripe CLI. Use `stripe apps create` to create your app’s initial project and configuration. The Apps plugin provides commands to develop, preview, and upload your app.

The Generate plugin installs automatically the first time you run a `stripe generate` command. Verify that you’re on version `0.11.5` or later.

```bash
stripe generate --version
# generate version 0.11.5
```

If you already have the `generate` plugin installed, we recommend upgrading to the latest version by running:

```bash
stripe plugin upgrade generate
```

## Create an app

By default, `stripe apps create` uses the `full-page` template, which creates a [full-page app](https://docs.stripe.com/stripe-apps/patterns/full-page-apps.md). To create an app with views in the Dashboard drawer instead, add `--template hello-world`.

1. Build the basic structure of your “Hello, world!” app:

   ```bash
   stripe apps create helloworld
   ```

2. Follow the prompts by entering the following information:

   - **ID**: You can accept the auto-generated app ID or customize one. This is how Stripe identifies your app. Your [app ID](https://docs.stripe.com/stripe-apps/reference/app-manifest.md?manifestVersion=manifest-v2#schema) must be globally unique.
   - **Display name**: Enter a display name. This is the name your Dashboard displays for your app. You can always change the name later.

Stripe Apps supports only React 18. Make sure any dependency you install is compatible with React 18. For details, see [How UI extensions work](https://docs.stripe.com/stripe-apps/how-ui-extensions-work.md#apps-cant-control-the-react-version).

### What the full-page template creates

The template creates an app with a `stripe.dashboard.fullpage` view and a few sample pages that use [routing](https://docs.stripe.com/stripe-apps/routing.md) to link to each other. To see how the pages connect, start with the routes in `src/routes.tsx`.

After you [start the development server](https://docs.stripe.com/stripe-apps/create-app.md#preview-app), open the app from **Apps** in the left navigation of the Dashboard.

## Preview your app

You can run your app locally, update it, and preview your changes in the Dashboard:

1. Go into the `helloworld` directory:

   ```bash
   cd helloworld
   ```

2. To preview your app, start your local development server:

   ```bash
   stripe apps start
   ```

3. Press **Enter** to open your browser.

   > Use a [browser that supports the Stripe Dashboard](https://docs.stripe.com/dashboard/basics.md). Safari doesn’t support the Dashboard. For more updates, see the [GitHub issue tracking browser support](https://github.com/stripe/stripe-apps/issues/146).

4. Click **Continue** to preview your app in your Stripe account:
![Screenshot of enabling preview mode](https://b.stripecdn.com/docs-statics-srv/assets/enable_app_preview.9be301c77a2465afc6bce1eaa55f8770.png)
   
   Enable app preview
![Hello World app](https://b.stripecdn.com/docs-statics-srv/assets/helloworld_app.31ac5a493dde81354f31d7c77673e83b.png)
   
   Your app in the Dashboard

[Enable local network access](https://docs.stripe.com/stripe-apps/enable-local-network-access.md) before viewing your app.

## Build your app

While you’re previewing your app in the Dashboard, the local development server enables real-time updates on your app:

1. Keep the Stripe Dashboard open and your development server running. Change the title in `src/pages/Home/OverviewTab.tsx`, then save the file to see the updated title in your app.

2. In the same file, remove the leading `<` from the `<OverviewPage>` opening tag. Save the file to see the resulting error:
![Hello World error](https://b.stripecdn.com/docs-statics-srv/assets/helloworld_error.10c50db7e81c11dc73631e9968fd76a0.png)
   
   You can resolve the error in the Stripe Dashboard, your browser developer tools, or the Stripe CLI.

3. To stop the development server, **Ctrl+C** from your command line.

Your sample app is complete. Next, start adding more features to your Stripe app.

## See also

- [Build a UI extension](https://docs.stripe.com/stripe-apps/build-ui.md)
- [Add server-side logic](https://docs.stripe.com/stripe-apps/build-backend.md)
- [Distribution options](https://docs.stripe.com/stripe-apps/distribution-options.md)

### Interested in the preview of new app components and capabilities?

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/stripe-apps/create-app" \
  -d '{"email": "EMAIL", "preview": "stripe_apps_private_preview"}'
```

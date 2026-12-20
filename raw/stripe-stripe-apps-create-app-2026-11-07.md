<!-- Source URL: https://docs.stripe.com/stripe-apps/create-app -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Getting started with Stripe Apps

Learn the basics of app development by building, previewing, and updating a Stripe app.

In this guide, build a “Hello, world!” sample app with a *UI extension* (A set of APIs that allow you to inject user interface elements into the Stripe Dashboard using TypeScript and React) on the Customer details page in the Stripe Dashboard.

## Use a coding agent 

The Stripe Apps skill helps your coding agent scaffold, build, preview, and test a Stripe app using Stripe’s latest guidance. [Install Stripe’s agent skills](https://docs.stripe.com/skills.md), then start a new agent session in the directory where you want to create your app and use this prompt:

```bash
Use the Stripe Apps skill to build a "Hello, world!" Stripe app that displays a UI extension on the Customer details page. Guide me through previewing and testing it.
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
If your version is older than 1.52.0, [upgrade the Stripe CLI](https://docs.stripe.com/cli/upgrade).
3. Log in to the Stripe CLI by running:
   ```bash
   stripe login
   ```
Follow the prompts to select the same Stripe account you’re using in the Dashboard.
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

- Your account must be [activated](https://docs.stripe.com/get-started/account/set-up.md), with a verified email address and business details.
- A Connect platform account can’t publish an app on the Stripe Marketplace.

If you’re authoring an [extension](https://docs.stripe.com/extensions/how-extensions-work.md), make sure you have:

| Prerequisite | Setup |
| --- | --- |
| [Stripe account](https://docs.stripe.com/get-started/account/set-up.md) with access to the extensions private preview | If you don’t have access, [sign up](https://docs.stripe.com/stripe-apps/create-app.md#signup) for early access. |
| [Stripe CLI](https://docs.stripe.com/cli.md) v1.52.0 or later, logged into your account | `stripe version` to check. [Install](https://docs.stripe.com/cli/install) or [upgrade](https://docs.stripe.com/cli/upgrade) if needed. |
| A [sandbox](https://docs.stripe.com/sandboxes.md) (recommended for first-time setup) | Create one in the Dashboard if you don’t have one. |
| [Node.js](https://nodejs.org) v22 or later | `node --version` |
| [pnpm](https://github.com/pnpm/pnpm/releases) v10 (v11 isn’t supported) | `pnpm --version` |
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

The Generate plugin adds code-generation commands to the Stripe CLI. Use `stripe generate app` to create your app’s initial project and configuration. The Apps plugin provides commands to develop, preview, and upload your app.

The Generate plugin installs automatically the first time you run a `stripe generate` command. Verify that you’re on version `0.11.5` or later:

```bash
stripe generate --version
# generate version 0.11.5
```

If you already have the `generate` plugin installed, we recommend upgrading to the latest version by running:

```bash
stripe plugin upgrade generate
```

## Create an app

1. Build the basic structure of your “Hello, world!” app:

   ```bash
   stripe generate app helloworld
   cd helloworld
   ```

2. Follow the prompts by entering the following information:

   - **ID**: You can accept the auto-generated app ID or customize one. This is how Stripe identifies your app. Your [app ID](https://docs.stripe.com/stripe-apps/reference/app-manifest.md#schema) must be globally unique.
   - **Display name**: Enter a display name. This is the name your Dashboard displays for your app. You can always change the name later.

### App directory file structure

| File path | Description |
| --- | --- |
| `src/views/` | Directory for your TypeScript files that create UI elements in the Stripe Dashboard, also known as *views* (A view is a React component that creates UI extensions in the Stripe Dashboard). |
| `src/views/App.tsx` | The sample *view* (A view is a React component that creates UI extensions in the Stripe Dashboard) that the Customer details page renders in the Stripe Dashboard. |
| `src/views/App.test.tsx` | The test file for the functionality of the `App.tsx` view. |
| `stripe-app.json` | The *app manifest* (In a Stripe App, the app manifest is a stripe-app.json file in your app's root directory. It defines your app's ID, views, permissions, and other essential properties) file that describes how your app integrates with the Stripe platform. |
| `package.json` | The file that contains metadata specifically to handle app dependencies. |
| `yarn.lock` | The auto-generated file that lists the current versions of app dependencies. |
| `jest.config.ts` | The configuration file to run test files. |
| `images.d.ts` | The type declaration for supporting image files in your Stripe app. |
| `tsconfig.json` | The configuration file for compiling TypeScript files. |
| `.eslintrc.json` | The configuration file for linting TypeScript files. |
| `.vscode/extensions.json` | The file that contains recommended VS Code extensions. |
| `.gitignore` | The file that tells git to ignore certain files or folders. |

Stripe Apps only supports React 17. Make sure any dependency you install is compatible with this version. For more information see [How UI extensions work](https://docs.stripe.com/stripe-apps/how-ui-extensions-work.md#apps-cant-control-the-react-version).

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
![Screenshot of enabling preview mode](https://b.stripecdn.com/docs-statics-srv/assets/enable_app_preview.7d71712d107d581e0a25a4ebaf71484e.png)
   
   Enable app preview
![Hello World app](https://b.stripecdn.com/docs-statics-srv/assets/helloworld_app.7b1588ce22f93f72ab2ecd07c44dd041.png)
   
   Your app in the Dashboard

[Enable local network access](https://docs.stripe.com/stripe-apps/enable-local-network-access.md) before viewing your app.

## Build your app

While you’re previewing your app in the Dashboard, the local development server enables real-time updates on your app:

1. In your `Home.tsx` file, change the title while you keep the Stripe Dashboard page open and your development server running. Save the file to see your changes in your app.

2. In the same file, remove `>` from the `</ContextView>` closing tag, and save the file to see an error:
![Hello World error](https://b.stripecdn.com/docs-statics-srv/assets/helloworld_error.ee7aeea9d33b54f1e17b108f61741e97.png)
   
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

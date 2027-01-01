<!-- Source URL: https://docs.stripe.com/extensions/scripts/build-prorations-extension -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Create a prorations extension with a script

Define custom prorations logic for Stripe Billing by writing a script.

Use the [prorations extension point](https://docs.stripe.com/billing/scripts/prorations.md) to customize how Stripe Billing prorates mid-cycle subscription changes. You write a script in TypeScript and package it in a [Stripe App](https://docs.stripe.com/stripe-apps.md). The steps to create and upload your app also apply to other [extension points that support scripts](https://docs.stripe.com/extensions/extension-points.md).

### Request private preview access to proration calculations

Use this form only to customize proration calculations with the billing.prorations extension point. You can use extension points in public preview without signing up.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/extensions/scripts/build-prorations-extension" \
  -d '{"email": "EMAIL", "preview": "scripts_preview"}'
```

## Before you begin

Before you start creating an extension, make sure that you have:

| Prerequisite | Setup |
| --- | --- |
| [Stripe account](https://docs.stripe.com/get-started/account/set-up.md) | If the feature you want to use is in private preview, [request access](https://docs.stripe.com/extensions/scripts/build-prorations-extension.md#scripts_preview). |
| [Stripe CLI](https://docs.stripe.com/cli.md) v1.52.0 or later, logged into your account | `stripe version` to check. [Install](https://docs.stripe.com/cli/install) or [update](https://docs.stripe.com/cli/update) if needed. |
| A [sandbox](https://docs.stripe.com/sandboxes.md) (recommended for first-time setup) | Create one in the Dashboard if you don’t have one. |
| [Node.js](https://nodejs.org) v22 or later | `node --version` |
| [pnpm](https://github.com/pnpm/pnpm/releases) v10 or later | `pnpm --version` |
| [Stripe Apps CLI plugin](https://docs.stripe.com/stripe-apps/create-app.md#install-stripe-apps-cli) v1.19.0 or later | `stripe plugin install apps` then confirm with `stripe apps -v` |
| Generate plugin v0.11.5 or later | Confirm with `stripe generate --version` |

### npm packages used by extensions

Your extension workspace uses these packages from the `@stripe` scope on [npm](https://www.npmjs.com/). You get `extensibility-sdk` and other packages automatically when you run `stripe generate extension` to create an extension. Additional packages are added as you create extensions and custom objects.

| Package | Purpose |
| --- | --- |
| [@stripe/extensibility-sdk](https://www.npmjs.com/package/@stripe/extensibility-sdk) | Core runtime, standard library, and extension interfaces |
| [@stripe/extensibility-dev-tools](https://www.npmjs.com/package/@stripe/extensibility-dev-tools) | CLI tools for workspace and schema generation |
| [@stripe/extensibility-eslint-plugin](https://www.npmjs.com/package/@stripe/extensibility-eslint-plugin) | Linting rules for extensions |
| [@stripe/extensibility-script-build-tools](https://www.npmjs.com/package/@stripe/extensibility-script-build-tools) | Build plugin for extension dispatch |
| [@stripe/extensibility-custom-objects](https://www.npmjs.com/package/@stripe/extensibility-custom-objects) | Custom object decorators and runtime |
| [@stripe/extensibility-custom-objects-tools](https://www.npmjs.com/package/@stripe/extensibility-custom-objects-tools) | Custom object build tooling |
| [@stripe/extensibility-api-objects](https://www.npmjs.com/package/@stripe/extensibility-api-objects) | Stripe API type definitions |
| [@stripe/extensibility-test-helpers](https://www.npmjs.com/package/@stripe/extensibility-test-helpers) | Testing utilities |
| [@stripe/extensibility-language-server](https://www.npmjs.com/package/@stripe/extensibility-language-server) | IDE language server |
| [@stripe/extensibility-tool-utils](https://www.npmjs.com/package/@stripe/extensibility-tool-utils) | Shared internal utilities |
| [@stripe/extensibility-jsonschema-tools](https://www.npmjs.com/package/@stripe/extensibility-jsonschema-tools) | JSON Schema generation tooling |

## Create an app

Extensions are packaged within [Stripe Apps](https://docs.stripe.com/stripe-apps.md). If you don’t already have an app, create one to contain your extension:

```shell
stripe generate app helloworld
cd helloworld
```

This creates the app with the workspace layout needed for extension development. Follow the prompts by entering the following information:

- **ID**: Accept the auto-generated app ID or create a custom one. Stripe identifies your app using this ID. Your [app ID](https://docs.stripe.com/stripe-apps/reference/app-manifest.md?manifestVersion=manifest-v2#schema) must be globally unique. You can [change its ID](https://docs.stripe.com/stripe-apps/change-app-id.md) after uploading it.
- **Display name**: Enter a display name. This is the name the Dashboard displays for your app. You can change the name later.

### App directory file structure

| Path | Description |
| --- | --- |
| `stripe-app.yaml` | The [app manifest file](https://docs.stripe.com/stripe-apps/reference/app-manifest.md?manifestVersion=manifest-v2) that describes how your app integrates with the Stripe platform. |
| `package.json` | The workspace root file that contains orchestration scripts (for example, `pnpm -r build`). |
| `pnpm-workspace.yaml` | The file that declares workspace packages. |
| `tsconfig.json` | The root TypeScript configuration file. |
| `tsconfig.base.json` | The shared TypeScript base configuration. |
| `vitest.config.mts` | The Vitest configuration covering `extensions/*` packages. |
| `eslint.config.mts` | The ESLint configuration for the workspace. |
| `ui/` | The UI extension workspace. |
| `ui/package.json` | The file that contains metadata and dependencies for the UI extension. |
| `ui/tsconfig.json` | The TypeScript configuration for the UI extension. |
| `ui/jest.config.*` | The configuration file to run UI test files. |
| `ui/src/views/` | Directory for your TypeScript files that create UI elements in the Stripe Dashboard, also known as *views* (A view is a React component that creates UI extensions in the Stripe Dashboard). |
| `extensions/` | A directory for script extensions, with one subdirectory per extension. |
| `extensions/<extension-id>/` | A directory named after your extension ID. |
| `extensions/<extension-id>/package.json` | The file that contains metadata and dependencies for the extension. |
| `extensions/<extension-id>/src/` | The source directory for your extension logic. |
| `custom-objects/` | The directory for custom object definitions. |
| `shared/` | An optional directory for shared inner-libraries. |
| `.gitignore` | The file that tells git to ignore certain files or folders. |

You can delete the `custom-objects/` workspace if your app doesn’t define custom objects, and the `ui/` workspace if your app doesn’t have Dashboard UI views. The build tools look for each feature in a fixed location, so if you add a feature later, put it in the expected path:

- Script extensions in `extensions/<extension-id>/`
- Custom object definitions in the `custom-objects/` workspace
- Dashboard views in `ui/src/views/`

#### Migrate an existing app

If you have an existing app created with `stripe apps create`, migrate it first:

```shell
cd my-existing-app
stripe apps migrate
```

After migration, you’ll see both `stripe-app.json` and `stripe-app.yaml`. The YAML file is [the manifest file](https://docs.stripe.com/stripe-apps/reference/app-manifest.md?manifestVersion=manifest-v2) and is now the source of truth.

## Generate the extension

Generate an extension from your app directory. The command takes the extension point ID, an extension identifier, and the implementation type:

```shell
stripe generate extension billing.prorations my-proration script
```

> To list all valid extension point IDs for generating a different extension type, run `stripe generate info extension-point-ids`.

Generating the extension adds the following folders and files to your app directory:

- `extensions/`: A folder with a subdirectory named after your extension ID.
  - `src/index.ts`: Your extension’s entry point. Exports a default class that implements the extension point methods.
  - `src/index.test.ts`: Starter unit tests.
- `stripe-app.yaml`: An updated [app manifest](https://docs.stripe.com/stripe-apps/reference/app-manifest.md?manifestVersion=manifest-v2) with the extension metadata.

The app file structure looks like this:

```
your_app_directory/
├── extensions/
│   └── my-proration/
│       ├── src/
│       │   ├── index.ts                    # Script implementation
│       │   ├── index.test.ts               # Tests
│       │   └── custom_input.schema.json    # Custom input JSON Schema
│       ├── generated/
│       │   ├── config.schema.json          # Generated config schema
│       │   └── config.ui.json              # Generated config UI schema
│       ├── eslint.config.mts
│       ├── package.json
│       ├── tsconfig.json
│       └── tsconfig.build.json
├── custom-objects/                          # Custom data types (optional)
├── ui/                                      # UI extensions (optional)
├── tools/
│   └── test.mts                            # Cross-workspace test runner
├── stripe-app.yaml
├── package.json
├── eslint.config.mts
├── vitest.config.mts
└── pnpm-workspace.yaml
```

You implement your extension by editing files in the extension’s `src/`. Run `pnpm build`, `pnpm lint`, and `pnpm test` from the app root directory to compile, typecheck, and run unit tests across all workspaces.

Files in `generated/` are auto-generated from your extension’s `Config` TypeScript interface when you run `pnpm build`. They control the Dashboard configuration UI for the extension installer. Don’t edit these files directly, modify your `Config` interface and rebuild instead.

The `generate` command also creates a `custom-objects/` workspace for defining custom data types. See [Custom objects](https://docs.stripe.com/custom-objects.md) for details. You can leave this workspace empty if you don’t use custom objects.

The `ui/` workspace is for building [UI extensions](https://docs.stripe.com/stripe-apps.md). You can leave it empty if your app only uses script extensions.

The root `pnpm test` command runs `tools/test.mts`, which discovers and runs tests across all workspaces, using vitest for extensions and jest for UI views.

## Write your custom logic

Before you write your custom logic, change into your extension directory and use `pnpm run dev` to watch for file changes and catch lint or test failures:

```shell
cd extensions/my-proration           # Replace with your extension directory name
pnpm run dev
```

Enter `Ctrl+C` to quit the dev watcher when you’re done. You can set breakpoints in your IDE and debug both tests and extension logic, just like any other TypeScript project. Stripe runs the static analysis for you when you build or upload an app.

From your extension folder, open `src/index.ts`. This file contains stubbed methods with JSDoc annotations and links to relevant documentation. Replace the placeholder with your custom logic:

Your extension must conform to the interface defined by the [extension point](https://docs.stripe.com/extensions/extension-points.md). All arguments are passed by value. When you implement your custom logic, drop the underscore on any argument you reference.

Stripe provides three arguments at runtime:

- `request`: Input data for the method. The type varies by extension point and method. For example, `OverrideProrationDatesInput` for the `overrideProrationDates` method of `billing.prorations`.
- `context`: Execution context for the current run, including which account is executing, whether it’s live mode, and the current clock time.
- `config`: Your custom configuration values. Define the `MyProrationsConfig` type to capture any values a script requires from your users. See [Define configuration](https://docs.stripe.com/extensions/scripts/build-prorations-extension.md#define-configuration) to add fields with validation.

## Define configuration

Define configuration fields that your users set in the Stripe Dashboard when they use your extension. Add properties to your config interface with TSDoc annotations to control labels, validation, and field types. Stripe turns your TypeScript types into JSON schemas in `generated/config.schema.json` when you build or upload your app.

You can use standard TypeScript types like `string`, `number`, and `boolean`. For Stripe-specific types like `MonetaryAmount`, `Percent`, `Decimal`, and `Timestamp`, import them from `@stripe/extensibility-sdk`. For more details on the configuration lifecycle and supported data types, see [Define configuration](https://docs.stripe.com/extensions/scripts/define-config-and-schemas.md).

## Optional: Test your custom logic

Stripe builds and validates your app automatically when you upload it, so local testing is optional. However, running tests locally catches errors faster and avoids repeated upload cycles.

Add tests for your custom logic in the `src/index.test.ts` file, located in your extension’s directory. These tests run your extension’s custom logic in your local environment before you upload and run it on Stripe. If you’re already running `pnpm run dev`, you’re alerted to test failures automatically. Otherwise, run tests directly from your app’s root directory:

```shell
# Go to app's root directory
cd ../..
pnpm test
```

## Optional: Build

Stripe builds your app automatically during upload, so a local build is optional. Building locally first lets you catch compilation errors and type issues without waiting for the upload process.

From your app’s root directory, build your app locally before uploading. If the build fails, see [Script runtime behavior](https://docs.stripe.com/extensions/scripts/build-prorations-extension.md#script-runtime-behavior) for unsupported operations.

```shell
pnpm build
```

## Upload

Verify that you’re logged into the intended account from the Stripe CLI and the Dashboard. We recommend using a sandbox:

```shell
stripe login
```

This opens the Stripe Dashboard for authentication.

From your app’s root directory, upload your app’s source code to Stripe:

```shell
stripe apps upload
```

```
You are about to upload your app to Testing

Name:     Acme Billing App
ID:       com.example.acme-billing-app
Version:  0.0.1

✔ Built files
✔ Packaged files for upload
✔ Uploaded
🌐 Stripe needs to process your files before this version can be installed.
```

To see your upload, click **Enter**. (You can also go to **Apps** > [Created apps](https://dashboard.stripe.com/test/apps/created) in the Dashboard and click your app’s name and open the **Versions** tab.) When the review status is **Approved**, click **Install** and select where to install the app.

The installation location depends on where you uploaded the app:

- If you uploaded the app to live mode, you can install it in any sandbox.
- If you uploaded the app to a sandbox, you can install it in the same sandbox and in live mode.
  - To install the app in another sandbox: switch to the other sandbox by using `stripe login` and upload and install the app there.

Update the app and extension version numbers as needed. To update an extension version, you must also update the app version. Stripe recommends [semantic versioning](https://semver.org/). App uploads to live accounts might require additional review by Stripe. To iterate faster, use a sandbox.

#### Upload status

After you upload your app, the **Status** field on the details page for [Created apps](https://dashboard.stripe.com/apps/created) displays values such as the following:

- **Processing**: Stripe is processing your app before this version can be installed.
- **In review**: Stripe is reviewing your app.
- **Changes requested**: Click **Changes requested** to see the details. Resolve the changes in your app code, then upload your app again.

If your script extension requires additional review, Stripe completes the initial review within two business days. Approval can take longer if Stripe requests changes or your app requires further review, especially if you upload to a live account.

To receive review emails, enable **Review decisions on apps you publish** under **Account updates** in your [communication preferences](https://dashboard.stripe.com/settings/communication-preferences#account). Approval emails have the subject `{app_name} {app_version} is ready to test`. Emails requesting changes have the subject `Changes requested for {app_name} {app_version}`.

## Install the app

Wait for Stripe to finish processing and reviewing your app before installing it, including for sandbox testing. Check the review status under **Versions** for your app in [Created apps](https://dashboard.stripe.com/apps/created). If Stripe requests changes, update your code and upload the app again. Live-mode installation requires approval to run on production traffic, even if your script is already approved for sandbox testing.

To [install the app](https://docs.stripe.com/stripe-apps/upload-install-app.md), open **Versions** for your app and click **Install** or **Change version**. Select the version you want to install, then confirm your selection. After the installation finishes, open **Details**. The installed version appears under **Version installed in this account** for live mode or **Version installed in this sandbox** for a sandbox.

To install your own private app programmatically instead, use the [App Install API](https://docs.stripe.com/api/apps/installs/create.md). Set `channel` to `private_test` for a sandbox or `private_live` for live mode, matching the mode of your API key. The API targets the newest upload that has finished processing. Script review requirements apply to API installation as well as Dashboard installation.

## Activate the extension

Activate your extension in [Billing customizations](https://docs.stripe.com/billing/scripts/configure.md).

## Handle runtime errors

In most cases, catch errors and provide fallback behavior. Throwing an exception halts the entire code execution associated with the script, so only throw when no other option exists.

## Observe script runs

You can [monitor and debug script runs](https://docs.stripe.com/extensions/scripts/monitor-and-debug.md) in Workbench and configure notifications for failures.

Use [Workbench](https://docs.stripe.com/workbench.md) to see the details of script runs, such as run ID, input and output arguments, and whether any errors occurred. For more information, see [View extension run details](https://docs.stripe.com/workbench/guides.md#view-extension-runs).

To receive notifications when an extension run fails, subscribe to the [v2.extend.extension_run.failed](https://docs.stripe.com/api/v2/core/events/event-types.md?api-version=2026-07-29.preview#v2_event_types-v2.extend.extension_run.failed) event. Set up an [event destination](https://docs.stripe.com/events/set-up-events.md) that subscribes to this event. You can also trigger a [Workflow](https://docs.stripe.com/workflows.md) from this event.

## Script runtime behavior 

Most [TypeScript](https://www.typescriptlang.org/docs/handbook/intro.html#get-started) features work on Stripe’s runtime, but the following patterns aren’t available. The build and upload steps catch these automatically:

- Code evaluation such as `eval()` or `new Function()`.
- Timer functions such as `setTimeout()`, `setInterval()`, and `setImmediate()`.
- The `WeakMap`, `WeakSet`, `WeakRef`, `FinalizationRegistry`, `performance`, `WebAssembly`, `SharedArrayBuffer`, and `Atomics` globals.
- Global scope access through `global` or `globalThis`.
- Process APIs such as `process.exit()` or `process.env`.
- Embedded API keys or secrets. Use the [Stripe secret store](https://docs.stripe.com/stripe-apps/store-secrets.md) to manage sensitive values.
- Network access APIs such as `fetch()`. Use `endpointFetch()` to [invoke endpoints from a script](https://docs.stripe.com/extensions/invoke-endpoints.md).

You can call `console.log()` and other `console` methods, but they don’t produce output. Linting warns about them instead of failing the build. Use [Workbench](https://docs.stripe.com/workbench.md) to view the input, output, and error details for each run.

Stripe doesn’t currently support third-party libraries as dependencies.

## See also

- Learn [how extensions work](https://docs.stripe.com/extensions/how-extensions-work.md).
- Review [distribution options](https://docs.stripe.com/stripe-apps/distribution-options.md) to share your app.
- Learn how to [store secrets](https://docs.stripe.com/stripe-apps/store-secrets.md) for authorization.

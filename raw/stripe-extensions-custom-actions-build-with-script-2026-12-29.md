<!-- Source URL: https://docs.stripe.com/extensions/custom-actions/build-with-script -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Build a custom action with a script

Create a workflow action using TypeScript on Stripe's managed runtime.

This guide describes how to build a custom action for [Stripe Workflows](https://docs.stripe.com/workflows.md) using a script. Scripts run TypeScript on Stripe’s managed runtime. Stripe handles secret storage and egress authentication for external API calls.

The example in this guide builds a “Send email” action that calls an external email service when a workflow triggers. The action uses dynamic forms to let users select an audience, template, and segment at configuration time.

## Before you begin

Before you begin, read [how custom actions work](https://docs.stripe.com/extensions/custom-actions/how-custom-actions-work.md) to understand the methods, schemas, and runtime behavior that apply to all custom actions regardless of implementation type.

Also, make sure that you have:

| Prerequisite | Setup |
| --- | --- |
| [Stripe account](https://docs.stripe.com/get-started/account/set-up.md) | Set up your account before using the Stripe CLI. |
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

Generate a custom action extension from your app directory. The command takes the following arguments:

- **Extension point ID**: Specifies the type of [extension point](https://docs.stripe.com/extensions/extension-points.md#available-extension-points) to generate (`extend.workflows.custom_action`).
- **Extension identifier**: An identifier you provide (`send-email`).
- **Implementation type**: Specifies whether the extension is a [script or a remote function](https://docs.stripe.com/extensions/how-extensions-work.md#choose-an-implementation-type) (`script`).
- **Display name**: The label that appears for the extension (`--name "Send email"`).

```shell
stripe generate extension extend.workflows.custom_action send-email script --name "Send email"
```

This generates a complete workspace with TypeScript configuration, linting, testing, and a starter script implementation:

```
your_app_directory/
├── extensions/
│   └── send-email/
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

## Grant the required permission

Custom actions require the `workflow_custom_action_run_write` permission. This grants your extension access to workflow run data, including values from earlier steps that you can pass into your action’s `execute` method. Users who install your app must accept this permission before using it.

> #### Generate the extension first
> 
> Run the permission grant after [generating the extension](https://docs.stripe.com/extensions/custom-actions/build-with-script.md#generate-extension). The `stripe generate extension` command resets the permissions in `stripe-app.yaml`.

Grant the permission using the CLI:

```shell
stripe apps grant permission workflow_custom_action_run_write \
  "Runs custom actions in workflows and accesses data from earlier workflow steps"
```

This adds the permission under `declarations.stripe_api_access` in your app manifest `stripe-app.yaml`:

```yaml
declarations:
  stripe_api_access:
    permissions:
      - permission: workflow_custom_action_run_write
        purpose: Runs custom actions in workflows and accesses data from earlier workflow steps
```

The `declarations.stripe_api_access` section controls which Stripe API permissions your app requests at install time. Users who install your app see these permissions and must accept them.

## Define the manifest

Open `stripe-app.yaml` and configure your extension. The manifest declares the extension, its methods, endpoints for external API calls, and schema file locations.

The `generate` command creates a minimal manifest without an `endpoints` section. If your script calls external APIs via `endpointFetch()`, add the `endpoints` section manually as shown below:

```yaml
id: 'com.example.send-email-app'
name: 'Send email'
version: '0.0.1'
declarations:
  distribution_type: private
  sandbox_install_compatible: true
extensions:
  - id: "send-email"
    name: "Send email"
    interface_id: "extend.workflows.custom_action"
    version: "0.0.1"
    script:
      type: typescript
      content: "extensions/send-email/src/index.ts"
    endpoints:
      - id: "email_api"
        type: custom_http
        # For private apps uploaded to a live account, replace
        # managed_sandbox with live, test, or both:
        # live:
        #   url: "https://api.emailservice.com"
        #   purpose: "Fetch templates and send email"
        #   auth:
        #     type: "header"
        #     header_name: "X-Api-Token"
        #     secret_name: "email_api_token"
        # test:
        #   url: "https://api-test.emailservice.com"
        #   purpose: "Fetch templates and send email"
        #   auth:
        #     type: "header"
        #     header_name: "X-Api-Token"
        #     secret_name: "email_api_token"
        managed_sandbox:
          url: "https://api-sandbox.emailservice.com"
          purpose: "Fetch templates and send email"
          auth:
            type: "header"
            header_name: "X-Api-Token"
            secret_name: "email_api_token"
    methods:
      execute:
        implementation_type: "script"
        custom_input:
          input_schema:
            type: "json_schema"
            content: "extensions/send-email/src/custom_input.schema.json"
          ui_schema:
            type: "jsonforms"
            content: "extensions/send-email/src/custom_input.ui.schema.json"
        custom_output:
          output_schema:
            type: "json_schema"
            content: "extensions/send-email/src/custom_output.schema.json"
      get_form_state:
        implementation_type: "script"
        errors:
          - code: setup_required
            message: "This app requires additional setup. Visit the app settings page to complete configuration."
```

The manifest has two distinct schema sections under each extension:

- `methods.execute.custom_input`, the fields that appear in the workflow builder when a user configures this action step. You define these in `custom_input.schema.json`.
- `configuration`, app-level config set by the installer. This is auto-generated from your extension’s `Config` TypeScript interface via `gen-schemas` during `pnpm build`. Don’t edit the generated files directly.

### Endpoint environments

Each endpoint can define URLs for different environments. Stripe calls the appropriate URL based on the mode of the account where the app is installed.

| Key | Environment | Description |
| --- | --- | --- |
| `live` | Live mode | Called when the app is installed on a live account. |
| `test` | Test mode | Called when the app is installed on an account using legacy test mode. |
| `managed_sandbox` | Sandbox | Called when the app is installed on a sandbox account. Sandboxes are the modern replacement for legacy test mode. |

The example defines a private app for upload to a sandbox account, so it only includes an active `managed_sandbox` definition. For a private app uploaded to a live account, use `live`, `test`, or both, and omit `managed_sandbox`. Private apps can’t combine definitions for sandbox and live accounts in the same upload.

Public apps can define all three environments on the same endpoint. To make a public app available in sandboxes, set `sandbox_install_compatible: true` in the `declarations` section and add a `managed_sandbox` definition to every endpoint. Each endpoint can also define `live`, `test`, or both. This setting doesn’t allow a private app upload to mix sandbox definitions with live or test definitions.

### Endpoints and egress

The `endpoints` section declares the external services your script calls. Each endpoint specifies:

- `id`: A unique identifier you reference from your code.
- `type`: `custom_http` for script egress endpoints.
- `live`, `test`, or `managed_sandbox`: The environment-specific configuration for the external service.
- `url`: The base URL of the external service.
- `purpose`: A human-readable description shown to users during app installation.
- `auth`: How Stripe injects credentials into outgoing requests.

For the `auth` configuration, Stripe retrieves the secret from the [Secret Store](https://docs.stripe.com/stripe-apps/store-secrets.md) and injects it into each request automatically. In this example, Stripe adds the `X-Api-Token` header with the value stored under the `email_api_token` secret name.

You call these endpoints from your script using the global `endpointFetch` function, not `fetch()`, which isn’t available in the script runtime. `endpointFetch` is a global function injected by the Stripe runtime, you don’t import it.

```ts
const res = await endpointFetch({
  endpoint: "email_api", // matches endpoint id in manifest
  path: "/v1/templates", // appended to the endpoint URL
  method: "GET",
});
const data = JSON.parse(res.body!);
```

To use `endpointFetch`, add a matching `endpoints` entry to `stripe-app.yaml`. Stripe automatically injects authentication credentials from the Secret Store. If the endpoint returns a non-2xx response, `endpointFetch` throws an error.

To test code that uses `endpointFetch`, mock it with `withEndpointFetchMock`. See [Test endpoint calls](https://docs.stripe.com/extensions/invoke-endpoints.md#test-endpoint-calls).

See [Invoke endpoints from a script](https://docs.stripe.com/extensions/invoke-endpoints.md) for the full API reference, parameter table, error codes, and auth configuration options.

## Create the schemas

Define the input schema, UI schema, and optionally an output schema for your action. The input schema controls what users configure in the workflow builder. The output schema defines what your action returns to downstream steps.

See [action parameters](https://docs.stripe.com/extensions/custom-actions/how-custom-actions-work.md#action-parameters) for the full schema reference and supported types, and [output values](https://docs.stripe.com/extensions/custom-actions/how-custom-actions-work.md#output-values) for output schema details.

**Input schema** (`custom_input.schema.json`):

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "properties": {
    "audience_id": {
      "type": "string",
      "title": "Audience",
      "description": "Select a mailing list"
    },
    "segment_id": {
      "type": "string",
      "title": "Segment",
      "description": "Target a specific segment within the audience (optional)"
    },
    "template_id": {
      "type": "string",
      "title": "Email Template",
      "description": "Select an email template to use"
    },
    "template_variables": {
      "type": "object",
      "title": "Template Variables",
      "description": "Fill in the merge fields for your selected template"
    }
  },
  "required": ["audience_id", "template_id"],
  "additionalProperties": false
}
```

**UI schema** (`custom_input.ui.schema.json`):

The generate command creates `custom_input.schema.json` (input schema) but not the UI schema. Create `custom_input.ui.schema.json` manually in the same directory, then reference it in your manifest under `methods.execute.custom_input.ui_schema`.

```json
{
  "type": "VerticalLayout",
  "elements": [
    {
      "type": "Control",
      "scope": "#/properties/audience_id",
      "options": { "format": "dynamic_select" }
    },
    {
      "type": "Control",
      "scope": "#/properties/segment_id",
      "options": { "format": "dynamic_select" }
    },
    {
      "type": "Control",
      "scope": "#/properties/template_id",
      "options": { "format": "dynamic_select" }
    },
    {
      "type": "Control",
      "scope": "#/properties/template_variables",
      "options": { "format": "dynamic_schema" }
    }
  ]
}
```

**Output schema** (`custom_output.schema.json`):

If your action produces values that downstream workflow steps should reference, define an output schema. Create `custom_output.schema.json` in the same `src/` directory and reference it in your manifest under `methods.execute.custom_output.output_schema`.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "properties": {
    "messages_sent": {
      "type": "integer",
      "description": "Total number of messages delivered"
    },
    "campaign_id": {
      "type": "string",
      "description": "Unique identifier for the campaign that was sent"
    },
    "delivery_successful": {
      "type": "boolean",
      "description": "Whether all messages were successfully delivered"
    }
  }
}
```

Only fields declared in the output schema are visible to downstream steps. See [output values](https://docs.stripe.com/extensions/custom-actions/how-custom-actions-work.md#output-values) for behavior details.

## Implement get_form_state

The `getFormState` method powers dynamic form behavior in the workflow builder. It’s called on initial form load and whenever the user changes a field value.

See [dynamic forms with get_form_state](https://docs.stripe.com/extensions/custom-actions/how-custom-actions-work.md#dynamic-forms-with-get_form_state) for the full request and response format.

Start with a minimal implementation that returns static options. This compiles, passes tests, and gives you a working baseline:

```ts
import type { Extend, Context } from "@stripe/extensibility-sdk/extensions";

// eslint-disable-next-line @typescript-eslint/no-empty-object-type
interface Config extends Record<string, unknown> {}

export default class SendEmailAction implements Extend.Workflows
  .CustomAction<Config> {
  async getFormState(
    request: Extend.Workflows.CustomAction.GetFormStateRequest,
    _config: Config,
    _context: Context,
  ) {
    return {
      values: request.values ?? {},
      config: {
        audience_id: {
          options: [
            { value: "aud_1", label: "Newsletter subscribers" },
            { value: "aud_2", label: "Trial users" },
          ],
          schema: {},
        },
        segment_id: {
          options: [],
          schema: {},
          disabled: !request.values?.audience_id,
        },
        template_id: {
          options: [
            { value: "tmpl_1", label: "Welcome email" },
            { value: "tmpl_2", label: "Follow-up email" },
          ],
          schema: {},
        },
        template_variables: {
          options: [],
          schema: {},
          hidden: !request.values?.template_id,
        },
      },
      outputConfig: {},
    };
  }

  async execute(
    request: Extend.Workflows.CustomAction.ExecuteCustomActionRequest,
    _config: Config,
    _context: Context,
  ): Promise<Extend.Workflows.CustomAction.ExecuteCustomActionResponse> {
    // Implemented in the next section
    return {};
  }
}
```

After that’s working, replace the hardcoded options with dynamic data from your external service using `endpointFetch()`. The following example shows the full pattern with cascading dropdowns, dependent field clearing, and stale value handling:

> The helper functions below (`fetchAudiences`, `fetchSegments`, `fetchTemplates`, `fetchTemplate`, `formatFieldName`) use `endpointFetch()` to call your external email service through the endpoint declared in the manifest. This code won’t compile until you implement them. See [invoke endpoints from a script](https://docs.stripe.com/extensions/invoke-endpoints.md) for how to make these calls.

```ts
import type { Extend, Context } from "@stripe/extensibility-sdk/extensions";

// eslint-disable-next-line @typescript-eslint/no-empty-object-type
interface Config extends Record<string, unknown> {}

export default class SendEmailAction implements Extend.Workflows
  .CustomAction<Config> {
  async getFormState(
    request: Extend.Workflows.CustomAction.GetFormStateRequest,
    _config: Config,
    _context: Context,
  ) {
    const values = { ...(request.values ?? {}) };

    // Fetch audience options (always populated)
    const audienceOptions = await fetchAudiences();

    // Fetch segments if an audience is selected
    let segmentOptions: Array<{ value: string; label: string }> = [];
    let segmentDisabled = true;
    if (values.audience_id) {
      segmentDisabled = false;
      segmentOptions = await fetchSegments(values.audience_id as string);
    }

    // Fetch templates and build dynamic schema
    const templateOptions = await fetchTemplates();
    let templateSchema: Record<string, unknown> = {};
    let templateHidden = true;
    if (values.template_id) {
      templateHidden = false;
      const tmpl = await fetchTemplate(values.template_id as string);
      if (tmpl) {
        const properties: Record<string, { type: string; title: string }> = {};
        for (const tag of tmpl.mergeVars) {
          properties[tag] = { type: "string", title: formatFieldName(tag) };
        }
        templateSchema = { type: "object", properties };
      }
    }

    // Check for stale saved values
    let newValues = { ...values };

    const audienceValid =
      !values.audience_id ||
      audienceOptions.some((a) => a.value === values.audience_id);

    if (values.segment_id && !segmentOptions.some((s) => s.value === values.segment_id)) {
      newValues.segment_id = undefined;
    }

    if (values.template_id && Object.keys(templateSchema).length > 0) {
      const validKeys = Object.keys(
        (templateSchema as { properties?: Record<string, unknown> })
          .properties ?? {},
      );
      const oldVars = (values.template_variables ?? {}) as Record<
        string,
        unknown
      >;
      const preserved: Record<string, unknown> = {};
      validKeys.forEach((key) => {
        if (oldVars[key] !== undefined) preserved[key] = oldVars[key];
      });
      newValues = { ...newValues, template_variables: preserved };
    }

    return {
      values: newValues,
      config: {
        audience_id: {
          options: audienceOptions,
          schema: {},
          warning: audienceValid ? undefined : "Audience no longer exists.",
        },
        segment_id: {
          options: segmentOptions,
          schema: {},
          disabled: segmentDisabled,
        },
        template_id: {
          options: templateOptions,
          schema: {},
        },
        template_variables: {
          options: [],
          schema: templateSchema,
          hidden: templateHidden,
        },
      },
      outputConfig: {},
    };
  }

  async execute(
    request: Extend.Workflows.CustomAction.ExecuteCustomActionRequest,
    _config: Config,
    _context: Context,
  ): Promise<Extend.Workflows.CustomAction.ExecuteCustomActionResponse> {
    // Implemented in the next section
    return {};
  }
}
```

### Handle errors 

Stripe calls `getFormState` while a user sets up your action in the workflow builder, not during a workflow run. Errors you return appear in the builder so the user can fix the configuration.

- Return an `error` in a field’s `config` entry if a problem affects only one field. This lets users see which field needs attention.
- Return a `warning` for a non-blocking issue, such as a saved value that no longer exists.
- Return a valid form-state response with the other fields’ configuration, including the required `options` and `schema` properties on each entry.

When a problem prevents the entire form from loading (for example, the app requires setup that hasn’t been completed), throw an `Error` with a `code` property that matches an error declared under `get_form_state.errors` in your [manifest](https://docs.stripe.com/extensions/custom-actions/build-with-script.md#define-manifest).

Stripe displays the manifest’s error message in the action configuration drawer. Make that message actionable, such as explaining where to complete setup. Other failures display a generic error message.

```ts
async getFormState(
  request: Extend.Workflows.CustomAction.GetFormStateRequest,
  _config: Config,
  _context: Context,
) {
  const isSetupComplete = await checkSetup();
  if (!isSetupComplete) {
    const err: Error & { code?: string } = new Error('Setup check failed');
    err.code = 'setup_required';
    throw err;
  }
  // ... normal form state logic
}
```

The editor can request form state again when the form loads, values change, or it attempts to recover from a failed request. Don’t assume that a failure means your method won’t be called again. Keep `getFormState` read-only, and perform side effects such as sending emails in `execute` instead.

## Implement execute

The `execute` method runs when the workflow fires. It receives the values the user configured in the form. If your manifest declares an output schema, return `result: "customOutput"` and a `customOutput` object with the values downstream steps can reference.

```ts
async execute(
  request: Extend.Workflows.CustomAction.ExecuteCustomActionRequest,
  _config: Config,
  _context: Context
): Promise<Extend.Workflows.CustomAction.ExecuteCustomActionResponse> {
  const input = request.customInput ?? {};

  // Use endpointFetch to call your external API
  const res = await endpointFetch({
    endpoint: "email_api",
    path: "/v1/send",
    method: "POST",
    body: JSON.stringify({
      audienceId: input.audience_id,
      templateId: input.template_id,
      variables: input.template_variables,
    }),
  });

  const result = JSON.parse(res.body!);

  return {
    result: "customOutput",
    customOutput: {
      messages_sent: result.messages_sent,
      campaign_id: result.campaign_id,
      delivery_successful: result.success,
    },
  };
}
```

Stripe automatically injects the API token from the Secret Store into the request based on the `auth` configuration in your manifest’s `endpoints` section.

### Make side effects idempotent

Because Stripe retries failed actions automatically, design `execute` so that repeating it doesn’t duplicate side effects. Each retry runs the entire method from the beginning, so external API calls that succeeded before the failure can run again.

Use a key that stays the same for the same business operation, such as an identifier from your action’s input. Pass it to downstream APIs that support idempotency, or deduplicate the operation in durable storage. Don’t use `context.id`: it changes on each run of the script, so it doesn’t identify the action across retries.

### Timeouts and retries 

Each call to your `execute` method has a 30-second timeout, including time spent waiting for external API requests. Stripe Workflows automatically calls `execute` again from the beginning after a retryable failure.

Your action doesn’t need its own async job processing. If your work fits within 30 seconds, do it synchronously and return the result. Stripe handles the orchestration, scheduling, and retries around your action. If you return success immediately and kick off background work, you lose the ability to report errors back to the workflow. From the workflow’s perspective, your action succeeded.

#### Which failures are retried

Stripe determines retry behavior from the error reported by the script runtime. Not every unhandled error is retryable. Common outcomes behave as follows. Retry counts exclude the initial attempt and describe repeated failures of the same type.

| Script outcome | Sandboxes | Live mode |
| --- | --- | --- |
| Returns a valid successful result | No retry needed | No retry needed |
| An ordinary unhandled runtime error, or a failure classified as rate-limited, resource-limited, or resource-unavailable. Includes `endpointFetch()` `429` responses, `5xx` responses other than `504`, and network failures. | Up to 3 retries | Up to 80 retries. If every attempt fails, retries span approximately 24 hours. |
| The script exceeds its execution limit or reports a timeout failure. Includes `endpointFetch()` `504` responses and endpoint timeouts. | Up to 3 retries | No fixed limit on the number of retries. Retries can continue for up to 120 days, but might stop earlier. This time limit is subject to change. |
| A failure classified as bad request, unauthorized, not allowed, or not found (permanent failures). Includes `endpointFetch()` `4xx` responses other than `429`. | Not retried | Not retried |
| An extension-defined error marked `retryable: true` in the app manifest | Up to 3 retries | Up to 80 retries. This can take up to approximately 24 hours if every retry is performed. |
| An extension-defined error that isn’t marked retryable | Not retried | Not retried |

#### When retries happen

Stripe uses exponential backoff between attempts. The first retry waits approximately 2 seconds, followed by waits of approximately 5 seconds, 12.5 seconds, and so on. Each wait increases by a factor of 2.5, up to a maximum wait of 20 minutes.

Stripe stops retrying when the action succeeds, encounters a non-retryable failure, exhausts its retry budget, or the workflow ends. If the action still fails, the workflow run fails. To investigate, open the run history in the Dashboard and select the failed step to view its error details. See [Observe a workflow](https://docs.stripe.com/workflows/set-up.md#observe-workflow).

#### Handle external API failures

`endpointFetch()` throws exceptions for non-`2xx` HTTP responses and for network failures. If the error propagates out of `execute`, Stripe retries the entire `execute` method, not the individual request, as described in [Which failures are retried](https://docs.stripe.com/extensions/custom-actions/build-with-script.md#timeouts-and-retries). If you can’t recover from an error, rethrow the original error. Replacing it with a generic error can change retry behavior. If you catch an error and return a valid result, Stripe treats `execute` as successful and doesn’t retry it.

## Set up secret storage

Your script needs access to third-party API tokens. Because each user installing your app has their own account with the external service, you need to:

1. Build a settings UI where users enter their API token after installing your app.
2. Store the token using the [Stripe Apps Secret Store API](https://docs.stripe.com/stripe-apps/store-secrets.md).

The egress system automatically injects the stored secret into your API requests based on the `auth` configuration in your manifest’s `endpoints` section.

For implementation details, see [Store secrets documentation](https://docs.stripe.com/stripe-apps/store-secrets.md).

## Test your extension

Add or extend tests in `index.test.ts`. The tests below work with the minimal compilable example from the [get_form_state section](https://docs.stripe.com/extensions/custom-actions/build-with-script.md#implement-get-form-state):

```ts
import { describe, it, expect } from "vitest";
import SendEmailAction from "./index.js";

describe("send email action", () => {
  const action = new SendEmailAction();

  it("returns form state with audience options on initial load", async () => {
    const request = {
      values: {},
      changedFields: [],
    };

    const result = await action.getFormState(request, {}, {} as any);

    expect(result.config.audience_id.options.length).toBeGreaterThan(0);
    expect(result.config.segment_id.disabled).toBe(true);
    expect(result.config.template_variables.hidden).toBe(true);
  });

  it("enables segments when audience is selected", async () => {
    const request = {
      values: { audience_id: "aud_1" },
      changedFields: [],
    };

    const result = await action.getFormState(request, {}, {} as any);

    expect(result.config.segment_id.disabled).toBe(false);
  });

  it("executes without error", async () => {
    const request = {
      customInput: {
        audience_id: "aud_1",
        template_id: "tmpl_1",
      },
    };

    const result = await action.execute(request, {}, {} as any);

    expect(result).toBeDefined();
  });
});
```

Run tests from the app root directory:

```shell
pnpm test
```

Run `pnpm run dev` from the extension directory for watch mode during development. Run `pnpm build`, `pnpm test`, and `pnpm lint` from the **app root directory** to build and validate the full project.

## Build and upload

Build, lint, and test your app before uploading. If the build fails, see [Script runtime behavior](https://docs.stripe.com/extensions/custom-actions/build-with-script.md#script-runtime-behavior).

```shell
pnpm build
pnpm lint
pnpm test
```

Verify that you’re logged into the intended account from the Stripe CLI and the Dashboard. We recommend using a sandbox:

```shell
stripe login
```

This opens the Stripe Dashboard for authentication.

Upload your app’s source code to Stripe:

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
- **Changes requested**: Stripe has requested changes to your app. Review the issues and resolve them in your local build, then upload your app again.

If your script extension requires additional review, Stripe completes the initial review within two business days. Approval can take longer if Stripe requests changes or your app requires further review. Further review is more likely if you upload to a live account or your app [makes HTTP requests to external endpoints](https://docs.stripe.com/extensions/invoke-endpoints.md).

To receive review emails, enable **Review decisions on apps you publish** under **Account updates** in your [communication preferences](https://dashboard.stripe.com/settings/communication-preferences#account). Approval emails have the subject `{app_name} {app_version} is ready to test`. Emails requesting changes have the subject `Changes requested for {app_name} {app_version}`.

Approval for sandbox testing doesn’t necessarily include approval for production traffic.

## Install and add to a workflow

After you [install the app](https://docs.stripe.com/stripe-apps/upload-install-app.md#install-in-live-mode):

1. Go to [Workflows](https://dashboard.stripe.com/workflows) in the Dashboard.
2. Open an existing workflow or create a new one.
3. Click **Add action**, then find your custom action under **Apps** in the action menu.
4. Configure the action’s parameters using the dynamic form.
5. Publish the workflow.

Your custom action runs as part of the workflow like any built-in Stripe action.

## Test in a sandbox

We recommend testing your custom action in a [sandbox](https://docs.stripe.com/sandboxes.md) before using it in live mode.

1. [Install the app](https://docs.stripe.com/stripe-apps/upload-install-app.md) on a sandbox account.
2. In the sandbox Dashboard, go to [Workflows](https://dashboard.stripe.com/workflows) and create a test workflow using your custom action.
3. Configure the action: verify that dynamic dropdowns populate correctly and field states update as expected.
4. Trigger the workflow and confirm your action executes successfully.
5. Use [Workbench](https://docs.stripe.com/workbench.md) to inspect the script run details, including input and output arguments and any errors.

After your action works in the sandbox, you can install the app on a live account and repeat the same steps to verify.

## Handle runtime errors

Catch an error when you can recover or return a valid fallback. If you can’t recover, let the original error propagate so Stripe can classify the failure and determine whether to retry the entire `execute` method. Catching an error and returning a normal valid result marks the action as successful and prevents workflow retries. See [Timeouts and retries](https://docs.stripe.com/extensions/custom-actions/build-with-script.md#timeouts-and-retries).

## Observe script runs

You can [monitor and debug script runs](https://docs.stripe.com/extensions/scripts/monitor-and-debug.md) in Workbench and configure notifications for failures.

Use [Workbench](https://docs.stripe.com/workbench.md) to see the details of script runs, such as run ID, input and output arguments, and whether any errors occurred. For more information, see [View extension run details](https://docs.stripe.com/workbench/guides.md#view-extension-runs).

To receive notifications when an extension run fails, subscribe to the [v2.extend.extension_run.failed](https://docs.stripe.com/api/v2/core/events/event-types.md?api-version=2026-07-29.preview#v2_event_types-v2.extend.extension_run.failed) event. Set up an [event destination](https://docs.stripe.com/events/set-up-events.md) that subscribes to this event. You can also trigger a [Workflow](https://docs.stripe.com/workflows.md) from this event.

## See also 

- [How custom actions work](https://docs.stripe.com/extensions/custom-actions/how-custom-actions-work.md)
- [Build a custom action with a remote function](https://docs.stripe.com/extensions/custom-actions/build-with-remote-function.md)
- [Extension points](https://docs.stripe.com/extensions/extension-points.md)
- [Invoke endpoints from a script](https://docs.stripe.com/extensions/invoke-endpoints.md)
- [Store secrets](https://docs.stripe.com/stripe-apps/store-secrets.md)

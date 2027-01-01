<!-- Source URL: https://docs.stripe.com/extensions/custom-actions/build-with-remote-function -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Build a custom action with a remote function

Create a workflow action using HTTP endpoints on your own infrastructure.

This guide describes how to build a custom action for [Stripe Workflows](https://docs.stripe.com/workflows.md) using a remote function. Remote functions are HTTP endpoints that you host on your own servers. Stripe calls your endpoints when the action runs, signing each request so you can verify it came from Stripe.

Use remote functions when you need to run logic in your own environment, perform transforms on your servers, or use a language other than TypeScript.

The example in this guide builds a “Send email” action that calls an external email service when a workflow triggers. The action uses dynamic forms to let users select an audience, template, and segment at configuration time.

### Get early access to extensions

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/extensions/custom-actions/build-with-remote-function" \
  -d '{"email": "EMAIL", "preview": "scripts_preview"}'
```

## Before you begin

Before you start, read [how custom actions work](https://docs.stripe.com/extensions/custom-actions/how-custom-actions-work.md) to understand the methods, schemas, and runtime behavior that apply to all custom actions regardless of implementation type.

Also, make sure that you have a server or hosting environment where you can deploy HTTP endpoints and:

| Prerequisite | Setup |
| --- | --- |
| [Stripe account](https://docs.stripe.com/get-started/account/set-up.md) | If the feature you want to use is in private preview, [request access](https://docs.stripe.com/extensions/custom-actions/build-with-remote-function.md#scripts_preview). |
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

Generate a custom action extension from your app directory. The command takes the extension point ID, an extension identifier, the implementation type, and a display name:

```shell
stripe generate extension extend.workflows.custom_action send-email remote-function --name "Send email"
```

This updates the `stripe-app.yaml` manifest with your extension configuration, including placeholder endpoint URLs that you’ll replace with your actual server URLs.

Unlike script extensions, remote function extensions don’t generate TypeScript source files in `src/`. Your implementation lives on your own server. The generate command does create:

- `custom_input.schema.json` for defining the action’s input fields
- `generated/` directory with config schemas (auto-generated from your `Config` interface during `pnpm build`)

The generate command also creates a `custom-objects/` workspace for defining custom data types. See [Custom objects](https://docs.stripe.com/custom-objects.md) for details. You can leave this workspace empty if you don’t use custom objects.

The `ui/` workspace is for building [UI extensions](https://docs.stripe.com/stripe-apps.md). You can leave it empty if your app only uses remote function extensions.

## Grant the required permission

Custom actions require the `workflow_custom_action_run_write` permission. This grants your extension access to workflow run data, including values from earlier steps that your `execute` endpoint receives. Users who install your app must accept this permission before using it.

> #### Generate the extension first
> 
> Run the permission grant after generating the extension. The `stripe generate extension` command resets the permissions in `stripe-app.yaml`.

Grant the permission using the CLI:

```shell
stripe apps grant permission workflow_custom_action_run_write \
  "Runs custom actions in workflows and accesses data from earlier workflow steps"
```

This adds the permission under `declarations.stripe_api_access` in your manifest:

```yaml
declarations:
  stripe_api_access:
    permissions:
      - permission: workflow_custom_action_run_write
        purpose: Runs custom actions in workflows and accesses data from earlier workflow steps
```

The `declarations.stripe_api_access` section controls which Stripe API permissions your app requests at install time. Users who install your app see these permissions and must accept them.

## Define the manifest

Open `stripe-app.yaml` and configure your extension. For remote functions, each method maps to an endpoint URL that Stripe calls.

```yaml
id: "com.example.send-email-app"
name: "Send email"
version: "0.0.1"
declarations:
  distribution_type: private
  sandbox_install_compatible: true
extensions:
  - id: "send-email"
    name: "Send email"
    interface_id: "extend.workflows.custom_action"
    version: "0.0.1"
    endpoints:
      - id: "send_email_execute"
        type: remote_function
        # For private apps uploaded to a live account, replace
        # managed_sandbox with live, test, or both:
        # live:
        #   url: "https://api.example.com/execute"
        # test:
        #   url: "https://api-test.example.com/execute"
        managed_sandbox:
          url: "https://api-sandbox.example.com/execute"
      - id: "send_email_get_form_state"
        type: remote_function
        # For private apps uploaded to a live account, replace
        # managed_sandbox with live, test, or both:
        # live:
        #   url: "https://api.example.com/get_form_state"
        # test:
        #   url: "https://api-test.example.com/get_form_state"
        managed_sandbox:
          url: "https://api-sandbox.example.com/get_form_state"
    methods:
      execute:
        implementation_type: "remote_function"
        endpoint_id: send_email_execute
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
        implementation_type: "remote_function"
        endpoint_id: send_email_get_form_state
        errors:
          - code: setup_required
            message: "This app requires additional setup. Visit the app settings page to complete configuration."
```

### Endpoint environments

Each endpoint can define URLs for different environments. Stripe calls the appropriate URL based on the mode of the account where the app is installed.

| Key | Environment | Description |
| --- | --- | --- |
| `live` | Live mode | Called when the app is installed on a live account. |
| `test` | Test mode | Called when the app is installed on an account using legacy test mode. |
| `managed_sandbox` | Sandbox | Called when the app is installed on a sandbox account. Sandboxes are the modern replacement for legacy test mode. |

The example defines a private app for upload to a sandbox account, so every endpoint only includes an active `managed_sandbox` definition. For a private app uploaded to a live account, use `live`, `test`, or both on every endpoint, and omit `managed_sandbox`. Private apps can’t combine definitions for sandbox and live accounts in the same upload.

Public apps can define all three environments on the same endpoint. To make a public app available in sandboxes, set `sandbox_install_compatible: true` in the `declarations` section and add a `managed_sandbox` definition to every endpoint. Each endpoint can also define `live`, `test`, or both. This setting doesn’t allow a private app upload to mix sandbox definitions with live or test definitions.

## Create the schemas

Define the input schema, UI schema, and optionally an output schema for your action. These are the same regardless of implementation type.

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

If your action produces values that downstream workflow steps should reference, define an output schema. Create `custom_output.schema.json` in the same directory and reference it in your manifest under `methods.execute.custom_output.output_schema`.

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

For remote functions, Stripe sends an HTTP POST to your `get_form_state` endpoint. The request body contains the current form values.

See [dynamic forms with get_form_state](https://docs.stripe.com/extensions/custom-actions/how-custom-actions-work.md#dynamic-forms-with-get_form_state) for the full request and response format.

### Request from Stripe 

```ts
interface GetFormStateRemoteRequest {
  id: string; // Unique call identifier
  type: "get_form_state";
  context: string; // Account ID
  data: {
    values: { [fieldName: string]: any };
  };
}
```

### Verify the signature

Stripe signs every request to your endpoint. Verify the signature before processing:

```js
const stripe = require("stripe")("sk_...");
const endpointSecret = "whsec_...";

app.post(
  "/get_form_state",
  express.raw({ type: "application/json" }),
  (request, response) => {
    const sig = request.headers["stripe-signature"];

    try {
      stripe.webhooks.signature.verifyHeader(request.body, sig, endpointSecret);
    } catch (err) {
      return response.status(400).json({
        code: "unable_to_verify_signature",
        message: err.message,
      });
    }

    const requestBody = JSON.parse(request.body);
    const { values } = requestBody.data;

    // Build form state based on current values
    const result = buildFormState(values);
    response.json(result);
  },
);
```

### Example implementation

```js
function buildFormState(values) {
  // Fetch audience options (always populated)
  const audienceOptions = fetchAudiences();

  // Fetch segments if an audience is selected
  let segmentOptions = [];
  let segmentDisabled = true;
  if (values.audience_id) {
    segmentDisabled = false;
    segmentOptions = fetchSegments(values.audience_id);
  }

  // Fetch templates and build dynamic schema
  const templateOptions = fetchTemplates();
  let templateSchema = {};
  let templateHidden = true;
  if (values.template_id) {
    templateHidden = false;
    const tmpl = fetchTemplate(values.template_id);
    if (tmpl) {
      const properties = {};
      for (const tag of tmpl.mergeVars) {
        properties[tag] = { type: "string", title: formatFieldName(tag) };
      }
      templateSchema = { type: "object", properties };
    }
  }

  // Check for stale saved values
  const audienceValid =
    !values.audience_id ||
    audienceOptions.some((a) => a.value === values.audience_id);

  let newValues = { ...values };
  if (values.segment_id && !segmentOptions.some((s) => s.value === values.segment_id)) {
    newValues.segment_id = undefined;
  }

  // options and schema are required on every field config entry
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
  };
}
```

### Handle errors 

Stripe calls `get_form_state` while a user sets up your action in the workflow builder, not during a workflow run. Errors you return appear in the builder so the user can fix the configuration.

- Return an `error` in a field’s `config` entry if a problem affects only one field. This lets users see which field needs attention.
- Return a `warning` for a non-blocking issue, such as a saved value that no longer exists.
- Return a valid form-state response with the other fields’ configuration, including the required `options` and `schema` properties on each entry.

When a problem prevents the entire form from loading (for example, the app requires setup that hasn’t been completed), return an error object with a `code` that matches an error declared under `get_form_state.errors` in your [manifest](https://docs.stripe.com/extensions/custom-actions/build-with-remote-function.md#define-manifest).

Stripe displays the manifest’s error message in the action configuration drawer. Make that message actionable, such as explaining where to complete setup. Other failures display a generic error message.

```js
if (!isSetupComplete) {
  return response.json({
    error: {
      code: "setup_required",
      message: "Setup check failed"
    }
  });
}
```

The editor can request form state again when the form loads, values change, or it attempts to recover from a failed request. Don’t assume that a failure means your endpoint won’t be called again. Keep `get_form_state` read-only, and perform side effects such as sending emails in `execute` instead.

## Implement execute

The `execute` method runs when the workflow triggers your action. Stripe sends an HTTP POST to your `execute` endpoint with the values the user configured. If your manifest declares an output schema, include a `custom_output` object in your response with the values downstream steps can reference.

### Request from Stripe 

```ts
interface ExecuteRemoteRequest {
  id: string; // Unique call identifier (use as idempotency key)
  type: "execute";
  context: string; // Account ID
  data: {
    custom_input: { [fieldName: string]: any };
  };
}
```

### Implementation with idempotency

Because Stripe retries failed actions automatically, your `execute` endpoint must be idempotent. Stripe sends the same request `id` on every retry, including when your endpoint finished the work but Stripe didn’t receive the response. Use the `id` to deduplicate: store the result, including any `custom_output`, and return it for duplicate requests without repeating the side effect.

```js
// Illustration only. In production, use durable storage and protect
// against concurrent requests with the same id.
const processedRequests = new Map();

app.post(
  "/execute",
  express.raw({ type: "application/json" }),
  (request, response) => {
    const sig = request.headers["stripe-signature"];

    try {
      stripe.webhooks.signature.verifyHeader(request.body, sig, endpointSecret);
    } catch (err) {
      return response.status(400).json({
        code: "unable_to_verify_signature",
        message: err.message,
      });
    }

    const requestBody = JSON.parse(request.body);
    const { id, data } = requestBody;
    const customInput = data.custom_input;

    // Return the original output if this request already completed.
    if (processedRequests.has(id)) {
      return response.json(processedRequests.get(id));
    }

    const result = sendEmail(customInput);
    const output = {
      custom_output: {
        messages_sent: result.messageCount,
        campaign_id: result.campaignId,
        delivery_successful: result.success,
      },
    };

    processedRequests.set(id, output);
    response.json(output);
  },
);
```

## Timeouts and retries

Each call to your `execute` endpoint has a 20-second timeout. Stripe Workflows automatically calls `execute` again after a retryable failure.

Your endpoint doesn’t need its own async job processing. If your work fits within 20 seconds, do it synchronously and return a success or error response. Stripe handles the orchestration, scheduling, and retries around your action. If you return 200 immediately and kick off background work, you lose the ability to report errors back to the workflow. From the workflow’s perspective, your action succeeded.

### Which failures are retried

For responses that don’t include an extension-defined error code, Stripe uses the following behavior. Retry counts exclude the initial attempt and describe repeated failures of the same type.

| Response or failure | Sandboxes | Live mode |
| --- | --- | --- |
| `2xx` with a valid success response | No retry needed | No retry needed |
| `400`, `401`, `403`, or `404` (permanent failures) | Not retried | Not retried |
| `429`, `504`, or a request timeout | Up to 3 retries | No fixed limit on the number of retries. Retries can continue for up to 120 days, but might stop earlier. This time limit is subject to change. |
| Other `4xx` responses, other `5xx` responses, or a connection failure | Up to 3 retries | Up to 80 retries. This can take up to approximately 24 hours if every retry is performed. |

For a permanent failure, return an appropriate non-retryable status, such as `400` for invalid input.

To control retries with your own error codes, declare them under `execute.errors` in your app manifest and return the code in `error.code`. Stripe then ignores the HTTP status. Errors marked `retryable: true` follow the limits in the last row of the table. Other codes, including undeclared ones, aren’t retried.

### When retries happen

Stripe uses exponential backoff between attempts. The first retry waits approximately 2 seconds, followed by waits of approximately 5 seconds, 12.5 seconds, and so on. Each wait increases by a factor of 2.5, up to a maximum wait of 20 minutes.

Stripe stops retrying when the action succeeds, encounters a non-retryable failure, exhausts its retry budget, or the workflow ends. If the action still fails, the workflow run fails. To investigate, open the run history in the Dashboard and select the failed step to view its error details. See [Observe a workflow](https://docs.stripe.com/workflows/set-up.md#observe-workflow).

## Retrieve your signing secret

After you upload your app and Stripe creates the event destinations for your endpoints, retrieve the signing secrets from the Dashboard. Use the signing secret to verify the `stripe-signature` header on incoming requests.

For details on signature verification, see [verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-signature).

## Deploy your endpoints

Deploy your `execute` and `get_form_state` endpoints to your hosting environment. Make sure:

- Both endpoints are reachable at the URLs specified in your manifest.
- Each endpoint verifies the Stripe signature before processing requests.
- The `execute` endpoint responds within 20 seconds.
- The `get_form_state` endpoint responds within 500ms for a good configuration experience.

## Build and upload

Build, lint, and test your app before uploading:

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

1. Make sure your `get_form_state` and `execute` endpoints are running and reachable at the URLs in your manifest.
2. [Install the app](https://docs.stripe.com/stripe-apps/upload-install-app.md) on a sandbox account.
3. In the sandbox Dashboard, go to [Workflows](https://dashboard.stripe.com/workflows) and create a test workflow using your custom action.
4. Configure the action: verify that dynamic dropdowns populate correctly and field states update as expected.
5. Trigger the workflow and confirm your action executes successfully.
6. Use [Workbench](https://docs.stripe.com/workbench.md) to inspect the calls to your endpoints, including request and response payloads and any errors. Select the **Webhooks** tab to see the call history.

After your action works in the sandbox, you can install the app on a live account and repeat the same steps to verify.

## Debug your endpoints

Use Workbench in the Stripe Dashboard to view all calls to your remote function endpoints:

- All calls to your `get_form_state` and `execute` endpoints
- Request and response payloads
- Error rates and response times
- Failed calls with detailed payloads for debugging

Select the **Webhooks** tab in Workbench to see the call history.

## See also

- [How custom actions work](https://docs.stripe.com/extensions/custom-actions/how-custom-actions-work.md)
- [Build a custom action with a script](https://docs.stripe.com/extensions/custom-actions/build-with-script.md)
- [Extension points](https://docs.stripe.com/extensions/extension-points.md)
- [Verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-signature)

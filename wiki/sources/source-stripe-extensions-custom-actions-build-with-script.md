---
title: "Stripe Workflows — Build a custom action with a script"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/extensions/custom-actions/build-with-script"
raw_files:
  - "stripe-extensions-custom-actions-build-with-script-2026-12-29.md"
  - "stripe-extensions-custom-actions-build-with-script-2026-11-07.md"
tags: [stripe, workflows, extensions, stripe-apps, typescript]
---

## December 29, 2026 · Build a custom action with a script

Build a Stripe Workflows custom action in TypeScript on Stripe’s managed runtime. Keep `getFormState` read-only in the workflow builder and perform side effects in `execute` when the workflow fires.

- Generate `extend.workflows.custom_action` as a script before granting `workflow_custom_action_run_write`. Generation resets manifest permissions, and installers must accept the grant. Use declared `endpointFetch()` endpoints and Secret Store credentials for external calls.
- Each `execute` call has 30 seconds including external waits. Retries repeat the whole method, so use a stable business key or durable deduplication. `context.id` changes on each run. Let unrecoverable errors propagate because a valid fallback counts as success.

On November 7, 2026, the guide excluded pnpm 11, said the app ID was fixed after first upload and tied live timeout retries to the active workflow’s lifetime (lines 25, 73, 662). On December 29, 2026, it lists pnpm 10 or later, permits changing the globally unique ID after upload and describes live timeout retries with no fixed count for up to 120 days, possibly less, subject to change (lines 25, 74, 675). November warned that live uploads or external HTTP calls could prolong review (line 796). December specifies initial review within two business days for scripts requiring additional review, allows longer for approval and distinguishes sandbox testing approval from production approval (lines 811–818).

Evidence — [[raw/stripe-extensions-custom-actions-build-with-script-2026-12-29|Build a custom action with a script, December 29]] · December 29 lines 19–27, 47–61, 74–105, 169–175, 269–307, 588–618, 655–688 and 796–818.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Workflows custom actions with managed scripts

The November 7 [[stripe]] guide packages a TypeScript Workflows action in [[stripe-apps|Stripe Apps]] and runs it on Stripe's managed runtime. It lists Stripe CLI 1.52.0+, Apps plugin 1.19.0+, Generate plugin 0.11.5+, Node 22+ and pnpm 10, with pnpm 11 unsupported. A sandbox is recommended for initial setup. Runtime restrictions include no ordinary `fetch()`, process APIs, timers, code evaluation or third-party dependencies. Use declared `endpointFetch()` endpoints and Secret Store injection, and inspect run details in Workbench because console output is unavailable (raw lines 9–60 and 276–304).

### Manifest, permissions and schemas

Generate the `extend.workflows.custom_action` script before granting `workflow_custom_action_run_write`, because generation resets permissions in `stripe-app.yaml`. Installers must accept the grant. Building generates the app-level installer configuration from the `Config` interface. The Workflow step input and UI schema and downstream output schema are separate. An endpoint declaration is needed for external `endpointFetch()` calls. Private sandbox uploads use `managed_sandbox`; private live uploads use `live`, `test` or both without mixing sandbox definitions. Public apps can declare all three, and public sandbox use requires the compatibility flag and `managed_sandbox` on every endpoint (raw lines 100–304 and 306–402).

### Builder and runtime behavior

`getFormState` runs in the builder on initial load and changes, and can rerun after errors. Keep it read-only. Each returned field config requires `options` and `schema`. Use field errors or warnings locally, or throw a manifest-declared code for a form-wide failure. At workflow runtime, `execute` gets the configured input. With an output schema, return `result: "customOutput"` and the `customOutput` object for downstream steps. Downstream steps can see only fields declared in the output schema. (Raw lines 379–402, 404–410 and 577–640.)

The dynamic example has unimplemented helpers and cannot compile as shown. Its execution example sends audience, template and variables but omits the optional segment. The unit tests use a separate minimal example (raw lines 467–469, 607–638 and 688–742).

### Timeout, retries and diagnostics

`execute` has 30 seconds including outbound waits. Retry repeats the whole method. Use a stable business key for downstream idempotency or use durable deduplication. The script's `context.id` changes across runs. Unhandled runtime and resource failures, endpoint 429, non-504 5xx and network failures can get up to three sandbox or 80 live retries; the same counts apply to manifest-declared retryable errors. Timeouts and endpoint 504 get up to three retries in sandbox and have no retry-count limit in live while the workflow is active, subject to its lifetime. Permanent endpoint 4xx other than 429 and nonretryable declared errors stop. Returning a valid fallback counts as success. Let an unrecoverable original error propagate so its classification is preserved (raw lines 642–675 and 823–825).

Install after app approval, then configure and publish the workflow. Updating an extension version also requires updating the app version. The installation-location rules are separate from endpoint declarations. Workbench exposes run ID, inputs, outputs and errors. The captured failed-run notification is `v2.extend.extension_run.failed`, linked at `2026-07-29.preview` (raw lines 744–833).

## Related Pages

- [[stripe-apps#Application Model|Stripe Apps application model]]
- [[source-stripe-extensions-custom-actions-how-custom-actions-work#November 2026 Stripe Workflows custom action contract|Shared custom action contract]]
- [[source-stripe-extensions-custom-actions-build-with-remote-function#November 2026 Workflows custom actions with remote functions|Remote function implementation]]
- [[source-stripe-extensions-invoke-endpoints#November 2026 endpoint invocation from Stripe scripts|Script endpoint invocation]]
- [[source-stripe-billing-scripts-configure#November 2026 Stripe script monitoring and debugging|Script monitoring and debugging]]

## Raw Sources

- [[raw/stripe-extensions-custom-actions-build-with-script-2026-12-29|December 29, 2026 · Build a custom action with a script]]

- [[raw/stripe-extensions-custom-actions-build-with-script-2026-11-07|November 2026 capture]]

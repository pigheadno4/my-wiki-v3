---
title: "Stripe — Define extension configuration, custom input and output"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/extensions/scripts/define-config-and-schemas"
raw_files:
  - "stripe-extensions-scripts-define-config-and-schemas-2026-11-07.md"
tags: [stripe, extensions, workflows, stripe-apps, json-schema]
---

## November 2026 extension configuration and action schemas

The November 7 [[stripe]] guide separates extension activation configuration, Workflows step inputs and values returned at runtime to downstream steps. Billing scripts use activation configuration. Per-step custom input and downstream custom output are specific to the Workflows custom action point (raw lines 9–18, 76–87 and 176–184).

### Activation configuration

Declare configuration in the TypeScript interface in `src/index.ts`. Stripe generates `generated/config.schema.json` during build or upload. The user supplies static values when activating the extension. Stripe passes them to methods in the `config` argument. Types determine Dashboard controls, and TSDoc annotations add validation when the user submits the form (raw lines 20–74).

### Workflow custom input

Declare required `src/custom_input.schema.json` and optionally `src/custom_input.ui.schema.json` under `methods.execute.custom_input` in `stripe-app.yaml`. Without a UI schema, fields render as standard controls. With a UI schema, include a `Control` for every field you want displayed. A `dynamic_select` draws its options from `get_form_state`. The user supplies values when configuring each workflow step, and runtime `execute` receives them in `request.customInput` (raw lines 76–174).

### Workflow custom output

Declare `src/custom_output.schema.json` under `methods.execute.custom_output`. Supported output types are string, boolean, integer, object and arrays of strings, booleans or integers. Return `result: "customOutput"` with a `customOutput` object to send downstream values (raw lines 176–241).

Stripe drops undeclared fields and supplies null for omitted declared fields. Explicit null is valid for any declared type. Returning `{}` or omitting the manifest’s `custom_output` declaration is valid and provides no output values. A type mismatch fails the action with a non-retryable error (raw lines 205–221 and 243–249).

## Related Pages

- [[stripe-apps#Application Model|Stripe Apps application model]]
- [[source-stripe-extensions-custom-actions-how-custom-actions-work#November 2026 Stripe Workflows custom action contract|Workflows custom action contract]]
- [[source-stripe-extensions-custom-actions-build-with-script#November 2026 Workflows custom actions with managed scripts|Managed-script build guide]]
- [[source-stripe-extensions-custom-actions-build-with-remote-function#November 2026 Workflows custom actions with remote functions|Remote function build guide]]

## Raw Sources

- [[raw/stripe-extensions-scripts-define-config-and-schemas-2026-11-07|November 2026 capture]]

---
title: "Stripe — Define extension configuration, custom input and output"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/extensions/scripts/define-config-and-schemas"
raw_files:
  - "stripe-extensions-scripts-define-config-and-schemas-2026-12-29.md"
  - "stripe-extensions-scripts-define-config-and-schemas-2026-11-07.md"
tags: [stripe, extensions, workflows, stripe-apps, json-schema]
---

## December 29, 2026 · Define configuration, custom input, and custom output

Define the Dashboard fields users set when activating a Stripe extension and the values available to its scripts at runtime. Only Workflows custom actions support per-step custom input and output for downstream steps.

Declare configuration in `src/index.ts`. Stripe generates `generated/config.schema.json` at build or upload and passes activation values through `config`. Use `@displayName` for field labels or the form title and `@defaultValue` for optional fields.

- For custom input, reference the required JSON schema and optional UI schema under `methods.execute.custom_input` in `stripe-app.yaml`. A UI schema needs a `Control` for each visible field. Read values from `request.customInput`.
- For downstream values, declare `methods.execute.custom_output` and return a `customOutput` object with `result` set to `"customOutput"`. Stripe drops extra fields and treats missing declared fields as `null`. Explicit `null` is valid for any declared type. A type mismatch fails the action without retry. Returning `{}` or omitting `custom_output` succeeds without output values.

On November 7, 2026, the guide showed `@displayName` in a field example and mentioned a numeric maximum, but its validator table lacked a Number row (lines 41–51, 54–74). On December 29, 2026, it explicitly documents field labels, interface-level form titles, optional-field defaults and `@minimum` and `@maximum` for Number (lines 54–71, 73–88). Activation timing and the Workflows input and output contracts remain unchanged (November 7 lines 20–29, 76–249 and December 29 lines 20–29, 90–263).

Evidence — [[raw/stripe-extensions-scripts-define-config-and-schemas-2026-12-29|Define configuration, custom input, and custom output, December 29]] · December 29 lines 54–85 for Labels and defaults and Supported types for configuration, 90–152 for custom input and 190–263 for custom output.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-extensions-scripts-define-config-and-schemas-2026-12-29|December 29, 2026 · Define configuration, custom input, and custom output]]

- [[raw/stripe-extensions-scripts-define-config-and-schemas-2026-11-07|November 2026 capture]]

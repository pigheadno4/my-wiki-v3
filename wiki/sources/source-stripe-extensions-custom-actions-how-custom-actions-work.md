---
title: "Stripe Workflows — How custom actions work"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/extensions/custom-actions/how-custom-actions-work"
raw_files:
  - "stripe-extensions-custom-actions-how-custom-actions-work-2026-12-29.md"
  - "stripe-extensions-custom-actions-how-custom-actions-work-2026-11-07.md"
tags: [stripe, workflows, extensions, stripe-apps, json-schema]
---

## December 29, 2026 · How custom actions work

Stripe Workflows custom actions can update selected form values through `get_form_state` without clearing omitted fields. Return the full dynamic field `config` on every call and include `outputConfig`, using `{}` when there are no dynamic output schemas.

- Declare `workflow_custom_action_run_write` in `stripe-app.yaml`. Installers must accept it before use. Implement `execute` for runtime and add `get_form_state` for dynamic configuration on initial load and field changes.
- Every field config requires `options` and `schema`, using `[]` and `{}` respectively when inapplicable. Only fields declared in the output schema reach downstream steps.

On November 7, 2026, the `GetFormStateResponse` interface required `values` and showed no `outputConfig` (lines 185–188). On December 29, 2026, it makes `values` optional, specifies that omitted fields retain their values and includes required `outputConfig` for dynamic output schemas (lines 185–189). Both captures require complete dynamic field configuration on every call (November 7 line 286, December 29 line 287).

Evidence — [[raw/stripe-extensions-custom-actions-how-custom-actions-work-2026-12-29|How custom actions work, December 29]] · December 29, 2026, lines 165–193, 208 and 287 under Request format, Response format, Output schema and Best practices.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Stripe Workflows custom action contract

The November 7 [[stripe]] guide describes `extend.workflows.custom_action` for installed [[stripe-apps|Stripe Apps]]. The installer must accept `workflow_custom_action_run_write` for access to workflow run data. The action can be managed TypeScript or a signed remote HTTP function (raw lines 5–25 and 272–282).

### Step configuration and downstream output

The required `execute` method runs with saved step inputs. The optional `get_form_state` runs when the builder first loads the form or values change. Without that method the form is static. The input schema is JSON Schema draft-07. The optional JSONForms UI schema enables dynamic controls and templated strings; without it, the builder uses standard controls derived from field types (raw lines 27–67 and 105–163).

A form-state response returns updated values and a complete config for dynamic fields. Every returned field config needs `options` and `schema`, even when empty. Warnings allow saving; field errors block it. The guide recommends a sub-500 ms response time and declared manifest codes for form-wide blocking errors. Define the optional output with a JSON Schema draft-07. Only declared output fields reach downstream steps. Input and output schemas list string, boolean, integer, object and arrays of string, boolean or integer (raw lines 156–240 and 284–291).

### Execution, implementation and retries

The guide gives a 30-second timeout for scripts and 20 seconds for remote functions. Returning success before background work finishes prevents later workflow-level failure reporting and retries. Its high-level table groups remote 4xx as permanent and 5xx as retryable, and says unhandled script errors retry while a valid returned result succeeds. Use the implementation-specific guides below for finer error classes, retry budgets and manifest-coded errors. For example, the remote implementation guide expressly treats 429 as retryable and lets extension error codes override the HTTP status (common contract raw lines 242–270; remote guide raw lines 539–564).

The shared guide describes a request ID held across retries. The remote guide explicitly exposes that stable ID in its request. The managed script guide separately says not to use the changing `context.id` for idempotency and directs developers to a stable business key or durable deduplication (common contract raw lines 262–264; remote guide raw lines 478–498; managed script guide raw lines 642–650).

Managed TypeScript uses `endpointFetch()` with declared authentication and Secret Store injection. Remote functions verify Stripe's request signature and manage their own hosting, network calls and credential retrieval (raw lines 272–282).

## Related Pages

- [[stripe-apps#Application Model|Stripe Apps application model]]
- [[source-stripe-extensions-custom-actions-build-with-script#November 2026 Workflows custom actions with managed scripts|Managed script implementation]]
- [[source-stripe-extensions-custom-actions-build-with-remote-function#November 2026 Workflows custom actions with remote functions|Remote function implementation]]
- [[source-stripe-custom-objects-apps-and-workflows#Workflow triggers, steps and versions|Custom object and workflow steps]]
- [[source-stripe-api-changelog#April 2026 preview Workflows API invocation|Separate Workflow Invocation API preview]]

## Raw Sources

- [[raw/stripe-extensions-custom-actions-how-custom-actions-work-2026-12-29|December 29, 2026 · How custom actions work]]

- [[raw/stripe-extensions-custom-actions-how-custom-actions-work-2026-11-07|November 2026 capture]]

---
title: "Stripe — Trigger workflows"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/workflows/triggers"
raw_files:
  - "stripe-workflows-triggers-2026-12-29.md"
  - "stripe-workflows-triggers-2026-11-07.md"
tags: [stripe, workflows]
---

## December 29, 2026 · Trigger workflows

Choose one trigger per Stripe workflow. Stripe events supply the event payload, recurring schedules supply no input, and on-demand runs accept custom input from the Dashboard or API.

- Only event triggers support trigger conditions. Recurring intervals range from one hour to one year. Scheduled workflows skip missed runs during deactivation and cannot be invoked manually. Create separate workflows for different trigger types.
- API invocation requires an `active` workflow with a manual trigger and the workflow invoke permission. Supply the configured inputs and use an `Idempotency-Key` to prevent duplicate runs. Check the returned run ID or monitor webhook events for the outcome because acceptance can precede execution.

On November 7, 2026, the invocation error table listed only `not_found` for HTTP 404, and the run-list example used `workflow` and `status` directly in the URL (L270–L273, L308). On December 29, 2026, the table also listed `invalid_object_id` for a missing or invalid workflow ID, and the example used `curl -G` with `workflow[0]` and `status[0]` (L268–L273, L308). Both captures documented filtering by one or more workflow IDs or statuses (L276–L279).

Evidence — [[raw/stripe-workflows-triggers-2026-12-29|Trigger workflows, December 29]] · Trigger types L19–L26, schedule limits and timing L83–L125, API invocation L158–L178, run retrieval and listing L208–L281, idempotency and errors L283–L308, input fields and permissions L310–L341.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how Stripe Workflows started runs from Stripe events, recurring schedules or on-demand Dashboard and API invocations. Each workflow used one trigger, which determined when it ran and what input it received. The guide covered scheduling boundaries, invocation permissions, input validation and asynchronous outcome tracking.

## Key takeaways and detail locators

- Each matching Stripe event started one run with the event payload. Only event triggers supported optional trigger conditions. Scheduled runs had no input data. Using the same logic with different trigger types required separate workflows. L9–L30, L40–L43
- Recurring intervals ranged from one hour to one year. Weekly and monthly schedules defaulted to the start date’s weekday or day of month when no days were selected. Changing frequency reset day selections. Months without a selected date were skipped. **Last day of the month** covered every month. L70–L94
- Schedules followed local time in the selected time zone. Changing zones preserved the clock time. Daylight saving changes skipped nonexistent times and ran repeated times only at their first occurrence. The Dashboard displayed **Next run** in its own configured time zone. L98–L115
- The first run fell on or after the start time. An optional end had to follow the start, and a run exactly at the end still occurred before the workflow became inactive. Deactivation paused runs. Reactivation skipped missed times and resumed at the next scheduled time. Scheduled workflows could not be started manually through the Dashboard or API. L73–L75, L94, L117–L125
- Defining on-demand input fields was optional. A workflow configured for no fields accepted an empty payload. Otherwise, Dashboard users and API callers had to supply required values and follow the configured schema. Invalid values could return HTTP 400 `invalid_workflow_input_parameters`. In public preview, workflow configuration retrieval omitted input schemas. Users could view and configure them in the Dashboard. L144–L160, L305, L312–L326
- `POST /v2/extend/workflows/{id}/invoke` required an `active` workflow with a manual trigger and the workflow invoke permission. The default Workflows role included that permission, and API keys could include or exclude it. Draft, inactive, archived or nonmanual workflows were ineligible. The example supplied `input_parameters` in the JSON body and left the API version unspecified. L160–L177, L306–L308, L339–L341
- API acceptance did not establish successful completion. A run could queue briefly. Callers could monitor webhook events or retrieve `/v2/extend/workflow_runs/{id}` with the returned run ID to check `started`, `succeeded` or `failed`. Failure details included the error message in `status_details.failed`. L180, L210–L220, L249–L264
- The run list returned newest runs first and supported `workflow` and `status` query filters. It omitted `trigger.manual.input_parameters` and `status_details`, which individual run retrieval supplied. L266–L281
- An `Idempotency-Key` prevented duplicate runs. Reusing a key that had already created a run returned the original response for matching input and an error for different input. L283–L285
- Workflows could not receive arbitrary HTTP POST requests as a generic webhook endpoint or start directly from third-party events. A back end could invoke an on-demand workflow by ID to handle external events. Webhook events could report outcomes. L332–L337

## Related

- [[stripe]]
- [[stripe-workflows]]

## Raw Sources

- [[raw/stripe-workflows-triggers-2026-12-29|December 29, 2026 · Trigger workflows]]

- [[raw/stripe-workflows-triggers-2026-11-07|workflows/triggers · 2026-11-07]]

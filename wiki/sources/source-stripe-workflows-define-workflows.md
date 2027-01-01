---
title: "Stripe — How Workflows work"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/workflows/define-workflows"
raw_files:
  - "stripe-workflows-define-workflows-2026-12-29.md"
  - "stripe-workflows-define-workflows-2026-11-07.md"
tags: [stripe, workflows]
---

## December 29, 2026 · How Workflows work

Build a sequential automation in the Stripe Dashboard with one trigger and at least one action. Use list results directly in later steps or conditions, loop over individual items, or pause a run until a selected event occurs for an existing object.

- A **Trigger** wait requires one event for the selected object and a whole-number **Timeout** in minutes, hours, days or weeks from 5 minutes through 90 days. Creation events are excluded. When specific events are available, choose one instead of the omitted generic update event. A matching event supplies its data to later steps. If it fails to arrive before timeout, the step and run fail and later steps are skipped.
- Configured waits total at most 365 days, including trigger timeouts. A wait can end a loop body but cannot end the workflow. Deactivation leaves waiting runs in progress. Confirm **Cancel run** to stop one immediately. Use **Retrieve updated data** and reference the resulting retrieval steps to refresh other values after a wait.

On November 7, 2026, Stripe described list actions within loops and documented duration and target-time waits (L121, L227–L236). On December 29, 2026, it explicitly described list actions anywhere in a workflow, direct use of their results and object-event waits with required timeouts, failure handling and event output (L121, L223–L239). Both captures retained per-item loops, the 365-day combined wait limit and the distinction between deactivation and cancellation (November L219–L221, L234–L236, December L215–L217, L237–L241).

Evidence — [[raw/stripe-workflows-define-workflows-2026-12-29|How Workflows work, December 29]] · Actions L102–L121, Loops L215–L219, Wait L223–L241, Retrieve updated data L245–L252

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how to build sequential automations in the Stripe Dashboard using Workflows. It covered triggers, actions, conditions, loops, waits, Connect account targeting and the lifecycle of workflow configurations and runs.

## Key takeaways and detail locators

- Each workflow required one trigger and at least one action. Workflows sharing an event ran independently. Trigger filters, condition steps and loop controls did not count toward the step count. Actions counted individually, including once per iteration inside a loop. L11–L21, L102
- The guide allowed up to 50 active workflows and 50 active and inactive workflows combined. At the combined limit, another workflow could not be created. Deactivation stopped responses to new triggers and allowed later reactivation. L25–L27
- Each activation saved a numbered configuration version. Restoring a previous version required loading it into the editor and reactivating it. Draft edits left the live version unchanged. L31–L43
- Event triggers supplied the event payload. On-demand runs could receive custom input through the Dashboard or API. Recurring schedules started without input. Only event triggers supported trigger conditions, which had to be satisfied for a run to start. L47, L94–L98, L150–L159
- In the Checkout completion example, funds could be ready for capture or already captured depending on setup. The guide separately described `payment_intent.succeeded` for completed payments including capture and `checkout.session.async_payment_succeeded` and `checkout.session.async_payment_failed` for delayed payment outcomes. L56–L71
- The guide described support for most v1 and v2 events and API actions. Unsupported choices were absent from the Dashboard. **Email a team member** was specific to the visual builder and sent email to internal addresses associated with the Stripe account. L82, L119, L138–L142
- A Connect workflow monitored either platform events or connected account events. Monitoring both required separate workflows. For a connected account event, each action defaulted to the platform account but could target the triggering connected account using the `Stripe-Account` header. Insufficient connected account permissions caused that action to fail at runtime. L86–L90, L125–L134
- Actions operated on the latest object state at execution time. Dynamic references reflected the last retrieval. **Retrieve updated data** added retrieval steps after a wait, and later steps needed to use those results for refreshed values. L113–L115, L238–L247
- A false continuation check stopped the run and marked it successful. Branch conditions were evaluated from left to right, and only the first matching path ran. L180–L186, L213
- A for-each loop ran its actions once per object in a collection, typically supplied by a list action. The guide referred readers elsewhere for supported collections, configuration, failure handling and loop limits. L121, L219–L223
- A duration wait started when the run reached it and accepted whole numbers of minutes, hours, days or weeks from 5 minutes through 90 days. A target time had to be in the future and no more than 90 days ahead. The account time zone was the default. Configured waits totaled at most 365 days per workflow. A wait could end a loop body but could not end the workflow. L227–L234
- Waits worked the same way in sandboxes. Waiting runs continued shortly after the wait ended even if the workflow had been deactivated. Confirming **Cancel run** in the Dashboard stopped a waiting run immediately and prevented incomplete steps from running. L227, L236
- App developers could define custom actions through `extend.workflows.custom_action` as TypeScript scripts in Stripe’s sandbox or remote functions calling their own HTTP endpoints. The guide linked to separate build and deployment instructions. L251–L255

## Related

- [[stripe]]
- [[stripe-workflows]]

## Raw Sources

- [[raw/stripe-workflows-define-workflows-2026-12-29|December 29, 2026 · How Workflows work]]

- [[raw/stripe-workflows-define-workflows-2026-11-07|workflows/define-workflows · 2026-11-07]]

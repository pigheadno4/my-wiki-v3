---
title: "Stripe — Workflows overview"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/workflows"
raw_files:
  - "stripe-workflows-2026-11-07.md"
tags: [stripe, workflows]
---

## Overview

The November 7, 2026 overview described how Stripe Workflows let users build multi-step automations without code in the Dashboard. It covered triggers, workflow runs, Connect support, execution safeguards and monitoring. (L7–L14, L39–L63)

## Key takeaways and detail locators

- Each workflow had one trigger. A Stripe event, recurring schedule or on-demand invocation started a run. Users could invoke workflows from the Dashboard or API with custom input data and review past runs. (L39–L44)
- Trigger conditions could restrict which events started a run. Conditional branches directed subsequent actions, and collection loops applied the same actions to each Stripe object in a list. Apps could supply custom actions that connected to external systems. (L45–L48)
- Connect platforms could use connected account events to trigger workflows and run actions on connected account resources. (L49)
- Separately from collection loops, Workflows allowed recursion once. Further recursion ended the workflow with an error. (L47, L58)
- Workflows automatically retried actions that encountered retriable errors. Idempotency prevented the same request submitted multiple times from running an action more than once. (L59–L60)
- Users could test workflows in isolated sandboxes before going live. The Dashboard showed individual run paths, steps, parameters and errors. Workbench provided deeper developer logs and request details. The documented statuses were `Running`, `Succeeded` and `Failed`. (L50–L51, L61–L63)

## Related

- [[stripe]]
- [[stripe-workflows]]

## Raw Sources

- [[raw/stripe-workflows-2026-11-07|workflows · 2026-11-07]]

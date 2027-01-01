---
title: "Stripe Workflows"
type: concept
category: technology
tags: [stripe, workflows, automation]
---

## Overview

Stripe Workflows lets you build automations in the Dashboard. Start with the event or other trigger that starts a workflow. Then choose actions and define how information passes between steps. Check the relevant guide for access and execution limits.

## Sources

- [[source-stripe-use-stripe-apps-stripe-workflows-slack]] — Stripe Workflows for Slack app guide covering workspace and channel setup, notification actions, sandbox testing and conditional routing examples.
- [[source-stripe-workflows]] — Workflows overview covering Dashboard automation, triggers and runs, Connect support, execution safeguards and monitoring.
- [[source-stripe-workflows-custom-actions]] — Dashboard guide to installing and configuring third-party workflow actions, using their outputs and building custom actions as Stripe App extensions.
- [[source-stripe-workflows-define-workflows]] — Dashboard Workflows guide covering trigger and action configuration, Connect account targeting, versioning, branching, loops and wait limits.
- [[source-stripe-workflows-loops]] — Workflows guide to looping over list results, handling pagination and failures, and counting actions per iteration.
- [[source-stripe-workflows-set-up]] — Dashboard setup guide covering workflow configuration, Connect event sources, sandbox testing, run monitoring and lifecycle limits.
- [[source-stripe-workflows-triggers]] — Trigger workflows guide covering Stripe events, recurring schedules, on-demand invocation and run monitoring.
- [[source-stripe-workflows-use-cases]] — Dashboard use-case guide covering payment-based order personalization, VIP customer metadata and early fraud warning refund or review branches.

> [!warning] Contradiction
> The fraud example called for investigation, but its email body instructed the team member to add a handwritten thank-you note before shipping. See [[source-stripe-workflows-use-cases]].

## Related

- [[stripe-app-integrations]]
- [[stripe]]

## December 2026 documentation

- [[source-stripe-workflows-define-workflows#December 29, 2026 · How Workflows work|How Workflows work]] — Stripe Dashboard Workflows guide covering list results, per-item loops and event waits with timeout and cancellation rules.
- [[source-stripe-workflows-triggers#December 29, 2026 · Trigger workflows|Trigger workflows]] — Stripe Workflows guide to choosing a trigger, scheduling runs, invoking on-demand workflows and checking outcomes.
- [[source-stripe-workflows-use-cases#December 29, 2026 · Workflows use cases|Workflows use cases]] — Stripe Dashboard Workflows guide to large-payment Slack alerts, VIP customer tagging and Radar early fraud warning refunds or review.

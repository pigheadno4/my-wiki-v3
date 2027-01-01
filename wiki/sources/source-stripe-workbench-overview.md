---
title: "Stripe — How Workbench works"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/workbench/overview"
raw_files:
  - "stripe-workbench-overview-2026-12-29.md"
  - "stripe-workbench-overview-2026-11-07.md"
tags: [stripe, workbench]
---

## December 29, 2026 · How Workbench works

Use Stripe Workbench in the Dashboard to investigate integration errors, trace changes to API objects, manage event destinations and run API requests. To identify who changed an object, open it in Inspector, select **Logs** and examine the request that made the change.

- For Dashboard changes by a team member, `Source` shows `Dashboard` and `User` identifies the member. Most integration requests identify only the `API key` used. Check which systems use that key to investigate further.
- Workbench requires a Stripe account. Only Administrators and Developers have full access to all tools. Shell is read-only in live mode. Use a sandbox to create, modify or delete API objects through Shell.

On November 7, 2026, Stripe directed readers to **Upgrade available** in the API versions widget to upgrade the account’s default API version (L55). On December 29, 2026, it directed them to **Settings** > **Developers** > **Preferences** and added instructions for tracing object changes to a Dashboard user or API key (L55, L118). Both captures retained the widget’s breakdown of recent request versions and the manual **Refresh logs** step (L55, L116 in both).

Evidence — [[raw/stripe-workbench-overview-2026-12-29|How Workbench works, December 29]] · Overview of your Stripe integration, L55. View API request logs, L110–L118. Run API commands using Shell and Explorer, L175–L185.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described Workbench as the replacement for the Developers Dashboard, enabled by default for all new Stripe accounts. It covered browser-based tools for diagnosing integration problems, managing event destinations and running API requests from the Dashboard (L9–L18).

## Key takeaways and detail locators

- Workbench required a Stripe account. Only Administrators and Developers had full access to all tools. Users could open Workbench from the Dashboard’s Developers menu and configure it in Developers settings (L9, L24–L28).
- Overview summarized account API activity, keys, API versions and recent errors. Errors grouped failures and linked to request logs. Organization logs identified the account affected by each error (L49–L59, L64–L79).
- Inspector showed an object’s JSON, related objects, request logs and recent events. In a sandbox, **Edit in API Explorer** loaded the object into the Explorer so users could modify its properties (L81–L98).
- Logs could filter requests by the affected account, including a platform’s connected account or an organization member account. Users had to click **Refresh logs** for the latest requests. The MCP tool calls view showed each call’s status, arguments and response (L100–L123).
- Health provided a 30-day history of critical and non-critical alerts affecting payment processing (L125–L127).
- Events showed event payloads and delivery attempts, which users could filter by success or failure. **Resend** on an attempt and **Retry now** in a destination’s delivery history requested another delivery attempt without guaranteeing success (L129–L145, L168).
- Webhooks supported webhook endpoints, cloud destinations and local delivery through the Stripe CLI. For a new webhook or cloud destination, users chose events for their own account or their platform’s connected accounts, the API version Stripe would use to generate events, the event types, the destination type and the required destination metadata (L149–L166).
- Shell was read-only in live mode. Requests to create, modify or delete API objects required a sandbox. API Explorer built Shell commands from request parameters and supported selected headers, including `Stripe-Account` for requests to a connected account (L173–L183).

## Related

- [[stripe]]
- [[stripe-workbench]]

## Raw Sources

- [[raw/stripe-workbench-overview-2026-12-29|December 29, 2026 · How Workbench works]]

- [[raw/stripe-workbench-overview-2026-11-07|workbench/overview · 2026-11-07]]

## Related raw API references

- [[raw/stripe-workbench-2026-11-07|workbench · 2026-11-07]] — Stripe Workbench guides for integration development and debugging, webhook event routing, health alerts, and Shell and API Explorer.

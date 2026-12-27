---
title: "Stripe — How Workbench works"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/workbench/overview"
raw_files:
  - "stripe-workbench-overview-2026-11-07.md"
tags: [stripe, workbench]
---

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

- [[raw/stripe-workbench-overview-2026-11-07|workbench/overview · 2026-11-07]]

## Related raw API references

- [[raw/stripe-workbench-2026-11-07|workbench · 2026-11-07]] — Stripe Workbench guides for integration development and debugging, webhook event routing, health alerts, and Shell and API Explorer.

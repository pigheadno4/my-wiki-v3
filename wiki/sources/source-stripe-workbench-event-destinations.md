---
title: "Stripe — Manage event destinations in Workbench"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/workbench/event-destinations"
raw_files:
  - "stripe-workbench-event-destinations-2026-11-07.md"
tags: [stripe, workbench]
---

## Overview

The November 7, 2026 guide described how to configure webhook, AWS EventBridge and Azure Event Grid destinations in Workbench, inspect event deliveries and retry webhook delivery.

## Key takeaways and detail locators

- In the **Webhooks** tab, users selected the API version for the event object and the event types to send. Connect users could listen for events on connected accounts. Otherwise, users selected events on their own account. (L19–L23, L30–L34, L42–L46)
- Webhooks required an HTTPS endpoint URL. AWS EventBridge required the receiving AWS account number and region. Azure Event Grid required the receiving subscription ID, region and resource group name. (L24–L26, L35–L38, L47–L50)
- Users could update, delete or temporarily disable a destination. Stripe would not attempt to resend events generated while the destination was disabled. (L53–L55)
- The destination’s **Event deliveries** tab showed Delivered, Pending or Failed status. Selecting an event revealed HTTP status codes for previous attempts and the times of pending deliveries. (L63–L67)
- For webhook endpoints, Stripe attempted live-mode delivery for up to three days with exponential backoff. Workbench showed the next retry time. In a sandbox, Stripe retried three times over a few hours. After that period, users could manually retry individual events from the endpoint’s **Event deliveries** tab. (L74–L76)

## Related

- [[stripe]]
- [[stripe-workbench]]

## Raw Sources

- [[raw/stripe-workbench-event-destinations-2026-11-07|workbench/event-destinations · 2026-11-07]]

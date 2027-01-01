---
title: "Adyen Docs: Troubleshoot webhooks"
type: source
date_ingested: 2026-10-10
original_format: webpage
canonical_url: "https://docs.adyen.com/development-resources/webhooks/troubleshoot"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/development-resources/webhooks/troubleshoot/2026-12-27.md"
  - "adyen/docs/development-resources/webhooks/troubleshoot/2026-09-15.md"
tags: [adyen, webhooks, troubleshooting, retry, customer-area]
---

## Overview

The December 27 Adyen guide explains how to diagnose webhook delivery failures in the Customer Area, resolve failed events and configure alerts. Without a successful HTTP response, Adyen considers delivery unsuccessful. It retries a few more times before marking the webhook Failing and queuing it (lines 17–23).

## Key takeaways

Adyen automatically retries queued messages for up to 30 days. Intervals start at 30 seconds, 30 seconds and 1 minute, then increase from 2 minutes to 8 hours. A successful retry advances the queue (lines 25–40).

Under Developers > Webhooks, select the Failing endpoint and open Troubleshoot for errors and timestamps. HTTP diagnoses depend on server setup. Receiving one webhook type does not establish delivery of others (lines 44–62).

After diagnosing and fixing the server issue, select Retry. Success confirms endpoint acceptance only. Failure produces a new error. Ignore permanently removes an obsolete event and prevents retry (lines 66–75).

Initial failure alerts follow five retry attempts, ongoing failure alerts follow seven days of failure, and recovery alerts follow renewed acceptance. The guide links to the live Customer Area for diagnostics and the test Customer Area for email and notification center settings (lines 44, 79–91).

> [!warning] Contradiction
> Conflict in when Adyen marks a webhook Failing. The 2026-09-15 guide tied that status to the unsuccessful HTTP response and specified three retries at 9, 18 and 27 seconds before queueing (line 23). The 2026-12-27 guide places both the status change and queue entry after a few further attempts without specifying their count or timing (line 23). The queue schedule now starts with two 30-second intervals and 1 minute before the unchanged 2-minute through 8-hour sequence. The 30-day maximum and progression after success remain unchanged (2026-09-15 lines 25–37, 2026-12-27 lines 25–40). September explicitly described separate queues per endpoint (line 23). December retains endpoint-specific diagnostics without establishing whether queue separation changed (lines 23–46). Manual actions and alert triggers remain unchanged (2026-09-15 lines 63–88, 2026-12-27 lines 66–91).

## Related

- [[adyen]] · [[adyen-webhooks]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] documentation page is a 2026-09-15 snapshot of the Customer Area workflow for diagnosing and resolving webhook delivery failures. It explains endpoint-specific retry queues, failed-event diagnostics, manual retry and permanent ignore actions, and failure-alert configuration.

### Key takeaways · 2026-09-15

- A webhook delivery is treated as failed when the receiver does not acknowledge the message with a successful HTTP status. Adyen makes three initial retry attempts at 9, 18, and 27 seconds before placing the message in a retry queue; queues are separate for each endpoint, so multiple endpoints must be investigated individually.
- From the queue, Adyen automatically retries delivery for up to 30 days. The documented schedule after the first three failed retries is routed to the raw locator below; a successful retry advances processing to the next queued webhook.
- In Customer Area, a failing endpoint's **Troubleshoot** view lists failed webhook messages with an error and timestamp. The page maps common HTTP errors to potential causes and recommended checks, but says the exact meaning depends on the receiver's server setup.
- Successfully receiving one webhook type does not establish successful delivery of every type; the page directs operators to use **Troubleshoot** for diagnostics.
- After identifying the cause and deploying a server fix, **Retry** manually resends an event. **Ignore** is destructive: it permanently removes an event from the queue, after which it cannot be retried. A retry success message establishes endpoint acceptance, not downstream business processing or any payment outcome.
- Failure alerts can be delivered by email or the Customer Area notification center. The snapshot documents initial-failure, ongoing-failure, and recovery alerts, with their timing and configuration steps routed below.

> [!warning] Evidence boundary
> This documentation snapshot describes Adyen's troubleshooting controls and retry behavior; it does not prove current endpoint reachability, successful delivery or processing, account eligibility, or a payment or resource outcome. Error causes are potential diagnoses conditioned on the merchant's server setup.

### Detail locators · 2026-09-15

- Failure definition, three initial retry timings, **Failing** status, and separate queues per endpoint: `## Retry queue`, line 23.
- Automatic retry horizon, interval schedule, and progression after a successful retry: `## Retry queue`, lines 25-37.
- Customer Area path and failed-event error/timestamp view: `## Troubleshoot failures`, lines 41-44.
- Common HTTP error causes and recommended actions, including separate acknowledgement and business logic for `422`, load handling for `429`, and server-log investigation for `500`: `## Troubleshoot failures`, lines 49-57.
- Webhook-type-specific delivery warning and diagnostic instruction: `## Troubleshoot failures`, line 59.
- Manual **Retry** and permanent **Ignore** actions, including their preconditions and results: `## Resolve failures`, lines 63-72.
- Initial-failure, ongoing-failure, and recovery alert meanings and timing: `## Set up failure alerts`, lines 76-80.
- Alert configuration and user-linked email destination: `## Set up failure alerts`, lines 82-88.

### Related · 2026-09-15

- Company: [[adyen]]
- Concept: [[adyen-webhooks]]
- Webhook configuration and acknowledgement requirements: [[source-adyen-docs-development-resources-webhooks-configure-and-manage]]
- HMAC verification: [[source-adyen-docs-development-resources-webhooks-secure-webhooks-verify-hmac-signatures]]

## Raw Sources

- [[raw/adyen/docs/development-resources/webhooks/troubleshoot/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/development-resources/webhooks/troubleshoot/2026-09-15|Adyen Docs — Troubleshoot webhooks (2026-09-15)]]

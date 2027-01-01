---
title: "Stripe — Set up and deploy a webhook"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/webhooks/quickstart"
raw_files:
  - "stripe-webhooks-quickstart-2026-12-29.md"
  - "stripe-webhooks-quickstart-2026-11-07.md"
tags: [stripe, webhooks]
---

## December 29, 2026 · Set up and deploy a webhook

Build and host a public webhook endpoint that accepts unauthenticated POST requests, verifies each thin notification and handles the selected event types. Test in a sandbox before live implementation.

- For API v2 notifications, set `event_payload` to `thin` when creating the destination. API v1 resource event names start with `v1.`. Verify the raw body and `Stripe-Signature` with the destination’s signing secret before acting (L259–265, L383–401).
- Use `fetchRelatedObject` for the latest state under the client’s API version, which defaults to the SDK’s pinned version. Use a restricted key with read access to Payment Intents, Payment Methods and Events in both modes. Optionally set `FETCH_FULL_EVENT=true` and call `fetchEvent` for extra data such as `changes`. Each fetch adds an API call. Queue slow work and return HTTP 200 promptly to avoid retries (L271–281).

On 2026-11-07, the sandbox listener used `--forward-thin-to` and `--thin-events "*"` (L331–353). On 2026-12-29, the guide used `--forward-to` with `--all-thin` for all thin events and directed readers to `--events` for specific types (L347–369). Both retained the same-account CLI login, listener signing secret and server restart before triggering an event (2026-11-07 L323–365, 2026-12-29 L339–381).

Evidence — [[raw/stripe-webhooks-quickstart-2026-12-29|Set up and deploy a webhook, December 29]] · L259–281 for thin event handling, L339–381 for sandbox forwarding and simulation, L383–421 for verification and key safety.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 capture of the interactive webhook endpoint builder described how developers could build and host a server endpoint for thin event notifications, verify requests, retrieve related data and test delivery in a sandbox before live implementation. The examples illustrated event handling without establishing successful deployment or payment execution (L5–L13, L243–L265, L323–L389).

## Key takeaways and detail locators

- The builder instructed developers to register a publicly accessible route accepting unauthenticated POST requests. API v1 resource event types used the `v1.` prefix. For API v2 notifications, developers were to set `event_payload` to `thin` when creating the event destination (L243–L249).
- Thin notifications carried resource references in the request body. `fetchRelatedObject` retrieved the object's latest state using the client's configured API version, which defaulted to the SDK's pinned version. Developers could also use `related_object.id` with the API v1 resource retrieval method. The guide specified a restricted API key with read permissions for Payment Intents, Payment Methods and Events in both sandbox and live mode (L249–L257).
- When additional data such as `changes` was needed, the builder supported setting `FETCH_FULL_EVENT=true` and calling `fetchEvent` against Events v2. Each retrieval added an API call. The guide advised returning HTTP 200 promptly to avoid retries, running lengthy work asynchronously and queuing the notification if retrieval slowed the handler (L259–L265).
- For local testing, the CLI login had to match the Stripe account of the server's restricted sandbox key. The listener used `--forward-thin-to` and `--thin-events`. Developers were to export its signing secret as `STRIPE_WEBHOOK_SECRET` and restart the server before triggering events. The sandbox example used `stripe trigger payment_intent.succeeded` to simulate delivery of `v1.payment_intent.succeeded` (L245, L323–L365).
- The guide directed developers to configure network access using Stripe's public IP addresses and verify every request. SDK verification used the raw request body, `Stripe-Signature` header and destination-specific signing secret. Workbench's Webhooks tab supplied the destination secret, while `stripe listen` supplied the local testing secret. The guide also linked to manual verification and warned against passing parsed JSON, the wrong header or another destination's secret (L367–L389).
- The samples prohibited submitting personally identifiable information with the public sample test API key and embedding API keys or webhook signing secrets in code. They directed developers to use a sandbox secret key from the CLI account before testing (L391–L405, L747–L762).
- Node, Ruby, Python and PHP examples matched event-name strings, including notifications represented by `UnknownEventNotification` when the SDK lacked a generated class. The .NET, Go and Java examples matched generated classes or types and advised adding a string check for unknown notifications using `Type`, `GetEventNotification().Type` or `getType()` respectively (L424–L451, L546–L570, L598–L620, L657–L683, L709–L740, L771–L813, L844–L872).
- The Node example returned HTTP 400 on verification failure and 500 on handler failure. The Go v87.0.0 example returned 400 on verification failure and 500 on object or event retrieval errors. The .NET example returned `BadRequest()` for a caught `StripeException`. These examples logged unhandled event types and acknowledged receipt on the normal completion path (L408–L458, L705–L745, L763–L813).

## Related

- [[stripe]]
- [[stripe-webhooks]]

## Raw Sources

- [[raw/stripe-webhooks-quickstart-2026-12-29|December 29, 2026 · Set up and deploy a webhook]]

- [[raw/stripe-webhooks-quickstart-2026-11-07|webhooks/quickstart · 2026-11-07]]

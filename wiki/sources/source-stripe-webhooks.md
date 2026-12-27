---
title: "Stripe — Receive events in your webhook endpoint"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/webhooks"
raw_files:
  - "stripe-webhooks-2026-11-07.md"
tags: [stripe, webhooks]
---

## Overview

The November 7, 2026 guide described how to register, test and secure webhook endpoints, handle snapshot and thin events, select Connect and organization account scopes, and recover from delivery failures. It distinguished successful delivery from completion of downstream processing.

## Key takeaways and detail locators

- Stripe documented up to 16 event destinations. Registered endpoints required publicly accessible HTTPS URLs. Workbench offered thin events as the recommended format and an API version choice for snapshots. Thin events required a separate endpoint. Both own-account API registration examples used `POST /v2/core/event_destinations` with `Stripe-Version: 2026-10-28.preview` and requested the signing secret in the JSON body. L19–L22, L40–L49, L53–L114.
- Local development could use HTTP. The CLI could forward simulated events before URL registration and supplied a signing secret. `stripe listen --forward-to` required a terminal and was unsupported in Workbench Shell. Stripe recommended sandbox or CLI testing before going live. L116–L154, L331–L366.
- Snapshot handlers could read event-time `data.object` or retrieve the latest resource. Stripe recommended snapshots when a third-party tool required the complete Event payload or the handler needed `previous_attributes` without another API call. Clover+ thin handlers could fetch the latest related object when present and use `.fetchEvent()` for additional event data. SDKs lacking a generated event class used `UnknownEventNotification` and matched on `type`. L172–L176, L239–L243, L288–L324.
- Connect platforms selected `@self` for platform resources and `@accounts` for connected-account resources. For Accounts v2 objects representing connected accounts, the connected-account scope received only snapshot events. Platforms might also need their own account scope for thin events concerning those objects. L368–L389.
- Organizations could select member accounts or their connected accounts. Organization destinations could not subscribe to `issuing_authorization.request` or control embedded or hosted Checkout redirects through `checkout_sessions.completed`. An unsuccessful `invoice.created` response there could not influence automatic invoice finalization under automatic collection. The guide directed these response-dependent uses to an endpoint in a member account. L409–L431.
- The organization snapshot Ruby example used `event.context` to look up an account-specific API key for resource retrieval. Clover+ organization thin handlers identified the account through `EventNotification.context` and had to set `Stripe-Context` manually on API calls except `.fetchRelatedObject()` and `.fetchEvent()`, which supplied it automatically. L461–L500, L516–L534.
- Stripe called for both IP allowlisting and signature verification before acting on events. Verification required the unmodified POST body, `Stripe-Signature` and the endpoint signing secret. Secrets differed by endpoint and between test and live use. HTTPS required a valid server certificate and supported only TLS 1.2 and 1.3. Any necessary CSRF exemption applied to the webhook route. L154–L166, L619–L641, L652–L682.
- The first Ruby snapshot example set `400` on signature failure without an explicit return, then continued to event handling and a later `200`. The dedicated verification example returned immediately after setting `400`. The examples did not establish identical rejection behavior. L206–L235, L703–L718.
- Stripe recommended its official verification libraries. Manual verification used HMAC-SHA256 over the timestamp, a period and the raw body, compared only `v1` signatures in constant time and checked timestamp tolerance. The extra test `v0` signature was fake. Library tolerance defaulted to five minutes, and zero disabled the recency check. Each retry received a fresh timestamp and signature. Secret rotation could expire the old secret immediately or allow up to 24 hours of overlap with one signature per active secret. L643–L650, L674–L682, L737–L792.
- Handlers had to return `2xx` promptly before complex work. Stripe recommended an asynchronous queue. Workbench showed `Delivered`, `Pending` or `Failed`, attempt status codes and pending delivery times. A `200` confirmed endpoint delivery only. Redirects counted as failures. L548–L563, L613–L617, L794–L796.
- Automatic retries used exponential backoff for up to three days in live mode and three retries over a few hours in a sandbox. A disabled or deleted destination at retry time stopped future retries for that event. Re-enabling it before the retry preserved subsequent attempts. Manual resends were available for up to 15 days after event creation in the Dashboard and 30 days through the CLI. Even a successful manual resend did not cancel automatic retries. L569–L580.
- Delivery order was unspecified. Snapshot `created` timestamps had second-level precision and could coincide. Stripe advised tracking processed event IDs for repeated deliveries and using the `data.object` ID with `event.type` to identify duplicates represented by separate Event objects. L582–L591, L601–L605.
- The versioning section attributed Event structure both to the account API version at event creation and to the destination’s specified version, without resolving precedence. It said a request-specific version override did not change the generated Event and later account upgrades or newer-version retrievals did not reshape existing Events. Test destinations could select the default or latest version. L43, L593–L595.

## Related

- [[stripe]]
- [[stripe-webhooks]]

## Raw Sources

- [[raw/stripe-webhooks-2026-11-07|webhooks · 2026-11-07]]

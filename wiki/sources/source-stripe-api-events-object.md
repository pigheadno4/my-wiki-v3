---
title: "Stripe — v1 Event object"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/events/object"
raw_files:
  - "stripe-api-events-object-2026-12-29.md"
  - "stripe-changelog-basil-2025-04-30-additional-context-organization-events-2026-11-07.md"
  - "stripe-api-events-object-2026-11-07.md"
tags: [stripe, api-v1, events, snapshot-events, webhooks, connect]
---

## December 29, 2026 · The Event object

A v1 Event’s `pending_webhooks` count can include deliveries to endpoints belonging to Connect platforms or apps with access to your account. These endpoints are absent from your account’s webhook endpoint and event destination lists, so view the event in Workbench to check delivery status for each endpoint.

- Stripe fixes `data` at event creation. The nullable `api_version` records the rendering version and is populated only for events created on or after October 31, 2014.
- The nullable `account` identifies the originating connected account. The nullable `context` provides authentication context for fetching the event or related object. `livemode` is `true` only in live mode and `false` otherwise, including in a sandbox.

On November 7, 2026, `livemode` described `false` for test mode and `pending_webhooks` referred to URLs you specify (lines 87–91). On December 29, 2026, Stripe explicitly covers all non-live cases, including sandboxes, and explains that the count can include deliveries to unlisted endpoints belonging to Connect platforms or apps with access to your account. Workbench shows individual delivery status (lines 87–91). Both captures retain the creation-time rendering rules and the distinction between account origin and fetch context (lines 72–79).

Evidence — [[raw/stripe-api-events-object-2026-12-29|The Event object, December 29]] · Attributes, lines 72–79 and 87–97. The Event object example, lines 9–18 and 49–62.

Related — [[stripe]] · [[stripe-event-destinations]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes the v1 snapshot Event object. Its `data` stores information associated with the event. Stripe renders that data at creation and says its contents never change. The nullable `api_version` records the version used to render it, and is populated only for Events created on or after October 31, 2014 (raw lines 64–85). See [[source-stripe-api-versions#Request and event versions]] for how request and configured webhook endpoint versions are scoped.

## Origin, fetch context and delivery

The nullable `account` identifies the connected account that originated the Event. The separate nullable `context` gives authentication context needed to fetch the Event or its related object (raw lines 72–79). The field descriptions leave the fetch authorization procedure unspecified.

`pending_webhooks` counts webhooks not yet successfully delivered to the specified endpoints. The nullable `request` describes the API request that triggered the Event, when present. `type` names the activity represented by the Event (raw lines 87–97). The delivery counter gives no proof that an application finished processing the event.

- [[source-stripe-api-webhook-endpoints-object#Event version, subscriptions and signing secret]] — Separate v1 Webhook Endpoint configuration and its event delivery version.

- [[raw/stripe-changelog-2015-01-26-events-previous-attributes-render-differences-2026-11-07]] — 2015-01-26 historical Stripe API note. Events with the previous_attributes field now only render the differences to objects across updates.

- [[raw/stripe-changelog-2017-05-25-events-connect-specify-originating-account-2026-11-07]] — 2017-05-25 historical Stripe API note. Events for Connect now specify the originating connected account using the account field.

- [[raw/stripe-changelog-2017-05-25-events-previous-attributes-render-complete-sub-array-2026-11-07]] — 2017-05-25 historical Stripe API note. Events with the previous_attributes field now render the complete affected sub-array.

- [[raw/stripe-changelog-2017-05-25-events-specify-request-id-idempotency-key-2026-11-07]] — 2017-05-25 historical Stripe API note. The request field of the Events object now specifies both the request ID and idempotency key.

### April 2025 Basil organization Connect event context

The April 30 release pins `Stripe-Version: 2025-04-30.basil` and adds `context` to the v1 Event object and delivered event payloads. The note says to use it to identify which account generated the event and explicitly says Connect events include both `context` and `account`. Stripe describes existing webhook integrations as unaffected and specifically requires the `context` field and `Stripe-Context` header when handling deliveries to a Connect webhook endpoint in an organization (changelog raw lines 9–21, 65–72).

The REST upgrade block distinguishes the API request version header from updating the webhook endpoint version. The SDK change tables cover their own Event bindings and mark Ruby unaffected. The separate Ruby upgrade block lists v15.1.0 (changelog raw lines 23–61 and 76–83). The release supplies no complete fetch request, example delivered payload or missing-context error. See [[source-stripe-api-changelog#Named release families and preview companions|Basil release navigation]] and the separate [[source-stripe-api-versions#Request and event versions|request and event versioning reference]].

## Example and related routes

The non-live `setup_intent.created` fixture carries API version `2019-02-19`. Its nested SetupIntent is `requires_confirmation`, and the illustrative `request` object contains a null ID and idempotency key (raw lines 9–18 and 49–62).

- [[source-stripe-api-events]] — v1 snapshot Events family.
- [[source-stripe-api-events-list]] — creation-time payload versions and delivery filtering.
- [[source-stripe-api-events-types]] — captured v1 snapshot event types.
- [[stripe-cli#Checkout-Relevant Workflows]] — webhook tooling has separate snapshot and thin event routes.

- [[source-stripe-api-v2-core-events-object]] — v2 Event object and its separate thin-notification retrieval context.

## Raw Sources

- [[raw/stripe-api-events-object-2026-12-29|December 29, 2026 · The Event object]]

- [[raw/stripe-changelog-basil-2025-04-30-additional-context-organization-events-2026-11-07|April 30, 2025 Basil organization Connect event context changelog]]
- [[raw/stripe-api-events-object-2026-11-07|Event object, captured 2026-11-07]]

---
title: "November 2026 Create a Stripe v1 Webhook Endpoint"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/api/webhook_endpoints/create"
raw_files:
  - "stripe-development-dashboard-webhooks-2026-11-07.md"
  - "stripe-api-webhook-endpoints-create-2026-11-07.md"
tags: [stripe, webhooks, api-v1]
---

## Configure delivery and event selection

`POST /v1/webhook_endpoints` requires a destination `url` and `enabled_events`. `connect` defaults to false and then selects events from your own account. Set it to true to create a Connect endpoint for events from all connected accounts. Stripe also documents Dashboard provisioning. `description` and `metadata` are optional (raw lines 5–18, 44–45, 783–787, 919–926).

The wildcard `['*']` enables all events except those requiring explicit selection. See [[source-stripe-api-events-types#Selection and preview scope]] for the separate event-generation rule. The dated endpoint enum appears at raw lines 46–781, and the accepted endpoint API versions at raw lines 788–917.

- [[source-stripe-api-events-types#October 2025 Clover Balance Settings update event]] — 2025-10-29.clover reference. Dated Balance Settings change event and separate endpoint configuration.

- [[source-stripe-connect-webhooks#November 2026 Connect webhooks]] — Connect endpoint event scope, account identity and test-mode delivery.

## Endpoint event version and create response

Optional `api_version` sets the version used to generate events for this endpoint instead of the account default. That endpoint setting is separate from the `Stripe-Version` header on the Create API request. The `2026-10-28.endive` fixture configures `charge.succeeded` and `charge.failed`; it returns an enabled, non-live endpoint and `api_version=null`. Creation returns the endpoint object with `secret` populated. This fixture leaves delivery outcomes and create error behavior unspecified (raw lines 11–40, 786–787, 928–930).

## Related Pages

- [[stripe|Stripe]]
- [[stripe-webhook-endpoints#v1 endpoint operations]]
- [[stripe-webhook-endpoints#Subscriptions and versions]]
- [[source-stripe-api-webhook-endpoints-object]]
- [[source-stripe-api-versions#Request and event versions]]
- [[source-stripe-api-v2-core-event-destinations]] for the separate v2 destination contract.

## November 2026 legacy Stripe Developers Dashboard webhooks

The November 7 legacy Developers Dashboard guide describes registering an HTTPS webhook endpoint and selecting event types. It offers Account and Connect endpoint types and gives a limit of 16 webhook endpoints per Stripe account in this legacy v1 context. In the Dashboard, select the account API version or the latest version. The guide describes testing other versions through Workbench with `stripe webhook_endpoints create`, and says to create the endpoint through the API to use another version in production (raw lines 19–32).

The guide says Workbench replaces the Developers Dashboard and is enabled for new accounts by default. The legacy procedure uses the label **Create an event destination**. The same capture explicitly excludes Event Destinations from the legacy Dashboard and sends thin-event webhooks, Amazon EventBridge and Azure Event Grid to Workbench (raw lines 13–17 and 25–32). See [[source-stripe-api-v2-core-event-destinations|Core v2 Event Destinations]] for the separate destination contract.

## Raw Sources

- [[raw/stripe-development-dashboard-webhooks-2026-11-07|November 2026 capture]]

- [[raw/stripe-api-webhook-endpoints-create-2026-11-07|Create a webhook endpoint API reference]]

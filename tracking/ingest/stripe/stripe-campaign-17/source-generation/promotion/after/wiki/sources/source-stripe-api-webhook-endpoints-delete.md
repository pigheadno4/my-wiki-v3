---
title: "November 2026 Delete a Stripe v1 Webhook Endpoint"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/webhook_endpoints/delete"
raw_files:
  - "stripe-api-webhook-endpoints-delete-2026-11-07.md"
tags: [stripe, webhooks, api-v1]
---

## Delete an existing endpoint

`DELETE /v1/webhook_endpoints/{id}` requires the endpoint ID. The Endive procedure creates a sample endpoint subscribed to `charge.succeeded` and `charge.failed`, then deletes it with a secret-key-authenticated request using `Stripe-Version: 2026-10-28.endive`. Stripe also documents deleting from the Dashboard's webhook endpoint management page (raw lines 5–22, 34–37).

Success returns an object with the deleted endpoint ID. The fixture shows `object=webhook_endpoint` and `deleted=true`. The return text gives an already-deleted endpoint as an example of a call that raises an error. The capture gives no exact error code, restoration contract or treatment of queued deliveries and retries (raw lines 24–41).

## Related Pages

- [[stripe|Stripe]]
- [[stripe-webhook-endpoints#v1 endpoint operations]]
- [[source-stripe-api-webhook-endpoints-create]]
- [[source-stripe-api-webhook-endpoints-update]] for changing endpoint settings and status.
- [[source-stripe-api-v2-core-event-destinations]] for the separate v2 destination lifecycle.

## Raw Sources

- [[raw/stripe-api-webhook-endpoints-delete-2026-11-07|Delete a webhook endpoint API reference]]

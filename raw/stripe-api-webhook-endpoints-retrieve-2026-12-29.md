<!-- Source URL: https://docs.stripe.com/api/webhook_endpoints/retrieve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve a webhook endpoint

Retrieves the webhook endpoint with the given ID.

## Prerequisites

Before you can run the following code snippet, you need to call these APIs with the provided parameters to set up the prerequisite API object(s).

1. createWebhookEndpoint
POST /v1/webhook_endpoints {"enabled_events":["charge.succeeded","charge.failed"],"url":"https://example.com/my/webhook/endpoint"}

## Request

```curl
curl https://api.stripe.com/v1/webhook_endpoints/{{WEBHOOK_ENDPOINT_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "we_1Mr5jULkdIwHu7ix1ibLTM0x",
  "object": "webhook_endpoint",
  "api_version": null,
  "application": null,
  "created": 1680122196,
  "description": null,
  "enabled_events": [
    "charge.succeeded",
    "charge.failed"
  ],
  "livemode": false,
  "metadata": {},
  "status": "enabled",
  "url": "https://example.com/my/webhook/endpoint"
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns a webhook endpoint if a valid webhook endpoint ID was provided. Raises [an error](https://docs.stripe.com/api/webhook_endpoints/retrieve.md#errors) otherwise.

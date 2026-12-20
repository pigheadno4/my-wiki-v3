<!-- Source URL: https://docs.stripe.com/api/webhook_endpoints/object -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Webhook Endpoint object

### The Webhook Endpoint object

```json
{}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "webhook_endpoint")
  String representing the object’s type. Objects of the same type share the same value.

- `api_version` (string, nullable)
  The API version that events are rendered as for this webhook endpoint. You can’t change this value after you create the endpoint.

- `application` (string, nullable)
  The ID of the associated Connect application.

- `created` (timestamp)
  Time at which the object was created. Measured in seconds since the Unix epoch.

- `description` (string, nullable)
  An optional description of what the webhook is used for.

- `enabled_events` (array of strings)
  The list of events to enable for this endpoint. `['*']` indicates that all events are enabled, except those that require explicit selection.

- `livemode` (boolean)
  If the object exists in live mode, the value is `true`. If the object exists in test mode, the value is `false`.

- `metadata` (map)
  Set of [key-value pairs](https://docs.stripe.com/api/metadata.md) that you can attach to an object. This can be useful for storing additional information about the object in a structured format.

- `secret` (string, nullable)
  The endpoint’s secret, used to generate [webhook signatures](https://docs.stripe.com/webhooks/signatures.md). Only returned at creation.

- `status` (string)
  The status of the webhook. It can be `enabled` or `disabled`.

- `url` (string)
  The URL of the webhook endpoint.

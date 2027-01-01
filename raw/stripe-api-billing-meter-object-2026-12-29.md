<!-- Source URL: https://docs.stripe.com/api/billing/meter/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Billing Meter object

### The Billing Meter object

```json
{
  "id": "mtr_test_61Q8nQMqIFK9fRQmr41CMAXJrFdZ5MnA",
  "object": "billing.meter",
  "created": 1704824589,
  "customer_mapping": {
    "type": "by_id",
    "event_payload_key": "stripe_customer_id"
  },
  "default_aggregation": {
    "formula": "sum"
  },
  "display_name": "Search API Calls",
  "event_name": "ai_search_api",
  "event_time_window": null,
  "livemode": false,
  "status": "active",
  "status_transitions": {
    "deactivated_at": null
  },
  "updated": 1704898330,
  "value_settings": {
    "event_payload_key": "value"
  }
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "billing.meter")
  String representing the object’s type. Objects of the same type share the same value.

- `created` (timestamp)
  Time at which the object was created. Measured in seconds since the Unix epoch.

- [`customer_mapping`](https://docs.stripe.com/api/billing/meter/object.md?query=customer_mapping) (object)
  Fields that specify how to map a meter event to a customer.

- [`default_aggregation`](https://docs.stripe.com/api/billing/meter/object.md?query=default_aggregation) (object)
  The default settings to aggregate a meter’s events with.

- `display_name` (string)
  The meter’s name.

- `event_name` (string)
  The name of the meter event to record usage for. Corresponds with the `event_name` field on meter events.

- `event_time_window` (enum, nullable)
  The time window which meter events have been pre-aggregated for, if any.
Possible enum values:
  - `day`
    Events are pre-aggregated in daily buckets.

  - `hour`
    Events are pre-aggregated in hourly buckets.

- `livemode` (boolean)
  If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.

- `status` (enum)
  The meter’s status.
Possible enum values:
  - `active`
    The meter is active.

  - `inactive`
    The meter is inactive. No more events for this meter will be accepted. The meter cannot be attached to a price.

- [`status_transitions`](https://docs.stripe.com/api/billing/meter/object.md?query=status_transitions) (object)
  The timestamps at which the meter status changed.

- `updated` (timestamp)
  Time at which the object was last updated. Measured in seconds since the Unix epoch.

- [`value_settings`](https://docs.stripe.com/api/billing/meter/object.md?query=value_settings) (object)
  Fields that specify how to calculate a meter event’s value.

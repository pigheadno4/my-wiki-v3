<!-- Source URL: https://docs.stripe.com/api/billing/meter-event-adjustment/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Billing Meter Event Adjustment object

### The Billing Meter Event Adjustment object

```json
{
  "object": "billing.meter_event_adjustment",
  "livemode": false,
  "status": "pending",
  "event_name": "ai_search_api",
  "type": "cancel",
  "cancel": {
    "identifier": "identifier_123"
  }
}
```

## Attributes

- `object` (string, value is "billing.meter_event_adjustment")
  String representing the object’s type. Objects of the same type share the same value.

- [`cancel`](https://docs.stripe.com/api/billing/meter-event-adjustment/object.md?query=cancel) (object, nullable)
  Specifies which event to cancel.

- `event_name` (string)
  The name of the meter event. Corresponds with the `event_name` field on a meter.

  The maximum length is 100 characters.

- `livemode` (boolean)
  If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.

- `status` (enum)
  The meter event adjustment’s status.
Possible enum values:
  - `complete`
    The event adjustment has been processed.

  - `pending`
    The event adjustment is still being processed.

- `type` (enum)
  Specifies whether to cancel a single event or a range of events for a time period. Time period cancellation is not supported yet.
Possible enum values:
  - `cancel`
    Cancel a single meter event by identifier.

<!-- Source URL: https://docs.stripe.com/api/billing/meter-event-adjustment/create -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Create a billing meter event adjustment

Creates a billing meter event adjustment.

## Request

```curl
curl https://api.stripe.com/v1/billing/meter_event_adjustments \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d type=cancel \
  -d event_name=ai_search_api \
  -d "cancel[identifier]=identifier_123"
```

### Response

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

## Parameters

- `event_name` (string, required)
  The name of the meter event. Corresponds with the `event_name` field on a meter.

  The maximum length is 100 characters.

- `type` (enum, required)
  Specifies whether to cancel a single event or a range of events for a time period. Time period cancellation is not supported yet.
Possible enum values:
  - `cancel`
    Cancel a single meter event by identifier.

- [`cancel`](https://docs.stripe.com/api/billing/meter-event-adjustment/create.md?query=cancel) (object, optional)
  Specifies which event to cancel.

## Returns

Returns a billing meter event adjustment.

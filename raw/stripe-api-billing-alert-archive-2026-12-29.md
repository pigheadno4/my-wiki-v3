<!-- Source URL: https://docs.stripe.com/api/billing/alert/archive -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Archive a billing alert

Archives this alert, removing it from the list view and list results. You can still retrieve an archived alert, but you can’t reactivate it. This is non-reversible.

#### Usage threshold

#### Usage threshold

## Request

```curl
curl -X POST https://api.stripe.com/v1/billing/alerts/alrt_12345/archive \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "alrt_12345",
  "object": "billing.alert",
  "title": "API Request usage alert",
  "livemode": true,
  "alert_type": "usage_threshold",
  "usage_threshold": {
    "gte": 10000,
    "meter": "mtr_12345",
    "recurrence": "one_time"
  },
  "status": "archived"
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns the alert with its updated status.

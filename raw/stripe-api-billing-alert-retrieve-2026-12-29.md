<!-- Source URL: https://docs.stripe.com/api/billing/alert/retrieve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve a billing alert

Retrieves a billing alert given an ID

#### Usage threshold

#### Usage threshold

## Request

```curl
curl https://api.stripe.com/v1/billing/alerts/alrt_12345 \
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
  "status": "active"
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns the alert

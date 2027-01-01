<!-- Source URL: https://docs.stripe.com/api/billing/feedback-option/deactivate -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Deactivate a feedback option

Deactivates a feedback option. Deactivated feedback options cannot be used in portal configurations.

## Request

```curl
curl -X POST https://api.stripe.com/v1/billing/feedback_options/fo_1MowQVLkdIwHu7ixeRlqHVzs/deactivate \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "fo_1MowQVLkdIwHu7ixeRlqHVzs",
  "object": "billing.feedback_option",
  "description": "Too expensive",
  "livemode": false,
  "status": "inactive",
  "status_transitions": {
    "deactivated_at": 1680651600
  }
}
```

## Parameters

- `id` (string, required)
  The ID of the feedback option to deactivate.

## Returns

Returns the feedback option object with a `status` of `inactive`. Deactivated feedback options can’t be added to portal configurations.

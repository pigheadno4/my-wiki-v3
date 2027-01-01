<!-- Source URL: https://docs.stripe.com/api/billing/feedback-option/retrieve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve a feedback option

Retrieves a feedback option object given an ID.

## Request

```curl
curl https://api.stripe.com/v1/billing/feedback_options/fo_1MowQVLkdIwHu7ixeRlqHVzs \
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
  "status": "active",
  "status_transitions": {
    "deactivated_at": null
  }
}
```

## Parameters

- `id` (string, required)
  The ID of the feedback option to retrieve.

## Returns

Returns a feedback option object if a valid ID was provided. Raises [an error](https://docs.stripe.com/api/errors.md) otherwise.

<!-- Source URL: https://docs.stripe.com/api/billing/feedback-option/update -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Update a feedback option

Updates the description of an existing feedback option.

## Request

```curl
curl https://api.stripe.com/v1/billing/feedback_options/fo_1MowQVLkdIwHu7ixeRlqHVzs \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d "description=Too expensive for my needs"
```

### Response

```json
{
  "id": "fo_1MowQVLkdIwHu7ixeRlqHVzs",
  "object": "billing.feedback_option",
  "description": "Too expensive for my needs",
  "livemode": false,
  "status": "active",
  "status_transitions": {
    "deactivated_at": null
  }
}
```

## Parameters

- `id` (string, required)
  The ID of the feedback option to update.

- `description` (string, optional)
  The text of the feedback option, which customers see when canceling. Maximum 100 characters.

  The maximum length is 100 characters.

## Returns

Returns the updated feedback option object.

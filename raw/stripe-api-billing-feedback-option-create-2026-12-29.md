<!-- Source URL: https://docs.stripe.com/api/billing/feedback-option/create -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Create a feedback option

Creates a new feedback option.

## Request

```curl
curl https://api.stripe.com/v1/billing/feedback_options \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d "description=Too expensive"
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

- `description` (string, required)
  The text of the feedback option, which customers see when canceling. Maximum 100 characters.

  The maximum length is 100 characters.

## Returns

Returns the newly created feedback option object.

<!-- Source URL: https://docs.stripe.com/api/radar/reviews/approve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Approve a review

Approves a `Review` object, closing it and removing it from the list of reviews.

## Request

```curl
curl -X POST https://api.stripe.com/v1/reviews/{{REVIEW_ID}}/approve \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "prv_1NVyFt2eZvKYlo2CjubqF1xm",
  "object": "review",
  "billing_zip": null,
  "charge": null,
  "closed_reason": null,
  "created": 1689864901,
  "ip_address": null,
  "ip_address_location": null,
  "livemode": false,
  "open": true,
  "opened_reason": "rule",
  "payment_intent": "pi_3NVy8c2eZvKYlo2C055h7pkd",
  "reason": "rule",
  "session": null
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns the approved `Review` object.

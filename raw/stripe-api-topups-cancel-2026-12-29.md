<!-- Source URL: https://docs.stripe.com/api/topups/cancel -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Cancel a top-up

Cancels a top-up. Only pending top-ups can be canceled.

## Prerequisites

Before you can run the following code snippet, you need to call these APIs with the provided parameters to set up the prerequisite API object(s).

1. createTopup
POST /v1/topups {"amount":2000,"currency":"usd","description":"Top-up for Jenny Rosen","statement_descriptor":"Top-up"}

## Request

```curl
curl -X POST https://api.stripe.com/v1/topups/{{TOPUP_ID}}/cancel \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "tu_1NG6yj2eZvKYlo2C1FOBiHya",
  "object": "topup",
  "amount": 2000,
  "balance_transaction": null,
  "created": 123456789,
  "currency": "usd",
  "description": "Top-up for Jenny Rosen",
  "expected_availability_date": 123456789,
  "failure_code": null,
  "failure_message": null,
  "livemode": false,
  "source": null,
  "statement_descriptor": "Top-up",
  "status": "canceled",
  "transfer_group": null
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns the canceled top-up. If the top-up is already canceled or can’t be canceled, an error is returned.

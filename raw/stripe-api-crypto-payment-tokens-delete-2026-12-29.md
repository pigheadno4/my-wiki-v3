<!-- Source URL: https://docs.stripe.com/api/crypto/payment_tokens/delete -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Delete a Crypto Customer Payment Token

Deletes a Payment Token for a Crypto Customer.

## Request

```curl
curl -X DELETE https://api.stripe.com/v1/crypto/customers/crc_1ABC2DEF3ghi4jkl5/payment_tokens/cpt_1ABC2DEF3ghi4jkl5 \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

- `payment_token_id` (string, required)
  The ID of the payment token to delete.

## Returns

Returns an empty object upon successful deletion

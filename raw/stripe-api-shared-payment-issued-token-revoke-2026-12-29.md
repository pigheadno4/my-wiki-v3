<!-- Source URL: https://docs.stripe.com/api/shared-payment/issued-token/revoke -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Revoke a SharedPaymentIssuedToken

Revokes a SharedPaymentIssuedToken

## Request

```curl
curl -X POST https://api.stripe.com/v1/shared_payment/issued_tokens/spt_1RgaZcFPC5QUO6ZCDVZuVA8q/revoke \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "spt_1RgaZcFPC5QUO6ZCDVZuVA8q",
  "object": "shared_payment.issued_token",
  "livemode": false,
  "created": 1751500820,
  "deactivated_at": 1751587220,
  "deactivated_reason": "revoked",
  "payment_method": "pm_1RgaZbFPC5QUO6ZCe2ekOCNX",
  "seller_details": {
    "external_id": null,
    "network_business_profile": "profile_test_61TU90nIeGjU7NNVXA6TU90m7ISQWsBxpcx9lASWWXTk"
  },
  "setup_future_usage": null,
  "shared_metadata": {},
  "status": "deactivated",
  "usage_details": {
    "amount_captured": {
      "value": 0,
      "currency": "usd"
    }
  },
  "usage_limits": {
    "currency": "usd",
    "expires_at": 1751587220,
    "max_amount": 1000
  }
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns the revoked SharedPaymentIssuedToken

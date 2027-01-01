<!-- Source URL: https://docs.stripe.com/api/cash_balance/update -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Update a cash balance's settings

Changes the settings on a customer’s cash balance.

## Prerequisites

Before you can run the following code snippet, you need to call these APIs with the provided parameters to set up the prerequisite API object(s).

1. createCustomer
POST /v1/customers {"name":"Jenny Rosen","email":"jennyrosen@example.com"}

## Request

```curl
curl https://api.stripe.com/v1/customers/{{CUSTOMER_ID}}/cash_balance \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d "settings[reconciliation_mode]=manual"
```

### Response

```json
{
  "object": "cash_balance",
  "available": null,
  "customer": "cus_Ob4Xiw8KXOqcvM",
  "livemode": false,
  "settings": {
    "reconciliation_mode": "manual",
    "using_merchant_default": false
  }
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

- [`settings`](https://docs.stripe.com/api/cash_balance/update.md?query=settings) (object, optional)
  A hash of settings for this cash balance.

## Returns

The customer’s cash balance, with the updated settings.

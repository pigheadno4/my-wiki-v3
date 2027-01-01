<!-- Source URL: https://docs.stripe.com/api/fee_refunds/retrieve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve an application fee refund

By default, you can see the 10 most recent refunds stored directly on the application fee object, but you can also retrieve details about a specific refund stored on the application fee.

## Request

```curl
curl https://api.stripe.com/v1/application_fees/{{APPLICATION_FEE_ID}}/refunds/{{FEE_REFUND_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "fr_1MtJRpKbnvuxQXGuM6Ww0D24",
  "object": "fee_refund",
  "amount": 100,
  "balance_transaction": null,
  "created": 1680651573,
  "currency": "usd",
  "fee": "fee_1B73DOKbnvuxQXGuhY8Aw0TN",
  "metadata": {}
}
```

## Parameters

- `fee_id` (string, required)
  Unique identifier for the object.

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns the application fee refund object.

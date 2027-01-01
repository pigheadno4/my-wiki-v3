<!-- Source URL: https://docs.stripe.com/api/financial-connections/transaction/retrieve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve a Transaction

Retrieves the details of a Financial Connections `Transaction`

## Request

```curl
curl https://api.stripe.com/v1/financial_connections/transactions/{{FINANCIAL_CONNECTIONS_TRANSACTION_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "fctxn_1MwVKd2eZvKYlo2ChNw2UxSa",
  "object": "financial_connections.transaction",
  "account": "fca_1MwVKd2eZvKYlo2CnlgoF3I4",
  "amount": -1000,
  "currency": "usd",
  "description": "Payment to Rocket Rides",
  "livemode": false,
  "status": "posted",
  "status_transitions": {
    "posted_at": 1681412239,
    "void_at": null
  },
  "transacted_at": 1681412239,
  "transaction_refresh": "fctxnref_NhvAgiKSFDg9jOe6eIlj41X5",
  "updated": 1681412239
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns a `Transaction` object if a valid identifier was provided, and raises [an error](https://docs.stripe.com/api/financial-connections/transaction/retrieve.md#errors) otherwise.

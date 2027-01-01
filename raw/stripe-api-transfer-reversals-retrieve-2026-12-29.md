<!-- Source URL: https://docs.stripe.com/api/transfer_reversals/retrieve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve a reversal

By default, you can see the 10 most recent reversals stored directly on the transfer object, but you can also retrieve details about a specific reversal stored on the transfer.

## Request

```curl
curl https://api.stripe.com/v1/transfers/{{TRANSFER_ID}}/reversals/{{TRANSFER_REVERSAL_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "trr_1Mio2eLkdIwHu7ixN5LPJS4a",
  "object": "transfer_reversal",
  "amount": 400,
  "balance_transaction": "txn_1Mio2eLkdIwHu7ixosfrbjhW",
  "created": 1678147568,
  "currency": "usd",
  "destination_payment_refund": "pyr_1Mio2eQ9PRzxEwkZYewpaIFB",
  "metadata": {},
  "source_refund": null,
  "transfer": "tr_1Mio2dLkdIwHu7ixsUuCxJpu"
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

- `transfer_id` (string, required)
  The ID of the [Transfer](https://docs.stripe.com/api/transfers.md) that the reversal belongs to.

## Returns

Returns the reversal object.

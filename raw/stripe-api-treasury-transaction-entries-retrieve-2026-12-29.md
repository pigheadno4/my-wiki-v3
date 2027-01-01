<!-- Source URL: https://docs.stripe.com/api/treasury/transaction_entries/retrieve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve a TransactionEntry

Retrieves a TransactionEntry object.

## Request

```curl
curl https://api.stripe.com/v1/treasury/transaction_entries/{{TRANSACTION_ENTRY_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "trxne_1MtkgV2eZvKYlo2CmofEnIwJ",
  "object": "treasury.transaction_entry",
  "balance_impact": {
    "cash": 0,
    "inbound_pending": 0,
    "outbound_pending": -1000
  },
  "created": 1680756271,
  "currency": "usd",
  "effective_at": 1680756271,
  "financial_account": "fa_1MtkgV2eZvKYlo2CdxyvnHeQ",
  "flow": "obt_1MtkgV2eZvKYlo2CCxhXVFLB",
  "flow_type": "outbound_transfer",
  "livemode": false,
  "transaction": "trxn_1MtkgV2eZvKYlo2CRYxD7KLh",
  "type": "outbound_transfer"
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns a TransactionEntry object.

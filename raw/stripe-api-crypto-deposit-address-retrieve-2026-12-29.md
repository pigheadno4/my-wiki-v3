<!-- Source URL: https://docs.stripe.com/api/crypto/deposit-address/retrieve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve a Crypto Deposit Address

Retrieves the details of an existing crypto deposit address by ID.

## Request

```curl
curl https://api.stripe.com/v1/crypto/deposit_addresses/cda_1MzUx82eZvKYlo2CB6XoRDA6 \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "cda_1MzUx82eZvKYlo2CB6XoRDA6",
  "object": "crypto.deposit_address",
  "livemode": false,
  "created": 1719947634,
  "network": "tempo",
  "address": "0x5ff8d73e8bccd3701c9aef78389f3b9771172b5c",
  "supported_tokens": [
    {
      "token_currency": "usdc",
      "token_contract_address": "0x20c0000000000000000000009e8d7eb59b783726"
    }
  ],
  "metadata": {}
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns a crypto.deposit_address object

<!-- Source URL: https://docs.stripe.com/api/crypto/onramp_sessions/checkout -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Checkout a CryptoOnrampSession

Completes a headless CryptoOnrampSession.

This method will attempt to confirm the payment and execute the quote to deliver the crypto to the customer.

## Request

```curl
curl -X POST https://api.stripe.com/v1/crypto/onramp_sessions/cos_1NamBL2eZvKYlo2CP38sZVEW/checkout \
  -u "<<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-10-28.endive"
```

### Response

```json
{
  "id": "cos_1NamBL2eZvKYlo2CP38sZVEW",
  "object": "crypto.onramp_session",
  "client_secret": "cos_1NamBL2eZvKYlo2CP38sZVEW_secret_B5faamUkzHbcpjy6NndGq1mMZGGCo8FhK2P",
  "created": 1691010131,
  "kyc_details_provided": false,
  "livemode": true,
  "metadata": {},
  "redirect_url": null,
  "status": "fulfillment_processing",
  "transaction_details": {
    "destination_amount": "0.029133919178255537",
    "destination_currencies": [
      "btc",
      "eth",
      "matic",
      "sol",
      "xlm",
      "avax",
      "usdc"
    ],
    "destination_currency": "eth",
    "destination_network": "base",
    "destination_networks": [
      "bitcoin",
      "ethereum",
      "base",
      "polygon",
      "solana",
      "stellar",
      "avalanche"
    ],
    "fees": {
      "network_fee_monetary": "0.07",
      "transaction_fee_monetary": "4.04"
    },
    "lock_wallet_address": false,
    "source_amount": "100.00",
    "source_currency": "usd",
    "transaction_id": "cxt_1ABC2DEF3ghi4jkl5",
    "wallet_address": null,
    "wallet_addresses": null
  }
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

- [`mandate_data`](https://docs.stripe.com/api/crypto/onramp_sessions/checkout.md?query=mandate_data) (object, optional)
  This hash contains details about the mandate to create

## Returns

Returns a CryptoOnrampSession object

<!-- Source URL: https://docs.stripe.com/api/external_account_bank_accounts/retrieve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve a bank account

By default, you can see the 10 most recent external accounts stored on a [connected account](https://docs.stripe.com/connect/accounts.md) directly on the object. You can also retrieve details about a specific bank account stored on the account.

## Request

```curl
curl https://api.stripe.com/v1/accounts/{{ACCOUNT_ID}}/external_accounts/{{BANK_ACCOUNT_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "ba_1NAinX2eZvKYlo2CpFGcuuEG",
  "object": "bank_account",
  "account_holder_name": "Jane Austen",
  "account_holder_type": "company",
  "account_type": null,
  "bank_name": "STRIPE TEST BANK",
  "country": "US",
  "currency": "usd",
  "customer": null,
  "fingerprint": "1JWtPxqbdX5Gamtc",
  "last4": "6789",
  "metadata": {},
  "routing_number": "110000000",
  "status": "new"
}
```

## Parameters

- `account_id` (string, required)
- `id` (string, required)
  Unique identifier for the external account to be retrieved.

## Returns

Returns the bank account object.

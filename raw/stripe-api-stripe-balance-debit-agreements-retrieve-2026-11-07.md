<!-- Source URL: https://docs.stripe.com/api/stripe_balance_debit_agreements/retrieve -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve a StripeBalanceDebitAgreement

Retrieves a Stripe Balance Debit Agreement by its ID.

## Request

```curl
curl https://api.stripe.com/v1/stripe_balance_debit_agreements/sbda_1Na5YT2eZvKYlo2Ctn7SPPuy \
  -u "<<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-10-28.endive"
```

### Response

```json
{
  "id": "sbda_1Na5YT2eZvKYlo2Ctn7SPPuy",
  "object": "stripe_balance_debit_agreement",
  "financial_account": "fa_1Na5YT2eZvKYlo2Ctn7SPPuy",
  "livemode": false,
  "multi_use": null,
  "seller_network_business_profile": "snbp_1Na5YT2eZvKYlo2Ctn7SPPuz",
  "single_use": {
    "amount": 1000,
    "currency": "usd"
  },
  "status": "active"
}
```

## Parameters

- `id` (string, required)
  The ID of the StripeBalanceDebitAgreement to retrieve.

## Returns

Returns a StripeBalanceDebitAgreement object.

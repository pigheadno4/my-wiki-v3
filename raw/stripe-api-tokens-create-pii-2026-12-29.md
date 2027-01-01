<!-- Source URL: https://docs.stripe.com/api/tokens/create_pii -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Create a PII token

Creates a single-use token that represents the details of personally identifiable information (PII). You can use this token in place of an [id_number](https://docs.stripe.com/api/tokens/create_pii.md#update_account-individual-id_number) or [id_number_secondary](https://docs.stripe.com/api/tokens/create_pii.md#update_account-individual-id_number_secondary) in Account or Person Update API methods. You can only use a PII token once.

## Request

```curl
curl https://api.stripe.com/v1/tokens \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d "pii[id_number]=000000000"
```

### Response

```json
{
  "id": "pii_18PwbX2eZvKYlo2CzRXgwN3J",
  "object": "token",
  "client_ip": "124.123.76.134",
  "created": 1466783547,
  "livemode": false,
  "redaction": null,
  "type": "pii",
  "used": false
}
```

## Parameters

- [`pii`](https://docs.stripe.com/api/tokens/create_pii.md?query=pii) (object, required)
  The PII this token represents.

## Returns

Returns the created PII token if it’s successful. Otherwise, this call raises [an error](https://docs.stripe.com/api/tokens/create_pii.md#errors).

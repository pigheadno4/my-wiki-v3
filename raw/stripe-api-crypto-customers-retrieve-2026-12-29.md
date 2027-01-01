<!-- Source URL: https://docs.stripe.com/api/crypto/customers/retrieve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve a Crypto Customer

Retrieves the details of a Crypto Customer.

## Request

```curl
curl https://api.stripe.com/v1/crypto/customers/crc_1ABC2DEF3ghi4jkl5 \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "crc_1ABC2DEF3ghi4jkl5",
  "object": "crypto.customer",
  "kyc_region": "us",
  "provided_fields": [
    "first_name",
    "last_name",
    "dob",
    "id_type",
    "id_number",
    "address_line_1",
    "address_city",
    "address_state",
    "address_postal_code",
    "address_country",
    "id_document",
    "selfie"
  ],
  "kyc_tiers": [
    {
      "tier": "l0",
      "verification_status": "verified",
      "verification_errors": []
    },
    {
      "tier": "l1",
      "verification_status": "verified",
      "verification_errors": []
    },
    {
      "tier": "l2",
      "verification_status": "verified",
      "verification_errors": []
    }
  ]
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns a CryptoCustomer object

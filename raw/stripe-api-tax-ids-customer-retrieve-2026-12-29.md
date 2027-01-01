<!-- Source URL: https://docs.stripe.com/api/tax_ids/customer_retrieve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve a Customer tax ID

Retrieves the `tax_id` object with the given identifier.

## Prerequisites

Before you can run the following code snippet, you need to call these APIs with the provided parameters to set up the prerequisite API object(s).

1. createCustomer
POST /v1/customers {"name":"Jenny Rosen","email":"jennyrosen@example.com"}
2. createTaxId
POST /v1/tax_ids {"type":"eu_vat","value":"DE123456789"}

## Request

```curl
curl https://api.stripe.com/v1/customers/{{CUSTOMER_ID}}/tax_ids/{{TAX_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "txi_1MoC8zLkdIwHu7ixEhgWcHzJ",
  "object": "tax_id",
  "country": "DE",
  "created": 1679431857,
  "customer": "cus_NZKoSNZZ58qtO0",
  "livemode": false,
  "type": "eu_vat",
  "value": "DE123456789",
  "verification": {
    "status": "pending",
    "verified_address": null,
    "verified_name": null
  }
}
```

## Parameters

- `customer_id` (string, required)
- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns a `tax_id` object if a valid identifier was provided.

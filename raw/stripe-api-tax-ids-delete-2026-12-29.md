<!-- Source URL: https://docs.stripe.com/api/tax_ids/delete -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Delete a tax ID

Deletes an existing account or customer `tax_id` object.

## Prerequisites

Before you can run the following code snippet, you need to call these APIs with the provided parameters to set up the prerequisite API object(s).

1. createTaxId
POST /v1/tax_ids {"type":"eu_vat","value":"DE123456789"}

## Request

```curl
curl -X DELETE https://api.stripe.com/v1/tax_ids/{{TAX_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "txi_1NuMB12eZvKYlo2CMecoWkZd",
  "object": "tax_id",
  "deleted": true
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns an object with a deleted parameter on success. If the `tax_id` object does not exist, this call raises [an error](https://docs.stripe.com/api/tax_ids/delete.md#errors).

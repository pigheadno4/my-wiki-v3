<!-- Source URL: https://docs.stripe.com/api/tax_codes/retrieve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve a tax code

Retrieves the details of an existing tax code. Supply the unique tax code ID and Stripe will return the corresponding tax code information.

#### Default

#### Default

## Request

```curl
curl https://api.stripe.com/v1/tax_codes/txcd_99999999 \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "txcd_99999999",
  "object": "tax_code",
  "description": "A physical good that can be moved or touched. Also known as tangible personal property.",
  "name": "General - Tangible Goods",
  "requirements": {
    "performance_location": "optional"
  }
}
```

#### With requirements

#### With requirements

## Request

```curl
curl https://api.stripe.com/v1/tax_codes/txcd_99999999 \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "txcd_99999999",
  "object": "tax_code",
  "name": "General - Tangible Goods",
  "description": "A physical good that can be moved or touched. Also known as tangible personal property.",
  "requirements": {
    "performance_location": "optional"
  }
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns a tax code object if a valid identifier was provided.

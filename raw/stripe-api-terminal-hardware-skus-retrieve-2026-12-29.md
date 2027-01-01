<!-- Source URL: https://docs.stripe.com/api/terminal/hardware_skus/retrieve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve an available Terminal Hardware SKU

Retrieves an available `TerminalHardwareSKU` object.

## Request

```curl
curl https://api.stripe.com/v1/terminal/hardware_skus/thsku_OEu70OWVaQ0DG3 \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive; terminal_hardware_orders_beta=v5"
```

### Response

```json
{
  "id": "thsku_OEu70OWVaQ0DG3",
  "object": "terminal.hardware_sku",
  "amount": 450,
  "country": "US",
  "currency": "usd",
  "orderable": 100,
  "product": "thpr_NGubNsbUoS1oik",
  "status": "available",
  "unavailable_after": null
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns an available `TerminalHardwareSKU` object if a valid identifier was provided.

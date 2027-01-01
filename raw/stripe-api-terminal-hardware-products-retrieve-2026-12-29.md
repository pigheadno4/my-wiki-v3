<!-- Source URL: https://docs.stripe.com/api/terminal/hardware_products/retrieve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve a Terminal Hardware Product

Retrieves a `TerminalHardwareProduct` object.

## Request

```curl
curl https://api.stripe.com/v1/terminal/hardware_products/thpr_MJfotcxYT5Hwsm \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive; terminal_hardware_orders_beta=v5"
```

### Response

```json
{
  "id": "thpr_MJfotcxYT5Hwsm",
  "object": "terminal.hardware_product",
  "status": "available",
  "type": "bbpos_wisepos_e",
  "unavailable_after": null
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns a `TerminalHardwareProduct` object if a valid identifier was provided.

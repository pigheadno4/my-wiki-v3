<!-- Source URL: https://docs.stripe.com/api/terminal/hardware_orders/preview -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Preview a Terminal Hardware Order

Get a preview of a TerminalHardwareOrder without creating it.

## Request

```curl
curl -G https://api.stripe.com/v1/terminal/hardware_orders/preview \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive; terminal_hardware_orders_beta=v5" \
  --data-urlencode "shipping[name]=Jenny Rosen" \
  --data-urlencode "shipping[address][line1]=1234 Main Street" \
  --data-urlencode "shipping[address][city]=San Francisco" \
  -d "shipping[address][state]=CA" \
  -d "shipping[address][country]=US" \
  -d "shipping[address][postal_code]=94111" \
  --data-urlencode "shipping[company]=Rocket Rides" \
  -d "shipping[phone]=15555555555" \
  --data-urlencode "shipping[email]=test@example.com" \
  -d shipping_method=thsm_MfuTjLaPEgXMa4 \
  -d payment_type=monthly_invoice \
  -d "hardware_order_items[0][terminal_hardware_sku]=thsku_L5fys7HZ5o02Nc" \
  -d "hardware_order_items[0][quantity]=2"
```

### Response

```json
{
  "object": "terminal.hardware_order",
  "amount": 13602,
  "currency": "usd",
  "hardware_order_items": [
    {
      "amount": 11800,
      "currency": "usd",
      "quantity": 2,
      "terminal_hardware_sku": {
        "id": "thsku_OEu70OWVaQ0DG3",
        "amount": 450,
        "country": "US",
        "currency": "usd",
        "product": "thpr_NGubNsbUoS1oik"
      }
    }
  ],
  "livemode": true,
  "metadata": {},
  "payment_type": "monthly_invoice",
  "po_number": null,
  "shipment_tracking": [],
  "shipping": {
    "address": {
      "city": "San Francisco",
      "country": "US",
      "line1": "1234 Main Street",
      "line2": "",
      "postal_code": "94111",
      "state": "CA"
    },
    "amount": 800,
    "company": "Rocket Rides",
    "currency": "usd",
    "email": "test@example.com",
    "name": "Jenny Rosen",
    "phone": "15555555555"
  },
  "shipping_method": "thsm_MfuTjLaPEgXMa4",
  "status": "pending",
  "tax": 1002,
  "total_tax_amounts": [
    {
      "amount": 1002,
      "inclusive": false,
      "rate": {
        "display_name": "Sales Tax",
        "jurisdiction": "LOS ANGELES",
        "percentage": 8.25
      }
    }
  ]
}
```

## Parameters

- [`hardware_order_items`](https://docs.stripe.com/api/terminal/hardware_orders/preview.md?query=hardware_order_items) (array of objects, required)
  An array of line items to order.

- `payment_type` (enum, required)
  The method of payment for this order.
Possible enum values:

- [`shipping`](https://docs.stripe.com/api/terminal/hardware_orders/preview.md?query=shipping) (object, required)
  Shipping address for the order.

- `shipping_method` (string, required)
  The [Shipping Method](https://docs.stripe.com/api/terminal/hardware_shipping_methods/object.md) for the order.

- `metadata` (map, optional)
  Set of [key-value pairs](https://docs.stripe.com/api/metadata.md) that you can attach to an object. This can be useful for storing additional information about the object in a structured format. Individual keys can be unset by posting an empty value to them. All keys can be unset by posting an empty value to `metadata`.

- `po_number` (string, optional)
  The purchase order number will appear on the packing slip, shipping label, and monthly billing invoice. No more than 15 characters.

## Returns

Returns a `TerminalHardwareOrder` object (that has not been created) if the preview succeeds.
